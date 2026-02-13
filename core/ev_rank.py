import sqlite3
from config import DB_PATH

def top_ev(n=30):
    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    cur.execute("""
        SELECT race_id,bet_type,combo,odds,ev
        FROM odds_snapshot
        ORDER BY ev DESC LIMIT ?
    """,(n,))
    rows=cur.fetchall()
    con.close()
    return rows