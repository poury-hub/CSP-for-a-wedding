from heuristics import legal_tables

def forward_check(csp, current, unassigned):
    removed = 0

    others = [g for g in unassigned if g is not current]

    for other in others:
        new_tables = legal_tables(csp, other)
        removed += len(csp.domains[other.name]) - len(new_tables)
        csp.domains[other.name] = new_tables
        if len(new_tables) == 0:
             return True, removed      # we have a problem
    return False, removed             # everything is fine


def ability_to_sit(csp, x, table, y):  #if x sits at table can y sit anywhere?
    x.table = table                     
    y_tables = legal_tables(csp, y)     
    x.table = None
    return len(y_tables) > 0     


def ac3(csp, current, unassigned):
    problem, removed = forward_check(csp, current, unassigned)
    if problem:
        return True, removed                    #forward check inside the AC

    others = [g for g in unassigned if g is not current]

    queue = []
    for x in others:
        for y in others:
            if x is not y:
                queue.append((x, y))

    while queue:
        x, y = queue.pop(0)
        changed = False

        for table in list(csp.domains[x.name]):
            if not ability_to_sit(csp, x, table, y):
                csp.domains[x.name].remove(table)
                removed += 1
                changed = True

        if len(csp.domains[x.name]) == 0:
            return True, removed                #we have a problem

        if changed:
            for z in others:
                if z is not x and z is not y:
                    queue.append((z, x))

    return False, removed




