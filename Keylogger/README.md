# Keylogger

## Overview

This project is a safe keyboard event monitor built with Python. It records only the keys typed inside its own application window so you can demonstrate event handling without monitoring the rest of the system.

## Stack

- Python
- Tkinter

## How To Run

```powershell
python app.py
```

Click inside the lower text box and start typing to see events appear in the log.

## What It Does

- Opens a small desktop window
- Logs key presses only while that window is focused
- Tracks a running event count
- Lets you clear the log or export it to a text file

## Safe Scope

- Use only on devices you own or are explicitly authorized to test.
- This demo does not install persistence or capture system-wide input.
- Keep it visible, local, and lab-only.
