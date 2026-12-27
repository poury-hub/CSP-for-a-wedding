def legal_tables(csp, g):
    outp = []
    for t in csp.domains[g.name]:
        g.table = t                
        if csp.constraints(g, csp.variables):
            outp.append(t)
        g.table = None
    return outp