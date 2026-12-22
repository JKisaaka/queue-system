import sqlite3

DB_NAME = "queue.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            status TEXT NOT NULL DEFAULT 'waiting'
        )
    """)
    conn.commit()
    conn.close()


def add_ticket():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("INSERT INTO tickets DEFAULT VALUES")
    conn.commit()
    ticket_number = cursor.lastrowid
    conn.close()
    return ticket_number


def call_next():
    conn = sqlite3.connect(DB_NAME)
    row = conn.execute(
        "SELECT id FROM tickets WHERE status = 'waiting' ORDER BY id LIMIT 1"
    ).fetchone()

    if row is None:
        conn.close()
        return None

    conn.execute("UPDATE tickets SET status = 'done' WHERE status = 'serving'")
    conn.execute("UPDATE tickets SET status = 'serving' WHERE id = ?", (row[0],))
    conn.commit()
    conn.close()
    return row[0]   

def get_serving():
    conn = sqlite3.connect(DB_NAME)
    row = conn.execute(
        "SELECT id FROM tickets WHERE status = 'serving'"
    ).fetchone()
    conn.close()
    return row[0] if row else None