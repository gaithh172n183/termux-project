# DroidGuard

DroidGuard is an open-source Android security auditing tool built with Python.

## Features

- Android device information
- Android version detection
- SELinux status check
- Root command availability check
- JSON security reports
- No root required

## Requirements

- Android
- Termux
- Python 3

## Installation

```bash
git clone https://github.com/gaithh172n183/termux-project.git
cd termux-project/droidguard
python main.py
cat > .gitignore <<'EOF'
__pycache__/
*.pyc
droidguard/reports/*.json
.env
