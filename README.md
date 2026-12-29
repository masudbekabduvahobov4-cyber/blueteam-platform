# Blue Team Platform

A platform that detects signs of attacks in SSH and web logs, as well as file changes.

<img width="2256" height="1432" alt="image" src="https://github.com/user-attachments/assets/83d700ae-b631-459f-81c4-855158fa03f4" />

## Features
- Detects SSH brute-force attacks and successful logins that follow them
- Detects SQL injection, XSS, path traversal and scanners
- File integrity monitoring (SHA-256)
- SQLite storage, JSON API, dashboard and Telegram alerts

## Usage
    python -m btp.cli sample.log
    python -m btp.cli access.log
    python -m btp.api

Dashboard: http://127.0.0.1:8000

## Tests
    python -m unittest discover -s tests -t .
