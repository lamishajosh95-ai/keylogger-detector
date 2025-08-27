# Keylogger Detection Script

This Python script scans running processes and flags suspicious ones based on simple heuristics like process name, executable path, and known keywords.

## Features
- Uses `psutil` to list processes
- Applies keyword-based heuristics
- CLI report with color-coded output

## Usage
```bash
python main.py
