from heuristics import legal_tables

def forward_check(csp, current, unassigned):
    removed = 0

    others = [g for g in unassigned if g is not current]

    for other in others:
        new_tables = legal_tables(csp, other)
        removed += len(csp.domains[other.name]) - len(new_tables)
        csp.domains[other.name] = new_tables
        if len(new_tables) == 0:
            return False, removed
    return True, removed

