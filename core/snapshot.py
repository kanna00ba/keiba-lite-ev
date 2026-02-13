import sqlite3
from config import DB_PATH

def init_db():
    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS odds_snapshot(
      id INTEGER PRIMARY KEY,
      race_id TEXT,
      bet_type TEXT,
      combo TEXT,
      odds REAL,
      rank INTEGER,
      timestamp TEXT,
      ev REAL
    )
    """)
    con.commit()
    con.close()