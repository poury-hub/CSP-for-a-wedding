import time
from csp_solver import guest, cSP
from constraints import G_checker
from backtracking import backt, Data
from inference import forward_check , ac3
import pandas as pd
import json

with open("input.json", encoding="utf-8") as f:
    data = json.load(f)


rows = []
def run(x,use_mrv=False, use_lcv=False, use_forward_check=False, use_ac3=False):
    guests = []
    domains = {}
    for item in data[x]["guests"]:
        g = guest(**item)
        guests.append(g)
        domains[g.name] = list(data[x]["tables"])

    csp = cSP(guests, domains, G_checker)

    
    Data['assigned'] = 0
    Data['backtracking'] = 0       
    Data['removed'] = 0                          #full reset of the data

    start = time.perf_counter()
    result = backt(csp, locations=None, active_mrv=use_mrv, active_lcv=use_lcv , prediction_func=forward_check if use_forward_check else ac3 if use_ac3 else None)
    runtime = time.perf_counter() - start

    print("MRV:", use_mrv, "LCV:", use_lcv , "Forward Check:", use_forward_check , "AC3:", use_ac3)
    print("solved:",  Data, runtime)

    row = {
        "Problem": x+1,
        "MRV": use_mrv,
        "LCV": use_lcv,
        "Forward Check": use_forward_check,
        "AC3": use_ac3,
        "Assigned": Data['assigned'],
        "Backtracking": Data['backtracking'],
        "Removed": Data['removed'],
        "Runtime": runtime
    }
    
    
    if result is None:
        row["Result"] = "No valid seating"
    else:
        row["Result"] = "Solved"
    
    for table in data[x]["tables"]:
        row[f"Table {table}"] = " ".join([g.name for g in guests if g.table == table])

    rows.append(row)

for x in range(len(data)):
    run(x)                                               
    run(x, use_mrv=True)                                   
    run(x, use_mrv=True, use_lcv=True)                     
    run(x, use_forward_check=True)                         
    run(x, use_mrv=True, use_lcv=True, use_forward_check=True)
    run(x, use_mrv=True, use_lcv=True, use_ac3=True)


df = pd.DataFrame(rows)
df.to_csv("results.csv", index=False)