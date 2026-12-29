import hashlib
import json
import sys
from pathlib import Path
from btp.models import Alert
from btp.notify import notify
from btp.storage import save_alerts

BASELINE = Path("baseline.json")


def scan(folder: Path) -> dict:
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*")
            if p.is_file() and p.resolve() != BASELINE.resolve()}


def compare(old: dict, new: dict) -> list:
    changes = [("file_added", k) for k in new.keys() - old.keys()]
    changes += [("file_deleted", k) for k in old.keys() - new.keys()]
    changes += [("file_modified", k) for k in old.keys() & new.keys() if old[k] != new[k]]
    return [Alert(f"{kind}: {name}", "local", "high", 1) for kind, name in sorted(changes)]


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("init", "check"):
        sys.exit("Foydalanish: python -m btp.fim init|check <papka>")
    command, folder = sys.argv[1], Path(sys.argv[2])
    if not folder.is_dir():
        sys.exit("Bunday papka yo'q")
    if command == "init":
        BASELINE.write_text(json.dumps(scan(folder)), encoding="utf-8")
        print("Boshlang'ich holat saqlandi")
        return
    if not BASELINE.exists():
        sys.exit("Avval init qiling")
    alerts = compare(json.loads(BASELINE.read_text(encoding="utf-8")), scan(folder))
    save_alerts(alerts)
    notify(alerts)
    for a in alerts:
        print(a.rule)
    if not alerts:
        print("O'zgarish yo'q")


if __name__ == "__main__":
    main()
