import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote_plus
from btp.models import Alert

LINE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^\]]+\] "\S+ (?P<url>\S+) [^"]*" '
    r'\d{3} \S+ "[^"]*" "(?P<agent>[^"]*)"'
)
RULES = Path(__file__).with_name("rules.json")


def parse_web(line: str):
    m = LINE.match(line)
    if not m:
        return None
    return {"ip": m["ip"], "url": unquote_plus(m["url"]), "agent": m["agent"]}


def detect_web(requests):
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    hits = Counter()
    for r in requests:
        for rule in rules:
            if re.search(rule["pattern"], r[rule["field"]], re.IGNORECASE):
                hits[(rule["name"], r["ip"], rule["severity"])] += 1
    return [Alert(name, ip, severity, count)
            for (name, ip, severity), count in hits.items()]
