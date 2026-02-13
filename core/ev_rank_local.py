def get_ev_ranking(race_type="central"):
    from core.db_local import fetch_races_local
    races = fetch_races_local(race_type)
    ranked = []
    for race in races:
        max_ev = max(race["ev"]) if race["ev"] else 0
        ranked.append({"race_id": race["race_id"], "name": race["name"], "max_ev": max_ev})
    ranked.sort(key=lambda x: x["max_ev"], reverse=True)
    return ranked