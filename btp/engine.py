from collections import defaultdict, deque
from datetime import timedelta
from btp.models import Alert


def detect(events, limit=5, window=60):
    recent = defaultdict(deque)
    flagged, alerts = set(), []
    for e in sorted(events, key=lambda x: x.time):
        q = recent[e.ip]
        while q and e.time - q[0] > timedelta(seconds=window):
            q.popleft()
        if e.action == "login_failed":
            q.append(e.time)
            if len(q) >= limit and e.ip not in flagged:
                flagged.add(e.ip)
                alerts.append(Alert("brute_force", e.ip, "high", len(q)))
        elif len(q) >= limit:
            alerts.append(Alert("success_after_brute_force", e.ip, "critical", len(q)))
    return alerts
