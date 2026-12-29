import sys
from datetime import datetime
from btp.engine import detect
from btp.parsers import parse_ssh
from btp.storage import save_alerts
from btp.web import parse_web, detect_web
from btp.notify import notify


def main():
    if len(sys.argv) != 2:
        sys.exit("Foydalanish: python -m btp.cli <log fayl>")
    year = datetime.now().year
    ssh, web = [], []
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        for line in f:
            if event := parse_ssh(line, year):
                ssh.append(event)
            elif request := parse_web(line):
                web.append(request)
    print(f"SSH: {len(ssh)}, web: {len(web)}")
    alerts = detect(ssh) + detect_web(web)
    save_alerts(alerts)
    for a in alerts:
        print(f"[{a.severity.upper()}] {a.rule} {a.ip} ({a.count} marta)")


if __name__ == "__main__":
    main()
