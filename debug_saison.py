import sys, json, os
sys.path.insert(0, ".")
from comparer_builds import Client
c = Client(os.environ["FELLOWSHIP_CLIENT_ID"], os.environ["FELLOWSHIP_CLIENT_SECRET"])
def q(b):
    try: return c.query(b)
    except Exception as e: return f"ERR {e}"
print(json.dumps(q("worldData { expansions { id name zones { id name frozen encounters { id name } partitions { id name default } } } }"))[:6000])
print(json.dumps(q("worldData { zones { id name frozen encounters { id name } partitions { id name default } } }"))[:6000])
r = q('worldData { encounter(id: 150024) { name zone { id name } characterRankings(specName: "Helena", page: 1) } }')
if isinstance(r, dict):
    cr = r["worldData"]["encounter"]["characterRankings"]
    if isinstance(cr, str): cr = json.loads(cr)
    print(r["worldData"]["encounter"]["zone"], {k: v for k, v in cr.items() if k != "rankings"})
    for x in cr.get("rankings", [])[:3]: print({k: x.get(k) for k in ("name","startTime","amount","score","duration","report")})
else: print(r)
