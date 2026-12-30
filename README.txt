Markdown
# Login Log Analyser

A lightweight Python script that reads authentication logs, counts failed and successful login attempts per IP address, and flags potential brute-force activity.

## Why I built this
I built this as my first standalone Python project while learning cybersecurity fundamentals (including TryHackMe). My goal was to solve a practical security problem without relying on external libraries—focusing on clear logic, readable code, and basic error handling.

## Features
- Counts total failed and successful login attempts in a single pass
- Tracks attempts per IP address using Python dictionaries
- Flags any IP address reaching the alert threshold (`>= 3` failed attempts by default)
- Parses exact `status=` and `ip=` fields instead of loose substring checks to avoid partial-word or injected-text false matches
- Handles missing log files (`FileNotFoundError`) and skips malformed lines without crashing

## Project files
- `analyser.py` — the main Python script (log parsing, reporting, and threshold alerts)
- `sample_log.txt` — synthetic authentication log data for testing (uses reserved documentation IP ranges)
- `.gitignore` — keeps temporary Python and VS Code files out of the repository
- `README.md` — project documentation

## How to run
Requires **Python 3** (no extra packages needed).

1. Clone or download this repository.
2. Open a terminal in the project folder and run:

```bash
python analyser.py
```

*(If `python` isn't available on Windows, use `py analyser.py`.)*

To test with a different log file or alert threshold, change `LOG_FILE` or `ALERT_THRESHOLD` at the top of `analyser.py`.

## Sample output
When run against the included `sample_log.txt`:

```text
Failed login attempts: 6
Failed attempts by IP: {'203.0.113.42': 4, '192.168.1.24': 1, '198.51.100.77': 1}
WARNING: 203.0.113.42 has 4 failed login attempts
Successful login attempts: 3
Successful attempts by IP: {'192.168.1.12': 1, '192.168.1.24': 1, '192.168.1.19': 1}
```

## What I learned
- Why exact field matching and case sensitivity matter in log analysis (`'failed login'` vs `status=FAILED`)
- Debugging step-by-step by printing intermediate values instead of guessing (and making sure files are saved before running)
- Catching boundary bugs (`count > 3` vs `count >= 3`)
- Using dictionaries with `.get()`, `try / except` error handling, and clean function separation

## Planned improvements
- Validate IP addresses using Python's built-in `ipaddress` module
- Accept the log file path and alert threshold as command-line arguments (`argparse`)
- Distinguish flagged IPs that never succeeded from normal users with a mistyped password
- Export alerts and summaries to CSV or JSON