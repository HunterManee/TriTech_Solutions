import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay

def searchRecords(cur) -> bool:

    while(True):
        Display.clearDisplay()
        print("Search Records")
        print("-" * 40)
        print("1: People")
        print("2: Organizations")
        print("3: Buildings")
        print("4: Leases")
        print("-" * 40)
        print("c: Cancel")
        print()
        command = input("Enter Command => ")
        if command == 'c': return True
        if command not in optionsSearch: continue
        optionsSearch[command](cur)

def searchPerson(cur) -> None:
    while(True):
        Display.clearDisplay()
        print("People")
        print("-" * 40)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("4: Organization")    
        print("5: Role")       
        print("-" * 40)
        print("c: Cancel")
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if command not in queriesPerson: continue
        person = queriesPerson[command](cur)
        if person is None: continue
        
        while(True):
            Display.clearDisplay()
            ObjectDisplay.displayPerson(cur, person)
            print("e: Edit")
            print("r: Remove")
            print("c: Cancel")
            print()
            command = input("Enter Commmand => ")
            if command == 'c': break

queriesPerson = {
    '1': ObjectSearch.getPerson_byID,
    '2': ObjectSearch.getPerson_byName,
    '3': ObjectSearch.getPerson_byContact,
    '4': ObjectSearch.getPerson_byOrganization,
    '5': ObjectSearch.getPerson_byRole
}

def searchOrganization(cur) -> None:
    while(True):
        Display.clearDisplay()
        print("Organization")
        print("-" * 40)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("4: Location")        
        print("5: Specialty")       
        print("6: Designation")     #NEW
        print("-" * 40)
        print("c: Cancel")
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if command not in queriesOrg: continue
        org = queriesOrg[command](cur)
        if org is None: continue

        while(True):
            Display.clearDisplay()
            ObjectDisplay.displayOrganization(cur, org)
            print("e: Edit")
            print("r: Remove")
            print("c: Cancel")
            print()
            command = input("Enter Command => ")
            if command == 'c': break



queriesOrg = {
    '1': ObjectSearch.getOrganization_byID,
    '2': ObjectSearch.getOrganization_byName,
    '3': ObjectSearch.getOrganization_byContact,
    '4': ObjectSearch.getOrganization_byLocation,
    '5': ObjectSearch.getOrganization_bySpecialty,
    '6': ObjectSearch.getOrgnaization_byDesignation
}

def searchBuilding(cur) -> None:
    while(True):
        Display.clearDisplay()
        print("Building")
        print("-" * 40)
        print("1: ID")
        print("2: Name")
        print("3: Size")
        print("4: Vacancies")
        print("-" * 40)
        print("c: Cancel")
        print()
        command  = input("Enter Command => ")
        if command == 'c': return None
        if command not in queriesBuilding[command]: continue
        building = queriesBuilding[command](cur)
        if building is None: continue


queriesBuilding = {
    '1': ObjectSearch.getBuilding_byID,
    '2': ObjectSearch.getBuilding_byName
}

optionsSearch = {
    '1' : searchPerson,
    '2' : searchOrganization
}