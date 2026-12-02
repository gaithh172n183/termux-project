import json
import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone

APP = "DroidGuard"
VERSION = "0.1.0"


def command_output(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )
        return result.stdout.strip() or "Unavailable"
    except (OSError, subprocess.TimeoutExpired):
        return "Unavailable"


def android_property(name):
    if shutil.which("getprop"):
        return command_output(["getprop", name])
    return "Unavailable"


def run_scan():
    print("\n[+] Starting DroidGuard security audit...\n")

    report = {
        "tool": APP,
        "version": VERSION,
        "scan_time": datetime.now(timezone.utc).isoformat(),
        "device": {
            "model": android_property("ro.product.model"),
            "manufacturer": android_property("ro.product.manufacturer"),
            "android_version": android_property("ro.build.version.release"),
            "sdk": android_property("ro.build.version.sdk"),
            "architecture": platform.machine(),
            "python": platform.python_version()
        },
        "security": {
            "selinux": command_output(["getenforce"])
            if shutil.which("getenforce") else "Unavailable",
            "su_command_available": bool(shutil.which("su")),
            "adb_enabled": android_property(
                "persist.sys.usb.config"
            )
        },
        "storage": {
            "free_bytes": shutil.disk_usage("/").free
        }
    }

    os.makedirs("reports", exist_ok=True)

    filename = datetime.now().strftime(
        "reports/audit_%Y%m%d_%H%M%S.json"
    )

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("[+] Device:", report["device"]["model"])
    print("[+] Android:", report["device"]["android_version"])
    print("[+] SELinux:", report["security"]["selinux"])
    print("[+] su command available (not proof of root):",
          report["security"]["su_command_available"])
    print("\n[+] Report saved:", filename)
    print("[+] Scan completed successfully!")


if __name__ == "__main__":
    run_scan()
