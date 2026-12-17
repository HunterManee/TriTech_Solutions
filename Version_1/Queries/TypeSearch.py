

def getContactType(cur) -> dict[int, str]:
    
    sql =   '''
            SELECT * FROM ContactType;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (contactTypeID, contactType) = line
        result[contactTypeID] = contactType

    return result

def getPersonRole(cur) -> dict[int, tuple]:

    sql =   '''
            SELECT * FROM PersonRole;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (roleID, role, description) = line
        result[roleID] = (role, description)

    return result

def getOrgRole_person(cur, personID: int) -> list[tuple]:

    sql =   '''
            SELECT orgID, roleID FROM Org_has_Person
            Where personID = %s;
            '''

    cur.execute(sql, (personID,))
    output = cur.fetchall()

    return output

def getOrg_has_PersonRole(cur) -> dict[int, tuple]:

    sql =   '''
            SELECT * FROM PersonRole_in_Org;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (roleID, role, description) = line
        result[roleID] = (role, description)

    return result