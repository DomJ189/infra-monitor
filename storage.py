import sqlite3 
from datetime import datetime, timezone

DB_PATH = "monitor.db"

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS results (
    id          INTEGER PRIMARY KEY,
    host        TEXT NOT NULL, 
    ok          INTEGER NOT NULL,
    ms          REAL,
    checked_at  TEXT NOT NULL
)
"""

def init_db(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.execute(CREATE_TABLE)
    conn.commit()
    conn.close()

def save_result(host, ok, ms, path=DB_PATH):
    checked_at = datetime.now(timezone.utc).isoformat()

    conn = sqlite3.connect(path)
    conn.execute(
        "INSERT INTO results (host, ok, ms, checked_at) VALUES (?,?,?,?)",
        (host, int(ok), ms,checked_at),
    )
    conn.commit()
    conn.close()

def get_results(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.execute("SELECT * FROM results ORDER BY id DESC")
    rows = list(conn.execute("SELECT * FROM results ORDER BY id DESC"))
    conn.close()
    return rows