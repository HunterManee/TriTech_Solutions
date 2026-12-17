import Display
from Contact import Contact
from Organization import Organization
from Building import Building
from Lease import Lease
import SelectRecord

def noResults() -> None:
    input("No results found. press ENTER to continue...")
    return None

def contactName(cur) -> Contact:
    name = input("Enter part of the contact's name: ")
    search = f"%{name}%"

    SQL = f'''
            SELECT Contact.contactID, firstName, lastName, contactType, ContactType.contactTypeID, phone, phoneType, email, 
                    Contact.street, Contact.city, Contact.state, Contact.zip, orgName, Organization.orgID
            FROM ContactType
            JOIN Contact_has_Type ON ContactType.contactTypeID = Contact_has_Type.contactTypeID
            JOIN Contact ON Contact_has_Type.contactID = Contact.contactID
            LEFT JOIN ContactPhone ON Contact.contactID = ContactPhone.contactID
            LEFT JOIN Org_has_Contact ON Contact.contactID = Org_has_Contact.contactID
            LEFT JOIN Organization ON Org_has_Contact.orgID = Organization.orgID
            WHERE Contact.firstName LIKE %s
               OR Contact.lastName LIKE %s
               OR CONCAT(Contact.firstName, ' ', Contact.lastName) LIKE %s;
            '''

    cur.execute(SQL, (search, search, search))
    output = cur.fetchall()

    results = {}
    for line in output:
        contactID = line[0]
        if(contactID not in results):
            newContact = Contact()
            newContact.populateContact(line)
            results[contactID] = Contact(newContact)
        else:
            contact = Contact(results[contactID])
            contact.populateContact(line)
            results[contactID] = Contact(contact)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectContact(listResult)
        

def contactOrganization(cur) -> Contact:
    lookup = "orgName"
    name = input("Enter Contact Organization Name: ")

    SQL = f'''
            -- Search contacts
            SELECT Contact.contactID, firstName, lastName, contactType, ContactType.contactTypeID, phone, phoneType, email, 
                    Contact.street, Contact.city, Contact.state, Contact.zip, orgName, Organization.orgID
            FROM ContactType
            JOIN Contact_has_Type ON ContactType.contactTypeID = Contact_has_Type.contactTypeID
            JOIN Contact ON Contact_has_Type.contactID = Contact.contactID
            LEFT JOIN ContactPhone ON Contact.contactID = ContactPhone.contactID
            LEFT JOIN Org_has_Contact ON Contact.contactID = Org_has_Contact.contactID
            LEFT JOIN Organization ON Org_has_Contact.orgID = Organization.orgID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        contactID = line[0]
        if(contactID not in results):
            newContact = Contact()
            newContact.populateContact(line)
            results[contactID] = Contact(newContact)
        else:
            contact = Contact(results[contactID])
            contact.populateContact(line)
            results[contactID] = Contact(contact)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectContact(listResult)


def contactType(cur) -> Contact:
    lookup = "contactType"
    name = input("Enter Contact Type Name: ")

    SQL = f'''
            -- Search contacts
            SELECT Contact.contactID, firstName, lastName, contactType, ContactType.contactTypeID, phone, phoneType, email, 
                    Contact.street, Contact.city, Contact.state, Contact.zip, orgName, Organization.orgID
            FROM ContactType
            JOIN Contact_has_Type ON ContactType.contactTypeID = Contact_has_Type.contactTypeID
            JOIN Contact ON Contact_has_Type.contactID = Contact.contactID
            LEFT JOIN ContactPhone ON Contact.contactID = ContactPhone.contactID
            LEFT JOIN Org_has_Contact ON Contact.contactID = Org_has_Contact.contactID
            LEFT JOIN Organization ON Org_has_Contact.orgID = Organization.orgID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        contactID = line[0]
        if(contactID not in results):
            newContact = Contact()
            newContact.populateContact(line)
            results[contactID] = Contact(newContact)
        else:
            contact = Contact(results[contactID])
            contact.populateContact(line)
            results[contactID] = Contact(contact)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectContact(listResult)

