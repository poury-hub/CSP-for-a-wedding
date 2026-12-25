from csp_solver import guest



def C_checker(guest , guest_list):
    people_at_table = [g for g in guest_list if g.table == guest.table]

    if len(people_at_table) >= 5:
        return False
    
    if guest.elderly:
        if guest.table != 1:
            return False
     
    for g in people_at_table:
        if g.name == guest.confilict:
            return False
     
    if 4 - len(people_at_table) > len(guest.family):
        return False
   
    return True
    