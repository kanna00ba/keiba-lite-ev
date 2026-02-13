import sqlite3
from core.ratio_local import calc_ratio, calc_quinella_ratio, get_color_for_ratio

DB_PATH = "odds.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def fetch_races_local(race_type="central"):
    """
    既存中央競馬コードは触らず、新規fetch関数
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT race_id, name, start_time, win, place, quinella, ev
        FROM odds_snapshot
        WHERE race_type=?
        ORDER BY start_time
    """, (race_type,))
    rows = cursor.fetchall()
    conn.close()

    result = []
    for r in rows:
        win_list = [float(x) for x in r["win"].split(",")]
        place_list = [float(x) for x in r["place"].split(",")]
        quinella_list = r["quinella"].split(",")
        quinella_dict = {q.split(":")[0]: float(q.split(":")[1]) for q in quinella_list if ":" in q}

        result.append({
            "race_id": r["race_id"],
            "name": r["name"],
            "start_time": r["start_time"],
            "win": win_list,
            "place": place_list,
            "quinella": quinella_dict,
            "win_ratio": calc_ratio(win_list),
            "win_color": [get_color_for_ratio(x) for x in calc_ratio(win_list)],
            "place_ratio": calc_ratio(place_list),
            "place_color": [get_color_for_ratio(x) for x in calc_ratio(place_list)],
            "quinella_ratio": calc_quinella_ratio(quinella_dict),
            "quinella_color": {k:get_color_for_ratio(v) for k,v in calc_quinella_ratio(quinella_dict).items()},
            "ev": [float(x) for x in r["ev"].split(",")] if r["ev"] else []
        })
    return result