import sys
from datetime import datetime
from btp.engine import detect
from btp.parsers import parse_ssh


def main():
    if len(sys.argv) != 2:
        sys.exit("Foydalanish: python -m btp.cli <log fayl>")
    year = datetime.now().year
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        events = [e for line in f if (e := parse_ssh(line, year))]
    print(f"{len(events)} ta hodisa o'qildi")
    for a in detect(events):
        print(f"[{a.severity.upper()}] {a.rule} {a.ip} ({a.count} urinish)")


if __name__ == "__main__":
    main()
