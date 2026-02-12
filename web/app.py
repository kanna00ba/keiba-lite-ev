from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from datetime import datetime

from core.race_finder import fetch_active_races
from core.scraper import fetch_win,fetch_place,fetch_quinella
from core.ranking import rank
from core.ratio import diff_ratios
from core.ev_model import estimate_prob
from core.ev import calc_ev
from core.compare import last_odds
from core.cleanup import purge
from core.ev_rank import top_ev
from config import BET_TYPES,SURGE_THRESHOLD
import sqlite3

from config import DB_PATH

app=FastAPI()
templates=Jinja2Templates("web/templates")

@app.get("/",response_class=HTMLResponse)
def home(req:Request):
    races=fetch_active_races()
    return templates.TemplateResponse("dashboard.html", {"request":req,"races":races})

@app.post("/run")
async def run(req:Request):
    form=await req.form()
    race=form["race"]
    bet=form["bet"]

    purge()

    fetcher={"win":fetch_win,"place":fetch_place,"quinella":fetch_quinella}[bet]

    rows=fetcher(race)
    ranked=rank(rows)
    ratios=diff_ratios(ranked)
    last=last_odds(race,bet)

    con=sqlite3.connect(DB_PATH)
    cur=con.cursor()
    now=datetime.now().isoformat()
    out=[]

    for combo,odds,rank_no in ranked:
        prev=last.get(combo)
        change=(odds-prev)/prev if prev else 0
        p=estimate_prob(odds,rank_no)
        ev=calc_ev(p,odds)
        cur.execute("""
            INSERT INTO odds_snapshot
            (race_id,bet_type,combo,odds,rank,timestamp,ev)
            VALUES (?,?,?,?,?,?,?)
        """,(race,bet,combo,odds,rank_no,now,ev))
        out.append((combo,odds,rank_no,ratios.get(combo),change,ev))

    con.commit()
    con.close()

    return templates.TemplateResponse("dashboard.html", {"request":req,"results":out,"races":fetch_active_races()})

@app.get("/ev-ranking")
def evrank(req:Request):
    rows=top_ev()
    return templates.TemplateResponse("ev_ranking.html", {"request":req,"rows":rows})