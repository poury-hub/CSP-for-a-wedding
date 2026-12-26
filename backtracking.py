from csp_solver import guest
from csp_solver import cSP


def legal_tables(csp, g):
    outp = []
    for t in csp.domains[g.name]:
        g.table = t                
        if csp.constraints(g, csp.variables):
            outp.append(t)
        g.table = None
    return outp

Data = {'assigned': 0 , 'backtracking': 0}

def backt(csp,locations = None):
    if locations is None:
        locations = {}

    if len(locations) == len(csp.variables):
        
        return locations

    unassigned = [g for g in csp.variables if g.name not in locations]
    first = unassigned[0]   #we have no thinking

    for table in legal_tables(csp, first):
        locations[first.name] = table
        first.table = table
        Data['assigned'] += 1
        result = backt(csp, locations)
        if result is not None:
            return result
        del locations[first.name]
        first.table = None

    Data['backtracking'] += 1
    return None