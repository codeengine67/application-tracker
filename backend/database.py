import sqlite3

DB_NAME = "applications.db"

def get_connection():
    return sqlite3.connect(DB_NAME)
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            date_applied TEXT NOT NULL,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()