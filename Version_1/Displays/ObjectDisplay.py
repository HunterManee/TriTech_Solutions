import Queries.ObjectSearch     as Object
import Queries.SecondarySearch  as Secondary
from Objects.Person             import Person
from Objects.Organization       import Organization
from Objects.Building           import Building
from Objects.Lease              import Lease
from datetime                   import date

def displayPerson(cur, person: Person, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("FullName", "Location", 
                        "Contact", "PersonRole", "OrgRole")

    print("=" * 60)
    if "FullName" in printOptions: 
        print("Full Name")
        print(f'   {"L->First:":30}{person.getFirstName()}')
        print(f'   {"L->Last:":30}{person.getLastName()}')

    if "Location" in printOptions:
        print("Location")
        print(f'   {"L->Street:":30}{person.getStreet()}')
        print(f'   {"L->City:":30}{person.getCity()}')
        print(f'   {"L->State:":30}{person.getState()}')
        print(f'   {"L->Zip:":30}{person.getZip()}')

    if "Contact" in printOptions:
        contactTypes = Secondary.ContactType(cur)
        print("Contact")
        for contact, contactTypeID in person.getContact():
            print(f'   {"L->" + contactTypes[contactTypeID] + ":":30}{contact}')

    if "PersonRole" in printOptions:
        personRole = Secondary.PersonRole(cur)
        print("Person Role")
        for roleID in person.getPerRole():
            (role, description) = personRole[roleID]
            print(f'   {"L->":30}{role}')

    if "OrgRole" in printOptions:
        Person_in_Org = Secondary.personOrg_has_Person(cur, person.getPersonID())
        orgRole = Secondary.OrganizationRole(cur)
        print("Organization Role")
        for orgID, roleID in Person_in_Org:
            org = Object.getOrganization_byID(cur, orgID)
            (role, description) = orgRole[roleID]
            print(f'   {"L->" + role + ":":30}{org.getOrgName()}')
    print("=" * 60)

def displayOrganization(cur, org: Organization, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("OrgName", "Location", "Contact",
                        "OrgType", "Designation", "Supplier",
                        "Contractor", "OrgRole")

    print("=" * 60)
    if "OrgName" in printOptions:
        print("Organization")
        print(f'   {"L->Name:":30}{org.getOrgName()}')

    if "Location" in printOptions:
        print("Location")
        print(f'   {"L->Street:":30}{org.getStreet()}')
        print(f'   {"L->City:":30}{org.getCity()}')
        print(f'   {"L->State:":30}{org.getState()}')
        print(f'   {"L->Zip:":30}{org.getZip()}')

    if "Contact" in printOptions:
        contactTypes = Secondary.ContactType(cur)
        print("Contact")
        for contact, contactTypeID in org.getContact():
            print(f'   {"L->" + contactTypes[contactTypeID] + ":":30}{contact}')

    if "OrgType" in printOptions:
        orgTypes = Secondary.OrgType(cur)
        print("Organization Type")
        for orgTypeID in org.getOrgType():
            (orgType, description) = orgTypes[orgTypeID]
            print(f'   {"L->":30}{orgType}')

    if "Designation" in printOptions:
        designations = Secondary.Designation(cur)
        print("Designation")
        for desID in org.getDesignation():
            (desName, description) = designations[desID]
            print(f'   {"L->":30}{desName}')

    if "Supplier" in printOptions:
        supplier = Secondary.Supplier(cur)
        print("Supplier")
        for specID in org.getSupplier():
            (specName, description) = supplier[specID]
            print(f'   {"L->":30}{specName}')

    if "Contractor" in printOptions:
        contractor = Secondary.Contractor(cur)
        print("Contractor")
        for specID in org.getContractor():
            (specName, description) = contractor[specID]
            print(f'   {"L->":30}{specName}')

    if "OrgRole" in printOptions:
        Person_in_Org = Secondary.orgOrg_has_Person(cur, org.getOrgID())
        orgRole = Secondary.OrganizationRole(cur)
        print("Organization Role")
        for personID, roleID in Person_in_Org:
            person = Object.getPerson_byID(cur, personID)
            (role, description) = orgRole[roleID]
            print(f'   {"L->" + role + ":":30}{person.getFirstName()} {person.getLastName()}')
    print("=" * 60)
    
def displayBuilding(cur, building: Building, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("BuildingName", "Location", "Unit")

    print("=" * 60)
    if "BuildingName" in printOptions:
        print("Building")
        print(f'   {"L->Name:":30}{building.getBuildingName()}')

    if "Location" in printOptions:
        print("Location")
        print(f'   {"L->Street:":30}{building.getStreet()}')
        print(f'   {"L->City:":30}{building.getCity()}')
        print(f'   {"L->State:":30}{building.getState()}')
        print(f'   {"L->Zip:":30}{building.getZip()}')

    if "Unit" in printOptions:
        print('-' * 60)
        print(f' {"Unit":^5} | {"Size (sqft)"} | {"Type":^16} | {"Status":^17}')
        print('-' * 60)
        spaceType = Secondary.SpaceType(cur)
        spaceStatus = Secondary.SpaceStatus(cur)
        for unit in building.getUnit():
            if unit[1] is None:
                print(f' {unit[0]:^5} | {"N/A":^11} | {spaceType[unit[2]]:^16} | {spaceStatus[unit[3]]:^17}')
            else:
                print(f' {unit[0]:^5} | {unit[1]:^11} | {spaceType[unit[2]]:^16} | {spaceStatus[unit[3]]:^17}')

    print("=" * 60)

def displayLease(cur, lease: Lease, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("LifeTime", "Rent", "Person",
                        "Organization", "Space")

    print("=" * 60)

    if "LifeTime" in printOptions:
        print("Life Time")
        (start, end) = lease.getLifeTime()
        print(f'   {"L->Start:":30}{start}')
        print(f'   {"L->End:":30}{end}')

    if "Rent" in printOptions:
        print("Rent")
        print(f'   {"L->":30}{lease.getRent()}')

    if "Person" in printOptions:
        print("Person")
        for personID in lease.getPerson():
            person = Object.getPerson_byID(cur, personID)
            print(f'   {"L->":30}{person.getFirstName()} {person.getLastName()}')
            
    if "Organization" in printOptions:
        print("Oranization")
        orgID = lease.getOrgID()
        if(orgID is not None): 
            org = Object.getOrganization_byID(cur, orgID)
            print(f'   {"L->":30}{org.getOrgName()}')

    if "Space" in printOptions:
        print("Building")
        spaceType = Secondary.SpaceType(cur)
        currnetId = None
        building = None
        for buildingID, unit in lease.getSpace():
            if buildingID != currnetId:
                currnetId = buildingID
                building = Object.getBuilding_byID(cur, buildingID)
                print(f'   {"L->Name:":30}{building.getBuildingName()}')
                print('-' * 60)
                print(f'{"":10}{"Unit":^5} | {"Size (sqft)"} | {"Type":^16}')
                print('-' * 60)
            (squareFeet, spaceTypeID, statusID) = Secondary.BuildingSpace(cur, buildingID, unit)
            if squareFeet is None:
                print(f'{"":10}{unit:^5} | {"N/A":^11} | {spaceType[spaceTypeID]:^16}')
            else:
                print(f'{"":10}{unit:^5} | {squareFeet:^11} | {spaceType[spaceTypeID]:^16}')

    print("=" * 60)

