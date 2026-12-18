import Queries.TypeSearch   as Type
import Queries.ObjectSearch as Object
from Objects.Person         import Person
from Objects.Organization   import Organization

def displayPerson(cur, person: Person, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("FullName", "Location", 
                        "Contact", "Person_Role", "Org_Role")

    print("-" * 30)
    if "FullName" in printOptions: 
        print("Full Name")
        print(f'   {"L->First:":20}{person.getFirstName()}')
        print(f'   {"L->Last:":20}{person.getLastName()}')

    if "Location" in printOptions:
        print("Location")
        print(f'   {"L->Street:":20}{person.getStreet()}')
        print(f'   {"L->City:":20}{person.getCity()}')
        print(f'   {"L->State:":20}{person.getState()}')
        print(f'   {"L->Zip:":20}{person.getZip()}')

    if "Contact" in printOptions:
        contactTypes = Type.getContactType(cur)
        print("Contact")
        for contact, contactTypeID in person.getContact():
            print(f'   {"L->" + contactTypes[contactTypeID] + ":":20}{contact}')

    if "Person_Role" in printOptions:
        personRole = Type.getPersonRole(cur)
        print("Role")
        for roleID in person.getPerRole():
            (role, description) = personRole[roleID]
            print(f'   {"L->":20}{role}')

    if "Org_Role" in printOptions:
        orgRole = Type.get_personOrg_has_Person(cur, person.getPersonID())
        personRole = Type.getPersonRole_in_Org(cur)
        print("Org Role")
        for orgID, roleID in orgRole:
            org = Object.getOrganization_byID(cur, orgID)
            (role, description) = personRole[roleID]
            print(f'   {"L->" + role + ":":20}{org.getOrgName()}')
    print("-" * 30)

def displayOrganization(cur, org: Organization, printOptions: tuple = None) -> None:
    if printOptions is None:
        printOptions = ("OrgName", "Location", "Contact",
                        "OrgType", "Designation", "Supplier",
                        "Contractor", "PersonRole")

    print("-" * 30)
    if "OrgName" in printOptions:
        print("Organization Name")
        print(f'   {"L->Name:":20}{org.getOrgName()}')

    if "Location" in printOptions:
        print("Location")
        print(f'   {"L->Street:":20}{org.getStreet()}')
        print(f'   {"L->City:":20}{org.getCity()}')
        print(f'   {"L->State:":20}{org.getState()}')
        print(f'   {"L->Zip:":20}{org.getZip()}')

    if "Contact" in printOptions:
        contactTypes = Type.getContactType(cur)
        print("Contact")
        for contact, contactTypeID in org.getContact():
            print(f'   {"L->" + contactTypes[contactTypeID] + ":":20}{contact}')

    if "OrgType" in printOptions:
        orgTypes = Type.getOrgType(cur)
        print("Organization Type")
        for orgTypeID in org.getOrgType():
            (orgType, description) = orgTypes[orgTypeID]
            print(f'   {"L->":20}{orgType}')

    if "Designation" in printOptions:
        designations = Type.getDesignation(cur)
        print("Designation")
        for desID in org.getDesignation():
            (desName, description) = designations[desID]
            print(f'   {"L->":20}{desName}')

    if "Supplier" in printOptions:
        supplier = Type.getSupplier(cur)
        print("Supplier")
        for specID in org.getSupplier():
            (specName, description) = supplier[specID]
            print(f'   {"L->":20}{specName}')

    if "Contractor" in printOptions:
        contractor = Type.getContractor(cur)
        print("Contractor")
        for specID in org.getContractor():
            (specName, description) = contractor[specID]
            print(f'   {"L->":20}{specName}')

    if "PersonRole" in printOptions:
        orgRole = Type.get_orgOrg_has_Person(cur, org.getOrgID())
        personRole = Type.getPersonRole_in_Org(cur)
        print("Person Role")
        for personID, roleID in orgRole:
            person = Object.getPerson_byID(cur, personID)
            (role, description) = personRole[roleID]
            print(f'   {"L->" + role + ":":20}{person.getFirstName()} {person.getLastName()}')
    print("-" * 30)
    

