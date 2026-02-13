from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from core.db_local import fetch_races_local
from core.ev_rank_local import get_ev_ranking

app = FastAPI()
templates = Jinja2Templates(directory="web/templates")
app.mount("/static", StaticFiles(directory="web/static"), name="static")

@app.get("/")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard_local.html", {"request": request})

@app.get("/api/races")
def api_races(race_type: str = "central"):
    races = fetch_races_local(race_type)
    ev_ranking = get_ev_ranking(race_type)
    return {"races": races, "ev_ranking": ev_ranking}