import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay

def searchRecords(cur) -> bool:

    while(True):
        Display.clearDisplay()
        print("Search Records")
        print("-" * 30)
        print("1: People")
        print("2: Organizations")
        print("3: Buildings")
        print("4: Leases")
        print("-" * 30)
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
        print("-" * 30)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("-" * 30)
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
    '3': ObjectSearch.getPerson_byContact
}

def searchOrganization(cur) -> None:
    while(True):
        Display.clearDisplay()
        print("Organization")
        print("-" * 30)
        print("1: ID")
        print("2: Name")
        print("3: Contact")
        print("-" * 30)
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
    '3': ObjectSearch.getOrganization_byContact
}

optionsSearch = {
    '1' : searchPerson,
    '2' : searchOrganization
}