def organizationName(cur) -> Organization:
    lookup = "orgName"
    name = input("Enter Organization Name: ")

    SQL = f'''
            SELECT Organization.orgId, orgName, phone, phoneType, orgType, OrgType.orgTypeID, 
                desName, Designation.designationID, street, city, state, zip, specName, Specialty.specialtyID
            FROM Organization
            LEFT JOIN OrgPhone ON Organization.orgID = OrgPhone.orgID
            LEFT JOIN Org_has_Type ON Organization.orgID = Org_has_Type.orgID
            LEFT JOIN OrgType ON Org_has_Type.orgTypeID = OrgType.orgTypeID
            LEFT JOIN Org_has_Designation ON Organization.orgID = Org_has_Designation.orgID
            LEFT JOIN Designation ON Org_has_Designation.designationID = Designation.designationID
            LEFT JOIN SubcontractorDetails ON Organization.subDetailsID = SubcontractorDetails.subDetailsID
            LEFT JOIN Sub_has_Specialty ON SubcontractorDetails.subDetailsID = Sub_has_Specialty.subDetailsID
            LEFT JOIN Specialty ON Sub_has_Specialty.specialtyID = Specialty.specialtyID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        orgID = line[0]
        if(orgID not in results):
            newOrg = Organization()
            newOrg.populateOrganization(line)
            results[orgID] = Organization(newOrg)
        else:
            org = Organization(results[orgID])
            org.populateOrganization(line)
            results[orgID] = Organization(org)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectOrganization(listResult)

def organizationLocation(cur) -> Organization:

    place = input("Enter part of a street, city, state or zip code: ")
    search = f"%{place}%"


    SQL = f'''
            SELECT Organization.orgId, orgName, phone, phoneType, orgType, OrgType.orgTypeID, 
                desName, Designation.designationID, street, city, state, zip, specName, Specialty.specialtyID
            FROM Organization
            LEFT JOIN OrgPhone ON Organization.orgID = OrgPhone.orgID
            LEFT JOIN Org_has_Type ON Organization.orgID = Org_has_Type.orgID
            LEFT JOIN OrgType ON Org_has_Type.orgTypeID = OrgType.orgTypeID
            LEFT JOIN Org_has_Designation ON Organization.orgID = Org_has_Designation.orgID
            LEFT JOIN Designation ON Org_has_Designation.designationID = Designation.designationID
            LEFT JOIN SubcontractorDetails ON Organization.subDetailsID = SubcontractorDetails.subDetailsID
            LEFT JOIN Sub_has_Specialty ON SubcontractorDetails.subDetailsID = Sub_has_Specialty.subDetailsID
            LEFT JOIN Specialty ON Sub_has_Specialty.specialtyID = Specialty.specialtyID
            WHERE street LIKE %s 
              OR city    LIKE %s
              OR state   LIKE %s
              OR zip     LIKE %s;
            '''

    cur.execute(SQL, (search, search, search, search))
    output = cur.fetchall()

    results = {}
    for line in output:
        orgID = line[0]
        if(orgID not in results):
            newOrg = Organization()
            newOrg.populateOrganization(line)
            results[orgID] = Organization(newOrg)
        else:
            org = Organization(results[orgID])
            org.populateOrganization(line)
            results[orgID] = Organization(org)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectOrganization(listResult)
    

def organizationSpecialty(cur) -> Organization:
    lookup = "specName"
    name = input("Enter Specialty Name: ")

    SQL = f'''
            SELECT Organization.orgId, orgName, phone, phoneType, orgType, OrgType.orgTypeID, 
                desName, Designation.designationID, street, city, state, zip, specName, Specialty.specialtyID
            FROM Organization
            LEFT JOIN OrgPhone ON Organization.orgID = OrgPhone.orgID
            LEFT JOIN Org_has_Type ON Organization.orgID = Org_has_Type.orgID
            LEFT JOIN OrgType ON Org_has_Type.orgTypeID = OrgType.orgTypeID
            LEFT JOIN Org_has_Designation ON Organization.orgID = Org_has_Designation.orgID
            LEFT JOIN Designation ON Org_has_Designation.designationID = Designation.designationID
            LEFT JOIN SubcontractorDetails ON Organization.subDetailsID = SubcontractorDetails.subDetailsID
            LEFT JOIN Sub_has_Specialty ON SubcontractorDetails.subDetailsID = Sub_has_Specialty.subDetailsID
            LEFT JOIN Specialty ON Sub_has_Specialty.specialtyID = Specialty.specialtyID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        orgID = line[0]
        if(orgID not in results):
            newOrg = Organization()
            newOrg.populateOrganization(line)
            results[orgID] = Organization(newOrg)
        else:
            org = Organization(results[orgID])
            org.populateOrganization(line)
            results[orgID] = Organization(org)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectOrganization(listResult)

