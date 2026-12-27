import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay

def searchRecords(cur) -> bool:

    while(True):
        Display.clearDisplay()
        print("Search Records")
        print("=" * 60)
        print("1: People")
        print("2: Organizations")
        print("3: Buildings")
        print("4: Leases")
        print("=" * 60)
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
        print("=" * 60)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("4: Organization")    
        print("5: Role")       
        print("=" * 60)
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
        print("=" * 60)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("4: Location")        
        print("5: Specialty")       
        print("6: Designation")
        print("=" * 60)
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
        print("=" * 60)
        print("1: ID")
        print("2: Name")
        print("3: Size")
        print("4: Type")
        print("5: Status")
        print("=" * 60)
        print("c: Cancel")
        print()
        command  = input("Enter Command => ")
        if command == 'c': return None
        if command not in queriesBuilding: continue
        building = queriesBuilding[command](cur)
        if building is None: continue

        while(True):
            Display.clearDisplay()
            ObjectDisplay.displayBuilding(cur, building)
            print("e: Edit")
            print("r: Remove")
            print("c: Cancel")
            print()
            command = input("Enter Command => ")
            if command == 'c': break


queriesBuilding = {
    '1': ObjectSearch.getBuilding_byID,
    '2': ObjectSearch.getBuilding_byName,
    '3': ObjectSearch.getUnit_bySize,
    '4': ObjectSearch.getUnit_byType,
    '5': ObjectSearch.getUnit_byStatus
}

def searchLease(cur) -> None:
    while(True):
            Display.clearDisplay()
            print("Building")
            print("=" * 60)
            print("1: ID")
            print("2: Person")
            print("3: Organization")
            print("4: Building")
            print("=" * 60)
            print("c: Cancel")
            print()
            command  = input("Enter Command => ")
            if command == 'c': return None
            if command not in queriesLease: continue
            lease = queriesLease[command](cur)
            if lease is None: continue
    
            while(True):
                Display.clearDisplay()
                ObjectDisplay.displayLease(cur, lease)
                print("c: Cancel")
                print()
                command = input("Enter Command => ")
                if command == 'c': break

queriesLease = {
    '1': ObjectSearch.getLease_byID,
    '2': ObjectSearch.getLease_byPerson,
    '3': ObjectSearch.getLease_byOrganization,
    '4': ObjectSearch.getLease_byBuilding
}

optionsSearch = {
    '1' : searchPerson,
    '2' : searchOrganization,
    '3' : searchBuilding,
    '4' : searchLease
}