import time
from csp_solver import guest, cSP
from constraints import G_checker
from backtracking import backt, Data
from inference import forward_check , ac3
import pandas as pd
import json

with open("input.json", encoding="utf-8") as f:
    data = json.load(f)

def run(use_mrv=False, use_lcv=False, use_forward_check=False, use_ac3=False):
    guests = []
    domains = {}
    for item in data["guests"]:
        g = guest(**item)
        guests.append(g)
        domains[g.name] = list(data["tables"])

    csp = cSP(guests, domains, G_checker)

    
    Data['assigned'] = 0
    Data['backtracking'] = 0       
    Data['removed'] = 0                          #full reset of the data

    start = time.perf_counter()
    result = backt(csp, locations=None, active_mrv=use_mrv, active_lcv=use_lcv , prediction_func=forward_check if use_forward_check else ac3 if use_ac3 else None)
    runtime = time.perf_counter() - start

    print("MRV:", use_mrv, "LCV:", use_lcv , "Forward Check:", use_forward_check , "AC3:", use_ac3)
    print("solved:",  Data, runtime)


run()                                               
run(use_mrv=True)                                   
run(use_mrv=True, use_lcv=True)                     
run(use_forward_check=True)                         
run(use_mrv=True, use_lcv=True, use_forward_check=True)
run(use_mrv=True, use_lcv=True, use_ac3=True)


rows = []
for use_mrv in [False, True]:
    for use_lcv in [False, True]:
        for use_forward_check in [False, True]:
            for use_ac3 in [False, True]:
                Data['assigned'] = 0
                Data['backtracking'] = 0       
                Data['removed'] = 0                          #full reset of the data

                start = time.perf_counter()
                result = backt(cSP, locations=None, active_mrv=use_mrv, active_lcv=use_lcv , prediction_func=forward_check if use_forward_check else ac3 if use_ac3 else None)
                runtime = time.perf_counter() - start

                rows.append({
                    "MRV": use_mrv,
                    "LCV": use_lcv,
                    "Forward Check": use_forward_check,
                    "AC3": use_ac3,
                    "Assigned": Data['assigned'],
                    "Backtracking": Data['backtracking'],
                    "Removed": Data['removed'],
                    "Runtime": runtime
                })

df = pd.DataFrame(rows)
df.to_csv("results.csv", index=False)