import time
from csp_solver import guest, cSP
from constraints import G_checker
from backtracking import backt, Data
import json

with open("input.json", encoding="utf-8") as f:
    data = json.load(f)

guests = [guest(**item) for item in data["guests"]]
domains = {g.name: list(data["tables"]) for g in guests}
csp = cSP(guests, domains, G_checker)

start = time.perf_counter()
result = backt(csp)
elapsed = time.perf_counter() - start

if result is None:
    print("No valid seating exists")
else:
    for t in [1, 2, 3]:
        print("Table", t, [name for name, table in result.items() if table == t])

print(Data)
print(f"{elapsed:.4f} s")