def organizationDesignation(cur) -> Organization:
    lookup = "desName"
    name = input("Enter Designation Name: ")

    SQL = f'''
            SELECT Organization.orgId, orgName, phone, phoneType, orgType, OrgType.orgTypeID, 
            desName, Designation.designationID, street, city, state, zip, specName, Specialty.specialtyID
            FROM Organization
            LEFT JOIN OrgPhone ON Organization.orgID = OrgPhone.orgID
            LEFT JOIN Org_has_Type ON Organization.orgID = Org_has_Type.orgID
            LEFT JOIN OrgType ON Org_has_Type.orgTypeID = OrgType.orgTypeID
            LEFT JOIN Org_has_Designation ON Organization.orgID = Org_has_Designation.orgID
            LEFT JOIN Designation ON Org_has_Designation.designationID = Designation.designationID
            LEFT JOIN SubcontractorDetails ON Organization.subDetailsID = SubcontractorDetails.subDetailsID
            LEFT JOIN Sub_has_Specialty ON SubcontractorDetails.subDetailsID = Sub_has_Specialty.subDetailsID
            LEFT JOIN Specialty ON Sub_has_Specialty.specialtyID = Specialty.specialtyID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        orgID = line[0]
        if(orgID not in results):
            newOrg = Organization()
            newOrg.populateOrganization(line)
            results[orgID] = Organization(newOrg)
        else:
            org = Organization(results[orgID])
            org.populateOrganization(line)
            results[orgID] = Organization(org)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectOrganization(listResult)

def buildingName(cur) -> Building:
    name = input("Enter Building Name: ")

    SQL =   f'''
            SELECT Building.buildingID, buildName, squareFeet, BuildingSpace.spaceID, unitNo
            FROM BuildingSpace
            JOIN Building ON BuildingSpace.buildingID = Building.buildingID
            WHERE buildName LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        buildingID = line[0]
        if(buildingID not in results):
            newBuilding = Building()
            newBuilding.populateBuilding(line)
            results[buildingID] = Building(newBuilding)
        else:
            building = Building(results[buildingID])
            building.populateBuilding(line)
            results[buildingID] = Building(building)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectBuilding(listResult)

def buildingSize(cur) -> Building:
    size = input("Enter minimum square feet: ").replace(",", "").strip()
    if(not size.isdigit()):
        input("Please enter a whole number, like 20000. \n\npress ENTER to continue...")
        return None
    size = int(size)

    SQL =   f'''
            SELECT Building.buildingID, buildName, squareFeet, BuildingSpace.spaceID, unitNo
            FROM BuildingSpace
            JOIN Building ON BuildingSpace.buildingID = Building.buildingID
            WHERE squareFeet >= %s;
            '''

    cur.execute(SQL, (size,))
    output = cur.fetchall()

    results = {}
    for line in output:
        buildingID = line[0]
        if(buildingID not in results):
            newBuilding = Building()
            newBuilding.populateBuilding(line)
            results[buildingID] = Building(newBuilding)
        else:
            building = Building(results[buildingID])
            building.populateBuilding(line)
            results[buildingID] = Building(building)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectBuilding(listResult)

