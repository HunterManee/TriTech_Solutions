import Displays.SelectDisplay   as Select
from Objects.Person             import Person
from Objects.Organization       import Organization
from Objects.Building           import Building
from Objects.Lease              import Lease

# PERSON
def getPerson_byRole(cur) -> Person:
    name = input("Enter Name of Role => ")
    sql =   '''
            SELECT		DISTINCT Person.personID, role
            FROM		Person
            INNER JOIN	Person_has_Role	ON Person_has_Role.personID = Person.personID
            INNER JOIN	PersonRole		ON PersonRole.roleID = Person_has_Role.roleID
            WHERE		role LIKE %s

            UNION ALL

            SELECT		DISTINCT Person.personID, role
            FROM		Person
            INNER JOIN	Org_has_Person		ON Org_has_Person.personID = Person.personID
            INNER JOIN	OrganizationRole	ON OrganizationRole.roleID = Org_has_Person.roleID
            WHERE		role LIKE %s;
            '''
    cur.execute(sql, (f"%{name}%", f"%{name}%"))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getPerson_byID(cur, output[0][0])
    return Select.Person_byRole(cur, output)

def getPerson_byOrganization(cur) -> Person:
	name = input("Enter Organization's Name => ")
	sql =	'''
			SELECT		DISTINCT Person.personID, orgName
			FROM		Organization 	
			INNER JOIN	Org_has_Person	ON Org_has_Person.orgID = Organization.orgID
			INNER JOIN	Person ON Person.personID = Org_has_Person.personID
			WHERE		orgName LIKE %s;
			'''
	cur.execute(sql, (f"%{name}%",))
	output = cur.fetchall()
	
	if len(output) == 0: return None
	if len(output) == 1: return getPerson_byID(cur, output[0][0])
	return Select.Person_byOrg(cur, output)
    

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
    return Select.Person_byName(cur, output)


