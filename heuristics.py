def legal_tables(csp, g):
    outp = []
    for t in csp.domains[g.name]:
        g.table = t                
        if csp.constraints(g, csp.variables):
            outp.append(t)
        g.table = None
    return outp


def degree(csp, g):
    count = 0

    for other in csp.variables:
        if other is g:                  # khdesh nist
            continue

        if other.name in g.family:      
            count += 1
        elif other.name == g.confilict: 
            count += 1

    return count


def select_guest(csp, unassigned):    #mrv
    best_guest = None
    bestC = 0
    bestD = 0

    for guest in unassigned:
        count = len(legal_tables(csp, guest))                 # تعداد میزهای مجاز

        guest_degree = degree(csp, guest)

        if best_guest is None:              # اولین نفر
            better = True
        elif count < bestC:            # میزهای کمتری دارد (MRV)
            better = True
        elif count == bestC and guest_degree > bestD:
            better = True                # مساوی، ولی درجه‌ی بیشتر
        else:
            better = False

        if better:
            best_guest = guest
            bestC = count
            bestD = guest_degree

    return best_guest


def order_tables(csp, current, unassigned):  #lcv

    def score(table):
        current.table = table                 # beshin
        options = 0

        others = [g for g in unassigned if g is not current]
        for other in others:
            options += len(legal_tables(csp, other))

        current.table = None                  # pasho
        return options

    tables = legal_tables(csp, current)
    return sorted(tables, key=score, reverse=True) #aval bozorg tara