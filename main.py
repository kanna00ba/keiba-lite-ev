from core.snapshot import init_db
from core.cleanup import purge
import uvicorn

# DB初期化
init_db()

# 古いデータ削除
purge()

if __name__=="__main__":
    uvicorn.run("web.app:app", host="0.0.0.0", port=3000)