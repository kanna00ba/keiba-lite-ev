import os
DB_PATH=os.path.join(os.environ["HOME"],"keiba-lite-ev","odds.db")
BET_TYPES={"win":"単勝","place":"複勝","quinella":"馬連"}
SURGE_THRESHOLD=0.15   # 人気急変判定