import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay
import Objects.Person           as Person
import Objects.Organization     as Organization

def selectPerson(cur, people: list[tuple]) -> Person:
    while(True):
        #Select Person
        Display.clearDisplay()
        print("Select Person")
        print("-" * 30)
        for index, data in enumerate(people, start=1):
            print(f'{str(index) + ": ":3}{data[1]}')
        print("-" * 30)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(people): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            personID = people[index][0]
            person = ObjectSearch.getPerson_byID(cur, personID)
            ObjectDisplay.displayPerson(cur, person)
            print("s: Select")
            print("c: Close")
            print()
            command = input("Enter command => ")
            if command == 's': return person
            if command == 'c': break

def selectOrganization(cur, organizations: list[tuple]) -> Organization:
    while(True):
        #Select Organization
        Display.clearDisplay()
        print("Select Organization")
        print("-" * 30)
        for index, data in enumerate(organizations, start=1):
            print(f'{str(index) + ": ":3}{data[1]}')
        print("-" * 30)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(organizations): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            orgID = organizations[index][0]
            org = ObjectSearch.getOrganization_byID(cur, orgID)
            ObjectDisplay.displayOrganization(cur, org)
            print("s: Select")
            print("c: Close")
            print()
            command = input("Enter command => ")
            if command == 's': return org
            if command == 'c': break