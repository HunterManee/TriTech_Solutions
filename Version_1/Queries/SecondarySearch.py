


def ContactType(cur) -> dict[int, str]:
    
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

def PersonRole(cur) -> dict[int, tuple]:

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

def personOrg_has_Person(cur, personID: int) -> list[tuple]:

    sql =   '''
            SELECT orgID, roleID FROM Org_has_Person
            Where personID = %s;
            '''

    cur.execute(sql, (personID,))
    output = cur.fetchall()

    return output

def OrganizationRole(cur) -> dict[int, tuple]:

    sql =   '''
            SELECT * FROM OrganizationRole;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (roleID, role, description) = line
        result[roleID] = (role, description)

    return result

def OrgType(cur) -> dict[int, tuple]:

    sql =   '''
            SELECT * FROM OrgType;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (orgTypeID, orgType, description) = line
        result[orgTypeID] = (orgType, description)

    return result

def Designation(cur) -> dict[int, tuple]:

    sql =   '''
            SELECT * FROM Designation;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (desID, desName, description) = line
        result[desID] = (desName, description)

    return result

def Supplier(cur) -> dict[int, tuple]:
    sql =   '''
            SELECT * FROM SupplierSpecialty;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (specID, specName, description) = line
        result[specID] = (specName, description)

    return result

def Contractor(cur) -> dict[int, tuple]:
    sql =   '''
            SELECT * FROM ContractorSpecialty;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (specID, specName, description) = line
        result[specID] = (specName, description)

    return result

def orgOrg_has_Person(cur, orgID: int) -> list[tuple]:

    sql =   '''
            SELECT personID, roleID FROM Org_has_Person
            Where orgID = %s;
            '''
    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    return output

def SpaceType(cur) -> dict[int, str]:
    sql =   '''
            SELECT * FROM SpaceType;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (spaceTypeID, typeName) = line
        result[spaceTypeID] = typeName

    return result

def SpaceStatus(cur) -> dict[int, str]:
    sql =   '''
            SELECT * FROM SpaceStatus;
            '''
    cur.execute(sql)
    output = cur.fetchall()

    result = {}
    for line in output:
        (statusID, status) = line
        result[statusID] = status

    return result

def BuildingSpace(cur, buildingID, unit) -> tuple:
    '''  return => (squareFeet: int, spaceTypeID: int, statusID: int) '''
    sql =   '''
            SELECT	squareFeet, spaceTypeID, statusID
            FROM	BuildingSpace
            WHERE	buildingID = %s
                AND	unit = %s;
            '''

    cur.execute(sql, (buildingID, unit))
    return cur.fetchone()