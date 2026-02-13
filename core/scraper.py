import requests
from bs4 import BeautifulSoup

HEADERS={"User-Agent":"Mozilla/5.0"}

def _get(url):
    return BeautifulSoup(requests.get(url,headers=HEADERS).text,"lxml")

def fetch_win(race):
    soup=_get(f"https://race.netkeiba.com/odds/index.html?race_id={race}")
    return _parse_simple(soup)

def fetch_place(race):
    soup=_get(f"https://race.netkeiba.com/odds/index.html?race_id={race}&type=buku")
    return _parse_simple(soup)

def fetch_quinella(race):
    soup=_get(f"https://race.netkeiba.com/odds/index.html?race_id={race}&type=umaren")
    rows=[]
    for tr in soup.select("table tbody tr"):
        combo=tr.select_one("th").text.strip()
        odds=float(tr.select_one("td.Odds").text)
        rows.append((combo,odds))
    return rows

def _parse_simple(soup):
    out=[]
    for tr in soup.select("table tbody tr"):
        num=tr.select_one("th").text.strip()
        odds=float(tr.select_one("td.Odds").text)
        out.append((num,odds))
    return out