def buildingVacancies(cur) -> Building:
    SQL =   f'''
            SELECT  Building.buildingID, buildName, squareFeet, BuildingSpace.spaceID,
                    unitNo, Lease.leaseID, lessee
            FROM Building
            JOIN BuildingSpace 
                ON Building.buildingID = BuildingSpace.buildingID
            LEFT JOIN LeasedSpace 
                ON BuildingSpace.spaceID = LeasedSpace.spaceID
            LEFT JOIN Lease 
                ON LeasedSpace.leaseID = Lease.leaseID
            WHERE NOT EXISTS (
                SELECT 1
                FROM LeasedSpace LS
                JOIN Lease L ON LS.leaseID = L.leaseID
                WHERE LS.spaceID = BuildingSpace.spaceID
                    AND L.leaseStart <= CURRENT_DATE
                    AND L.leaseEnd >= CURRENT_DATE
            );
            '''

    cur.execute(SQL)
    output = cur.fetchall()

    results = {}
    for line in output:
        buildingID = line[0]
        if(buildingID not in results):
            newBuilding = Building()
            newBuilding.populateBuilding(line)
            results[buildingID] = Building(newBuilding)
        else:
            building = Building(results[buildingID])
            building.populateBuilding(line)
            results[buildingID] = Building(building)
    
    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectBuilding(listResult)

def leaseName(cur) -> Lease:
    lookup = "lessee"
    name = input("Enter Lessee Name: ")

    SQL = f'''
            SELECT Lease.leaseID, lessee, orgName, leaseStart, leaseEnd, rent, squareFeet, buildName, unitNo
            FROM Building
            JOIN BuildingSpace ON Building.buildingID = BuildingSpace.buildingID
            JOIN LeasedSpace ON BuildingSpace.spaceID = LeasedSpace.spaceID
            JOIN Lease ON LeasedSpace.leaseID = Lease.leaseID
            LEFT JOIN Organization ON Lease.orgID = Organization.orgID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        leaseID = line[0]
        if(leaseID not in results):
            newLease = Lease()
            newLease.populateLease(line)
            results[leaseID] = Lease(newLease)
        else:
            lease = Lease(results[leaseID])
            lease.populateLease(line)
            results[leaseID] = Lease(lease)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectLease(listResult)

def leaseOrganization(cur) -> Lease:
    lookup = "orgName"
    name = input("Enter Organization Name: ")

    SQL = f'''
            SELECT Lease.leaseID, lessee, orgName, leaseStart, leaseEnd, rent, squareFeet, buildName, unitNo
            FROM Building
            JOIN BuildingSpace ON Building.buildingID = BuildingSpace.buildingID
            JOIN LeasedSpace ON BuildingSpace.spaceID = LeasedSpace.spaceID
            JOIN Lease ON LeasedSpace.leaseID = Lease.leaseID
            LEFT JOIN Organization ON Lease.orgID = Organization.orgID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        leaseID = line[0]
        if(leaseID not in results):
            newLease = Lease()
            newLease.populateLease(line)
            results[leaseID] = Lease(newLease)
        else:
            lease = Lease(results[leaseID])
            lease.populateLease(line)
            results[leaseID] = Lease(lease)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectLease(listResult)

def leaseBulding(cur) -> Lease:
    lookup = "buildName"
    name = input("Enter Building Name: ")

    SQL = f'''
            SELECT Lease.leaseID, lessee, orgName, leaseStart, leaseEnd, rent, squareFeet, buildName, unitNo
            FROM Building
            JOIN BuildingSpace ON Building.buildingID = BuildingSpace.buildingID
            JOIN LeasedSpace ON BuildingSpace.spaceID = LeasedSpace.spaceID
            JOIN Lease ON LeasedSpace.leaseID = Lease.leaseID
            LEFT JOIN Organization ON Lease.orgID = Organization.orgID
            WHERE {lookup} LIKE %s;
            '''

    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    results = {}
    for line in output:
        leaseID = line[0]
        if(leaseID not in results):
            newLease = Lease()
            newLease.populateLease(line)
            results[leaseID] = Lease(newLease)
        else:
            lease = Lease(results[leaseID])
            lease.populateLease(line)
            results[leaseID] = Lease(lease)

    listResult = list(results.values())
    if(len(listResult) == 0): return noResults()
    if(len(listResult) == 1): return listResult[0]
    return SelectRecord.selectLease(listResult)
