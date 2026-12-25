from csp_solver import guest



def G_checker(guest , guest_list):
    people_at_table = [g for g in guest_list if g.table == guest.table]

    if len(people_at_table) > 5:
        return False
    
    if guest.elderly:
        if guest.table != 1:
            return False
     
    for g in people_at_table:
        if g.name == guest.confilict:
            return False
    
    others = [g for g in people_at_table if g.family != guest.family]
    if 5 - len(others) < len(guest.family):
        return False
   
    family = [g for g in guest_list if g.name in guest.family]
    for g in family:
        if g.table != guest.table and g.table is not None:
            return False


    return True
    
    