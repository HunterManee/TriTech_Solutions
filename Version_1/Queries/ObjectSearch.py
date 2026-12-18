import Displays.SelectDisplay   as Select
from Objects.Person             import Person
from Objects.Organization       import Organization

# PERSON

def getPerson_byContact(cur) -> Person:
    contact = input("Enter Person's Contact => ")
    sql =   '''
            SELECT personID 
            FROM Person_has_Contact
            WHERE contact = %s;
            '''
    cur.execute(sql, (contact, ))
    output = cur.fetchone()
    if output is None: return None
    (personID,) = output
    return getPerson_byID(cur, personID)


def getPerson_byName(cur) -> Person:
    name = input("Enter Person's Name => ")
    sql =   '''
            SELECT PersonID, FullName
            FROM (
                SELECT PersonID, CONCAT (firstName, ' ', lastName) AS FullName
                FROM Person
                )
            AS People
            WHERE FullName LIKE %s;
            '''
    cur.execute(sql, (f"%{name}%",))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getPerson_byID(cur, output[0][0])
    return Select.selectPerson(cur, output)


def getPerson_byID(cur, personID: int = None) -> Person:
    if personID == None: 
        personID = input("Enter Person ID => ")
        if(not personID.isdigit()): return None
        else: personID = int(personID)

    sql =   '''
            SELECT firstName, lastName, street, city, state, zip
            FROM Person
            WHERE personID = %s
            '''
    cur.execute(sql, (personID,))
    output = cur.fetchone()
    if(output is None): return None
    
    person = Person()
    person.setPersonID(personID)
    person.populatePerson(output)

    __Person_has_Role(cur, person)
    __Person_has_Contact(cur, person)
    __personOrg_has_Person(cur, person)

    return person


def __Person_has_Role(cur, person: Person) -> None:
    personID = person.getPersonID()
    sql =   '''
            SELECT roleID
            FROM Person_has_Role
            WHERE personID = %s;
            '''
    cur.execute(sql, (personID,))
    output = cur.fetchall()

    for line in output:
        person.populatePerson_has_Role(line)

def __Person_has_Contact(cur, person: Person) -> None:
    personID = person.getPersonID()
    sql =   '''
            SELECT contact, contactTypeID
            FROM Person_has_Contact
            WHERE personID = %s;
            '''
    cur.execute(sql, (personID,))
    output = cur.fetchall()

    for line in output:
        person.populatePerson_has_Contact(line)

def __personOrg_has_Person(cur, person: Person) -> None:
    personID = person.getPersonID()
    sql =   '''
            SELECT orgID, roleID
            FROM Org_has_Person
            WHERE personID = %s;
            '''
    cur.execute(sql, (personID,))
    output = cur.fetchall()

    for line in output:
        person.populateOrg_has_Person(line)

#ORGANIZATION

def getOrganization_byContact(cur) -> Organization:
    contact = input("Enter Organization's Contact: ")
    sql =   '''
            SELECT orgID 
            FROM Org_has_Contact
            WHERE contact = %s;
            '''
    cur.execute(sql, (contact, ))
    output = cur.fetchone()
    if output is None: return None
    (orgID,) = output
    return getOrganization_byID(cur, orgID)

def getOrganization_byName(cur) -> Organization:
    name = input("Enter Organization's Name => ")
    sql =   '''
            SELECT orgID, orgName
            FROM Organization
            WHERE orgName LIKE %s;
            '''
    cur.execute(sql, (f"%{name}%",))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getOrganization_byID(cur, output[0][0])
    return Select.selectOrganization(cur, output)


def getOrganization_byID(cur, orgID: int = None) -> Organization:
    if orgID is None:
        orgID = input("Enter Organization ID => ")
        if not orgID.isdigit(): return None
        else: orgID = int(orgID)

    sql =   '''
            SELECT orgName, street, city, state, zip
            FROM Organization
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchone()
    if output is None: return None

    org = Organization()
    org.setOrgID(orgID)
    org.populateOrg(output)

    __Org_has_Contact(cur, org)
    __Org_has_Type(cur, org)
    __Org_has_Designation(cur, org)
    __Org_has_Supplier(cur, org)
    __Org_has_Contractor(cur, org)
    __orgOrg_has_Person(cur, org)

    return org

def __Org_has_Contact(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT contact, contactTypeID
            FROM Org_has_Contact
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrg_has_Contact(line)

def __Org_has_Type(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT orgTypeID
            FROM Org_has_Type
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrgType(line)

def __Org_has_Designation(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT desID
            FROM Org_has_Designation
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrg_has_Designation(line)

def __Org_has_Supplier(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT specID
            FROM Org_has_Supplier
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrg_has_Supplier(line)

def __Org_has_Contractor(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT specID
            FROM Org_has_Contractor
            WHERE orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrg_has_Contractor(line)

def __orgOrg_has_Person(cur, org: Organization):
    orgID = org.getOrgID()
    sql =   '''
            SELECT personID, roleID
            FROM Org_has_Person
            WHERE orgID = %s;
            '''
    
    cur.execute(sql, (orgID,))
    output = cur.fetchall()

    for line in output:
        org.populateOrg_has_Person(line)