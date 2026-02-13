import requests
from bs4 import BeautifulSoup
from datetime import datetime,timedelta

URL="https://race.netkeiba.com/top/race_list.html?kaisai_date={}"

def fetch_active_races():
    today=datetime.now().strftime("%Y%m%d")
    soup=BeautifulSoup(requests.get(URL.format(today)).text,"lxml")
    now=datetime.now()
    out=[]
    for row in soup.select(".RaceList_Data"):
        a=row.select_one("a[href*='race_id=']")
        t=row.select_one(".RaceList_Itemtime")
        if not a or not t: continue
        rid=a["href"].split("race_id=")[1][:12]
        hh,mm=t.text.split(":")
        dt=now.replace(hour=int(hh),minute=int(mm))
        if now <= dt + timedelta(minutes=5):
            out.append((rid,a.text.strip(),t.text))
    return out