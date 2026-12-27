import time
from csp_solver import guest, cSP
from constraints import G_checker
from backtracking import backt, Data
import json

with open("input.json", encoding="utf-8") as f:
    data = json.load(f)

def run(use_mrv, use_lcv):
    # هر بار مهمان‌ها از نو ساخته می‌شوند
    guests = []
    domains = {}
    for item in data["guests"]:
        g = guest(**item)
        guests.append(g)
        domains[g.name] = list(data["tables"])

    csp = cSP(guests, domains, G_checker)

    # شمارنده‌ها را صفر کن
    Data['assigned'] = 0
    Data['backtracking'] = 0

    start = time.perf_counter()
    result = backt(csp, locations=None, active_mrv=use_mrv, active_lcv=use_lcv)
    runtime = time.perf_counter() - start

    print("MRV:", use_mrv, "LCV:", use_lcv)
    print("solved:",  Data, runtime)


run(False, False)
run(True, False)
run(True, True)