def getPerson_byID(cur, personID: int = None) -> Person:
    if personID == None: 
        personID = input("Enter Person ID => ")
        if(not personID.isdigit()): return None
        else: personID = int(personID)

    sql =   '''
            SELECT firstName, lastName, street, city, state, zip
            FROM Person
            WHERE personID = %s;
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
def getOrgnaization_byDesignation(cur) -> Organization:
    desName = input("Enter Name of Desingation => ")
    sql =   '''
            SELECT 		DISTINCT Organization.orgID, desName
            FROM		Organization
            INNER JOIN	Org_has_Designation	ON Org_has_Designation.orgID = Organization.orgID
            INNER JOIN	Designation			ON Designation.desID = Org_has_Designation.desID
            WHERE		desName LIKE %s; 
            '''
    cur.execute(sql, (f'%{desName}%',))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getOrganization_byID(cur, output[0][0])
    return Select.Organization_byDesingation(cur, output)

def getOrganization_bySpecialty(cur) -> Organization:
    specName = input("Enter Name of Specialty => ")
    sql =   '''
            SELECT		DISTINCT Organization.orgID, specName
            FROM		Organization
            INNER JOIN	Org_has_Contractor	ON Org_has_Contractor.orgID = Organization.orgID
            INNER JOIN	ContractorSpecialty	ON ContractorSpecialty.specID = Org_has_Contractor.specID
            WHERE		specName LIKE %s

            UNION ALL

            SELECT		DISTINCT Organization.orgID, specName
            FROM		Organization
            INNER JOIN	Org_has_Supplier	ON Org_has_Supplier.orgID = Organization.orgID
            INNER JOIN	SupplierSpecialty	ON SupplierSpecialty.specID = Org_has_Supplier.specID
            WHERE		specName LIKE %s;  
            '''
    cur.execute(sql, (f"%{specName}%", f"%{specName}%"))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getOrganization_byID(cur, output[0][0])
    return Select.Organization_bySpecName(cur, output)

def getOrganization_byLocation(cur) -> Organization:
    search = input("Enter Street, City, State, or Zip => ")
    sql =   '''
            SELECT  orgID,
                    CONCAT_WS(' ', street, city, state, zip) AS Location
            FROM    Organization
            WHERE (
                    street LIKE %s
                OR  city   LIKE %s
                OR  state  LIKE %s
                OR  zip    LIKE %s
            )
            AND COALESCE(street, city, state, zip) IS NOT NULL
            ORDER BY state ASC,
                    city ASC,
                    street ASC;
            '''
    cur.execute(sql, (f"%{search}%", f"%{search}%", f"%{search}%", f"%{search}%"))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getOrganization_byID(cur, output[0][0])
    return Select.Organization_byLocation(cur, output)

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
    return Select.Organization_byName(cur, output)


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

# BUILDING
def getUnit_byStatus(cur) -> Building:
	status = input("Enter Unit Status => ")
	sql =	'''
			SELECT 		Building.buildingID, buildingName, unit, 
						squareFeet, spaceTypeID, BuildingSpace.statusID
			FROM 		BuildingSpace
			INNER JOIN	Building ON Building.buildingID = BuildingSpace.buildingID
			INNER JOIN	SpaceStatus ON SpaceStatus.statusID = BuildingSpace.statusID
			WHERE		statusName = %s;
			'''
	cur.execute(sql, (f'{status}',))
	output = cur.fetchall()

	if len(output) == 0: return None
	if len(output) == 1: return getBuilding_byID(cur, output[0][0])
	return Select.Unit__byStatus(cur, output)

def getUnit_byType(cur) -> Building:
    type = input("Enter Unit Type => ")
    sql =   '''
            SELECT  Building.buildingID, buildingName, unit, 
                    squareFeet, BuildingSpace.spaceTypeID, statusID
            FROM 	BuildingSpace
            INNER JOIN	Building ON Building.buildingID = BuildingSpace.buildingID
            INNER JOIN	SpaceType ON SpaceType.spaceTypeID = BuildingSpace.spaceTypeID
            WHERE	typeName LIKE %s;
            '''
    cur.execute(sql, (f'%{type}%',))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getBuilding_byID(cur, output[0][0])
    return Select.Unit__byType(cur, output)

def getUnit_bySize(cur) -> Building:
    size = input("Enter Minimum Unit Size in Square Feet => ")
    if not size.isdigit(): return None
    else: size = int(size)

    sql =   '''
            SELECT  Building.buildingID, buildingName, unit, 
            	    squareFeet, spaceTypeID, statusID
            FROM 	BuildingSpace
            INNER JOIN	Building ON Building.buildingID = BuildingSpace.buildingID
            WHERE	squareFeet >= %s;
            '''

    cur.execute(sql, (size,))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getBuilding_byID(cur, output[0][0])
    return Select.Unit_bySize(cur, output)

def getBuilding_byName(cur) -> Building:
    name = input("Enter Building Name => ")
    sql =   '''
            SELECT  buildingID, buildingName
            FROM    Building
            WHERE   buildingName LIKE %s;
            '''

    cur.execute(sql, (f'%{name}%',))
    output = cur.fetchall()

    if len(output) == 0: return None
    if len(output) == 1: return getBuilding_byID(output[0][0])
    return Select.Building_byName(cur, output)


def getBuilding_byID(cur, buildingID: int = None) -> Building:
    if buildingID is None:
        buildingID = input("Enter Building ID => ")
        if not buildingID.isdigit(): return None
        else: int(buildingID)
        
    sql =   '''
            SELECT		buildingName, street, city, state, zip
            FROM		Building
            WHERE		buildingID = %s;
            '''

    cur.execute(sql, (buildingID, ))
    output = cur.fetchone()
    if output is None: return None

    building = Building()
    building.setBuildingID(buildingID)
    building.populateBuilding(output)

    __BuildingSpace(cur, building)

    return building

def __BuildingSpace(cur, building: Building) -> None:
	buildingID = building.getBuildingID()
	sql =	'''
			SELECT		unit, squareFeet, spaceTypeID, statusID
			FROM		BuildingSpace
			WHERE		buildingID = %s;
			'''
	cur.execute(sql, (buildingID, ))
	output = cur.fetchall()

	for line in output:
		building.populateUnit(line)

# LEASE
def getLease_byBuilding(cur) -> Lease:
	name = input("Enter Building Name => ")
	sql =	'''
			SELECT 		Lease.leaseID, BuildingSpace.buildingID, BuildingSpace.unit, buildingName, leaseStart, leaseEnd
			FROM		Lease
			INNER JOIN	LeasedSpace		ON LeasedSpace.leaseID = Lease.leaseID
			INNER JOIN	BuildingSpace	ON BuildingSpace.buildingID = LeasedSpace.buildingID
									AND BuildingSpace.unit = LeasedSpace.unit
			INNER JOIN	Building		ON Building.buildingID = BuildingSpace.buildingID
			WHERE		buildingName LIKE %s
			ORDER BY	buildingName ASC,
						leaseStart DESC;
			'''

	cur.execute(sql, (f'%{name}%',))
	output = cur.fetchall()

	if(len(output) == 0): return None
	if(len(output) == 1): getLease_byID(cur, output[0][0])
	return Select.Lease_byBuilding(cur, output)


def getLease_byOrganization(cur) -> Lease:
	name = input("Enter Organization's Name => ")
	sql =	'''
			SELECT 		Lease.leaseID, orgName, leaseStart, leaseEnd
			FROM 		Lease
            INNER JOIN 	Organization ON Organization.orgID = Lease.orgID
			WHERE 		orgName LIKE %s
			ORDER BY 	orgName ASC,
						leaseStart DESC;
			'''

	cur.execute(sql, (f'%{name}%',))
	output = cur.fetchall()

	if(len(output) == 0): return None
	if(len(output) == 1): getLease_byID(cur, output[0][0])
	return Select.Lease_byOrg(cur, output)

def getLease_byPerson(cur) -> Lease:
	name = input("Enter Person's Name => ")
	sql =	'''
			SELECT Lease.leaseID, FullName, leaseStart, leaseEnd
			FROM (
				SELECT PersonID, CONCAT (firstName, ' ', lastName) AS FullName
				FROM Person
				) AS People
			INNER JOIN 	Person_has_Lease ON Person_has_Lease.personID = People.personID
			INNER JOIN 	Lease ON Lease.leaseID = Person_has_Lease.leaseID
			WHERE 		FullName LIKE %s
			ORDER BY 	FullName ASC,
						leaseStart DESC;
			'''

	cur.execute(sql, (f'%{name}%',))
	output = cur.fetchall()

	if(len(output) == 0): return None
	if(len(output) == 1): getLease_byID(cur, output[0][0])
	return Select.Lease_byPerson(cur, output)
    

def getLease_byID(cur, leaseID: int = None) -> Lease:
	if leaseID is None:
		leaseID = input("Enter Lease ID => ")
		if not leaseID.isdigit(): return None
		else: leaseID = int(leaseID)

	sql =	'''
			SELECT 	leaseStart, leaseEnd, rent, orgID
			FROM 	Lease
			WHERE	leaseID = %s;
		'''

	cur.execute(sql, (leaseID, ))
	output = cur.fetchone()
	if output is None: return None

	lease = Lease()
	lease.setLeaseID(leaseID)
	lease.populateLease(output)

	__Person_has_Lease(cur, lease)
	__LeaseSpace(cur, lease)

	return lease

def __Person_has_Lease(cur, lease: Lease) -> None:
	leaseID = lease.getLeaseID()

	sql =	'''
			SELECT 		personID
			FROM		Lease
			INNER JOIN	Person_has_Lease ON Person_has_Lease.leaseID = Lease.leaseID
			WHERE		Lease.leaseID = %s;
			'''
    
	cur.execute(sql, (leaseID,))
	output = cur.fetchall()

	for person in output:
		lease.populatePerson(person)

def __LeaseSpace(cur, lease: Lease) -> None:
	leaseID = lease.getLeaseID()

	sql = 	'''
			SELECT		buildingID, unit
            FROM		Lease
            INNER JOIN	LeasedSpace ON LeasedSpace.leaseID = Lease.leaseID
            WHERE		Lease.leaseID = %s
			'''

	cur.execute(sql, (leaseID,))
	output = cur.fetchall()

	for space in output:
		lease.populateSpace(space)
	