import sqlite3
from datetime import datetime,timedelta
from config import DB_PATH

def purge():
    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    t=(datetime.now()-timedelta(hours=24)).isoformat()
    cur.execute("DELETE FROM odds_snapshot WHERE timestamp<?",(t,))
    con.commit()
    con.close()