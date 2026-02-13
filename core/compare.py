import sqlite3
from config import DB_PATH

def last_odds(race,bet):
    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    cur.execute("""
        SELECT combo,odds FROM odds_snapshot
        WHERE race_id=? AND bet_type=?
        ORDER BY timestamp DESC LIMIT 200
    """,(race,bet))
    rows=cur.fetchall()
    con.close()
    return dict(rows)