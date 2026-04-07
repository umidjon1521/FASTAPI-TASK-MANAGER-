import sqlite3

DB_NAME = "tasks.db"

def get_conn():
    conn = sqlite3.connect(DB_NAME)
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT,
            category TEXT,
            priority TEXT,
            progress INTEGER,
            completed INTEGER
        )
    """)
    
    conn.commit()
    conn.close()