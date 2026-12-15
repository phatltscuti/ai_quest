"""Expected answers, computed independently of Muse."""
import csv, collections
from pathlib import Path
W=Path(__file__).parent/"workspace"; m={}; it=collections.Counter(); q=collections.Counter()
for f in sorted(W.rglob("sales_2026-*.csv")):
    r=0
    for x in csv.DictReader(open(f,encoding="utf-8")):
        v=int(x["qty"])*int(x["unit_price_usd"]); r+=v; it[x["item"]]+=v; q[x["item"]]+=int(x["qty"])
    m[f.stem[-7:]]=r
print("revenue by month",m,"total",sum(m.values())); print("revenue by item",it.most_common()); print("qty by item",q.most_common())
log=next(W.rglob("app.log")).read_text().splitlines(); e=[l for l in log if "ERROR" in l]; print("errors",len(e),"of",len(log)); print(*e,sep="\n")
