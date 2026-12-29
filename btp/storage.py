import sqlite3
from contextlib import closing

DB = "btp.db"


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS alerts(
        rule TEXT, ip TEXT, severity TEXT, count INTEGER,
        UNIQUE(rule, ip))""")
    return db


def save_alerts(alerts):
    with closing(connect()) as db, db:
        db.executemany(
            "INSERT OR REPLACE INTO alerts VALUES (?, ?, ?, ?)",
            [(a.rule, a.ip, a.severity, a.count) for a in alerts])


def list_alerts():
    with closing(connect()) as db:
        rows = db.execute("SELECT * FROM alerts ORDER BY count DESC")
        return [dict(r) for r in rows]
