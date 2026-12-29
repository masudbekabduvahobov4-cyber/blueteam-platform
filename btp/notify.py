import os
from urllib.parse import urlencode
from urllib.request import urlopen


def notify(alerts):
    token, chat = os.getenv("TG_TOKEN"), os.getenv("TG_CHAT_ID")
    important = [a for a in alerts if a.severity in ("high", "critical")]
    if not (token and chat and important):
        return
    text = "\n".join(f"[{a.severity}] {a.rule} ({a.ip})" for a in important)
    data = urlencode({"chat_id": chat, "text": text[:4000]}).encode()
    try:
        urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data, timeout=10)
    except OSError:
        print("Telegramga yuborilmadi")
