import Displays.SelectDisplay   as Select
from Objects.Person             import Person
from Objects.Organization       import Organization

def getPerson_byContact(cur) -> Person:
    name = input("Enter Person's Contact => ")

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
    personID = Select.selectPerson(cur, output)
    if personID is None: return None
    return getPerson_byID(cur, personID)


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




def getOrganization_byID(cur, orgID: int = None) -> Organization:
    if orgID is None:
        orgID = input("Enter Organization ID => ")
        if not orgID.isdigit(): return None
        else: orgID = int(orgID)

    sql =   '''
            SELECT orgName, street, city, state, zip
            From Organization
            Where orgID = %s;
            '''

    cur.execute(sql, (orgID,))
    output = cur.fetchone()
    if output is None: return None

    org = Organization()
    org.setOrgID(orgID)
    org.populateOrg(output)

    # CONTACT
    # ORGANIZATION TYPE
    # DESIGNATION
    # SUPPLIER
    # CONTRACTOR
    # PERSON ROLE
    
    return org
