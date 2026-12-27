import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay

import Objects.Person           as Person
import Objects.Organization     as Organization
import Objects.Building         as Building
import Objects.Lease            as Lease

import Queries.SecondarySearch  as Secondary

# PERSON
def Person_byName(cur, people: list[tuple]) -> Person:
    while(True):
        #Select Person
        Display.clearDisplay()
        print("Select Person")
        print("=" * 60)
        for index, data in enumerate(people, start=1):
            print(f'{str(index) + ": ":4}{data[1]}')
        print("=" * 60)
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
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return person
            if command == 'c': break

def Person_byOrg(cur, output: list[tuple]) -> Person:
    while(True):
        current = None
        #Select Person
        Display.clearDisplay()
        print("Select Person")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            if current != data[1]:
                current = data[1]
                print(current)
            person = ObjectSearch.getPerson_byID(cur, data[0])
            print(f'{"L->":>5} {str(index) + ": ":4}{person.getFirstName() + " " + person.getLastName():16}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            personID = output[index][0]
            person = ObjectSearch.getPerson_byID(cur, personID)
            ObjectDisplay.displayPerson(cur, person)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return person
            if command == 'c': break

def Person_byRole(cur, output: list[tuple]) -> Person:
    while(True):
        current = None
        #Select Person
        Display.clearDisplay()
        print("Select Person")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            if current != data[1]:
                current = data[1]
                print(current)
            person = ObjectSearch.getPerson_byID(cur, data[0])
            print(f'{"L->":>5} {str(index) + ": ":4}{person.getFirstName() + " " + person.getLastName():16}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            personID = output[index][0]
            person = ObjectSearch.getPerson_byID(cur, personID)
            ObjectDisplay.displayPerson(cur, person)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return person
            if command == 'c': break

# ORGANIZATION
def Organization_byName(cur, organizations: list[tuple]) -> Organization:
    while(True):
        #Select Organization
        Display.clearDisplay()
        print("Select Organization")
        print("=" * 60)
        for index, data in enumerate(organizations, start=1):
            print(f'{str(index) + ": ":4}{data[1]}')
        print("=" * 60)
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
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return org
            if command == 'c': break

def Organization_byLocation(cur, output: list[tuple]) -> Organization:
    while(True):
        #Select Person
        Display.clearDisplay()
        print("Select Organization")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            org = ObjectSearch.getOrganization_byID(cur, data[0])
            print(f'{str(index) + ": ":4}{org.getOrgName():20}')
            print(f'{"L->":>10} {data[1]}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            orgID = output[index][0]
            org = ObjectSearch.getOrganization_byID(cur, orgID)
            ObjectDisplay.displayOrganization(cur, org)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return org
            if command == 'c': break

def Organization_bySpecName(cur, output: list[tuple]) -> Organization:
    while(True):
        current = None
        #Select Person
        Display.clearDisplay()
        print("Select Organization")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            if current != data[1]:
                current = data[1]
                print(current)
            org = ObjectSearch.getOrganization_byID(cur, data[0])
            print(f'{"L->":>5} {str(index) + ": ":4}{org.getOrgName():20}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            orgID = output[index][0]
            org = ObjectSearch.getOrganization_byID(cur, orgID)
            ObjectDisplay.displayOrganization(cur, org)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return org
            if command == 'c': break

def Organization_byDesingation(cur, output: list[tuple]) -> Organization:
    while(True):
        current = None
        #Select Person
        Display.clearDisplay()
        print("Select Organization")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            if current != data[1]:
                current = data[1]
                print(current)
            org = ObjectSearch.getOrganization_byID(cur, data[0])
            print(f'{"L->":>5} {str(index) + ": ":4}{org.getOrgName():20}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            orgID = output[index][0]
            org = ObjectSearch.getOrganization_byID(cur, orgID)
            ObjectDisplay.displayOrganization(cur, org)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return org
            if command == 'c': break

# BUILDING
def Building_byName(cur, output: list[tuple]) -> Building:
    while(True):
        #Select Organization
        Display.clearDisplay()
        print("Select Building")
        print("=" * 60)
        for index, data in enumerate(output, start=1):
            print(f'{str(index) + ": ":4}{data[1]}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            buildingID = output[index][0]
            building = ObjectSearch.getBuilding_byID(cur, buildingID)
            ObjectDisplay.displayBuilding(cur, building)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return building
            if command == 'c': break 

def Unit_bySize(cur, output:list[tuple]) -> Building:
    while(True):
        buildings = []
        #Select Person
        Display.clearDisplay()
        print("Select Building")
        print("=" * 60)
        spaceType = Secondary.SpaceType(cur)
        spaceStatus = Secondary.SpaceStatus(cur)
        for data in output:
            if data[0] not in buildings: #if buildingID not in current list
                if len(buildings) > 0:
                    print("-" * 60)
                buildings.append(data[0])
                print(f'{str(len(buildings)) + ":":4} {data[1]}')
                print("-" * 60)
                print(f' {"Unit":^5} | {"Size (sqft)"} | {"Type":^16} | {"Status":^17}')
                print('-' * 60)
            if data[3] is None:
                print(f' {data[2]:^5} | {"N/A":>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
            else:
                print(f' {data[2]:^5} | {data[3]:>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(buildings): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            buildingID = output[index][0]
            building = ObjectSearch.getBuilding_byID(cur, buildingID)
            ObjectDisplay.displayBuilding(cur, building)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return building
            if command == 'c': break

def Unit__byType(cur, output: list[tuple]) -> Building:
    while(True):
        buildings = []
        #Select Person
        Display.clearDisplay()
        print("Select Building")
        print("=" * 60)
        spaceType = Secondary.SpaceType(cur)
        spaceStatus = Secondary.SpaceStatus(cur)
        for data in output:
            if data[0] not in buildings: #if buildingID not in current list
                if len(buildings) > 0:
                    print("-" * 60)
                buildings.append(data[0])
                print(f'{str(len(buildings)) + ":":4} {data[1]}')
                print("-" * 60)
                print(f' {"Unit":^5} | {"Size (sqft)"} | {"Type":^16} | {"Status":^17}')
                print('-' * 60)
            if data[3] is None:
                print(f' {data[2]:^5} | {"N/A":>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
            else:
                print(f' {data[2]:^5} | {data[3]:>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(buildings): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            buildingID = output[index][0]
            building = ObjectSearch.getBuilding_byID(cur, buildingID)
            ObjectDisplay.displayBuilding(cur, building)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return building
            if command == 'c': break

def Unit__byStatus(cur, output: list[tuple]) -> Building:
    while(True):
        buildings = []
        #Select Person
        Display.clearDisplay()
        print("Select Building")
        print("=" * 60)
        spaceType = Secondary.SpaceType(cur)
        spaceStatus = Secondary.SpaceStatus(cur)
        for data in output:
            if data[0] not in buildings: #if buildingID not in current list
                if len(buildings) > 0:
                    print("-" * 60)
                buildings.append(data[0])
                print(f'{str(len(buildings)) + ":":4} {data[1]}')
                print("-" * 60)
                print(f' {"Unit":^5} | {"Size (sqft)"} | {"Type":^16} | {"Status":^17}')
                print('-' * 60)
            if data[3] is None:
                print(f' {data[2]:^5} | {"N/A":>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
            else:
                print(f' {data[2]:^5} | {data[3]:>11} | {spaceType[data[4]]:^16} | {spaceStatus[data[5]]:^17}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(buildings): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            buildingID = output[index][0]
            building = ObjectSearch.getBuilding_byID(cur, buildingID)
            ObjectDisplay.displayBuilding(cur, building)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return building
            if command == 'c': break

# LEASE
def Lease_byPerson(cur, output: list[tuple]) -> Lease:
    while(True):
        #Select Lease
        Display.clearDisplay()
        print("Select Lease")
        print("=" * 60)
        print(f'{"Com":4}|{"Person Name":28}|{"start date":^12}|{"end date":^12}')
        print("-" * 60)
        for index, data in enumerate(output, start=1):
            print(f'{str(index) + ": ":4}|{data[1]:28}|{str(data[2]):^12}|{str(data[3]):^12}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            leaseID = output[index][0]
            lease = ObjectSearch.getLease_byID(cur, leaseID)
            ObjectDisplay.displayLease(cur, lease)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return lease
            if command == 'c': break 

def Lease_byOrg(cur, output: list[tuple]) -> Lease:
    while(True):
        #Select Lease
        Display.clearDisplay()
        print("Select Lease")
        print("=" * 60)
        print(f'{"Com":4}|{"Organization Name":28}|{"start date":^12}|{"end date":^12}')
        print("-" * 60)
        for index, data in enumerate(output, start=1):
            print(f'{str(index) + ": ":4}|{data[1]:28}|{str(data[2]):^12}|{str(data[3]):^12}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            leaseID = output[index][0]
            lease = ObjectSearch.getLease_byID(cur, leaseID)
            ObjectDisplay.displayLease(cur, lease)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return lease
            if command == 'c': break 

def Lease_byBuilding(cur, output: list[tuple]) -> Lease:
    while(True):
        commands = []
        #Select Lease
        Display.clearDisplay()
        print("Select Lease")
        print("=" * 60)
        spaceType = Secondary.SpaceType(cur)
        spaceStatus = Secondary.SpaceStatus(cur)
        for data in output:
            (leaseID, buildinID, unit, buildingName, leaseStart, leaseEnd) = data
            if leaseID not in commands:
                if len(commands) > 0: 
                    print("-" * 60)
                commands.append(leaseID)
                print(f'{"Com":4}|{"Organization Name":28}|{"start date":^12}|{"end date":^12}')
                print("-" * 60)
                print(f'{str(len(commands)) + ":":4}|{buildingName:28}|{str(leaseStart):^12}|{str(leaseEnd):^12}')
                print("-" * 60)
                print(f' {"Unit":^5} | {"Size (sqft)"} | {"Type":^16} | {"Status":^17}')
                print('-' * 60)
            unitDetails = Secondary.BuildingSpace(cur, data[1], data[2])
            if unitDetails[0] is None:
                print(f' {data[2]:^5} | {"N/A":>11} | {spaceType[unitDetails[1]]:^16} | {spaceStatus[unitDetails[2]]:^17}')
            else:
                print(f' {data[2]:^5} | {unitDetails[0]:>11} | {spaceType[unitDetails[1]]:^16} | {spaceStatus[unitDetails[2]]:^17}')
        print("=" * 60)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(output): continue
        index = command - 1 

        while(True):
            #Confirm Selection
            Display.clearDisplay()
            leaseID = commands[index]
            lease = ObjectSearch.getLease_byID(cur, leaseID)
            ObjectDisplay.displayLease(cur, lease)
            print("s: Select")
            print("c: Cancel")
            print()
            command = input("Enter command => ")
            if command == 's': return lease
            if command == 'c': break 