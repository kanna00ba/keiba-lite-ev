import sqlite3, matplotlib.pyplot as plt
from config import DB_PATH

def plot(race,combo):
    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    cur.execute("SELECT timestamp,odds FROM odds_snapshot WHERE race_id=? AND combo=?",(race,combo))
    r=cur.fetchall()
    con.close()
    x=[a for a,_ in r]
    y=[b for _,b in r]
    plt.plot(x,y)
    plt.xticks(rotation=45)
    plt.tight_layout()
    path=f"/home/runner/keiba-lite-ev/web/static/{race}_{combo}.png"
    plt.savefig(path)
    plt.close()
    return path