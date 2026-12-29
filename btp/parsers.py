import re
from datetime import datetime
from btp.models import Event

SSH = re.compile(
    r"^(?P<time>\w{3}\s+\d+ \d\d:\d\d:\d\d) \S+ sshd\[\d+\]: "
    r"(?P<result>Failed|Accepted) password for (?:invalid user )?"
    r"(?P<user>\S+) from (?P<ip>\S+)"
)


def parse_ssh(line: str, year: int):
    m = SSH.match(line)
    if not m:
        return None
    time = datetime.strptime(f"{year} {m['time']}", "%Y %b %d %H:%M:%S")
    action = "login_failed" if m["result"] == "Failed" else "login_ok"
    return Event(time, "ssh", m["ip"], m["user"], action)
