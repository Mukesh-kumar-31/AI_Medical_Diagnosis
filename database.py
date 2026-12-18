
import sqlite3

def init_db():
    conn = sqlite3.connect("medical.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_query TEXT,
            topic TEXT,
            response TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_history(query, topic, response):
    conn = sqlite3.connect("medical.db")
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO history
        (user_query, topic, response)
        VALUES (?, ?, ?)
    """, (query, topic, response))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect("medical.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT user_query, topic, response
        FROM history ORDER BY id DESC
    """)

    data = cur.fetchall()
    conn.close()

    return data
