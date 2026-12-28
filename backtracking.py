from csp_solver import guest
from csp_solver import cSP
from heuristics import legal_tables, select_guest, order_tables



Data = {'assigned': 0, 'backtracking': 0, 'removed': 0}

def backt(csp, locations=None, active_lcv=False, active_mrv=False, prediction_func=None):
    if locations is None:
        locations = {}

    if len(locations) == len(csp.variables):
        
        return locations

    unassigned = [g for g in csp.variables if g.name not in locations]


    if active_mrv:
        first = select_guest(csp, unassigned)
    else:
        first = unassigned[0]   #we have no thinking

    if active_lcv:
        tables = order_tables(csp, first, unassigned)
    else:
        tables = legal_tables(csp, first)   #we go to the tables that we can without thinking


    for table in tables:
        locations[first.name] = table
        first.table = table
        Data['assigned'] += 1


        saved = {}
        for name in csp.domains:
            saved[name] = list(csp.domains[name])


        ok = True
        if prediction_func is not None:
            ok, removed = prediction_func(csp, first, remaining)
            Data['removed'] += removed

        if ok:
            result = backt(csp, locations, active_lcv, active_mrv, prediction_func)
            if result is not None:
                return result

        else:
            result = backt(csp, locations, active_mrv=active_mrv, active_lcv=active_lcv)
        if result is not None:
            return result


        del locations[first.name]
        first.table = None

    Data['backtracking'] += 1
    return None