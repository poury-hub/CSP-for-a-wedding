from csp_solver import guest



def C_checker(guest , guest_list):


    people_at_table = [g for g in guest_list if g.table == guest.table]

    if len(people_at_table) >= 5:
        return False
    else:
        return True


    if guest.elderly:
        if guest.table == 1:
            return True
        else:
            return False

    for g in people_at_table:
        if g.name == guest.confilict:
            return False
        else:
            return True

    if 4 - len(people_at_table) > len(guest.family):
        return False
    else:
        return True
    
    
    