import Display
from Contact import Contact
from Organization import Organization
from Building import Building
from Lease import Lease

def selectContact(listContacts: list) -> Contact:
    while(True):
        Display.clearDisplay()
        print("Contact Selection")
        print("-" * 80)
        for i in range(0, len(listContacts)):
            current = listContacts[i]
            fullName = current.getFirstName() + " " + current.getLastName()
            print(f'{str(i + 1) + ": ":>4}{fullName:26}')
        print()
        print(f'{str(0) + ": ":>4}{" Back"}')
        print()
        command = input("Enter Command: ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 0): return None
        if(command < 1 or command > len(listContacts)): continue
        contact = listContacts[command - 1]
        return Contact(contact)

def selectOrganization(listOrganization: list) -> Organization:
    while(True):
        Display.clearDisplay()
        print("Organization Selection")
        print("-" * 80)
        for i in range(0, len(listOrganization)):
            current = listOrganization[i]
            name = current.getName()
            print(f'{str(i + 1) + ": ":>4}{name:26}')
        print()
        print(f'{str(0) + ": ":>4}{" Back"}')
        print()
        command = input("Enter Command: ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 0): return None
        if(command < 1 or command > len(listOrganization)): continue
        organization = listOrganization[command - 1]
        return Organization(organization)

def selectBuilding(listBuilding: list) -> Building:
    while(True):
        Display.clearDisplay()
        print("Building Selection")
        print("-" * 80)
        for i in range(0, len(listBuilding)):
            current = listBuilding[i]
            name = current.getBuildingName()
            print(f'{str(i + 1) + ": ":>4}{name:26}')
        print()
        print(f'{str(0) + ": ":>4}{" Back"}')
        print()
        command = input("Enter Command: ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 0): return None
        if(command < 1 or command > len(listBuilding)): continue
        building = listBuilding[command - 1]
        return Building(building)

def selectLease(listLease: list) -> Lease:
    while(True):
        Display.clearDisplay()
        print("Lease Selection")
        print("-" * 80)
        for i in range(0, len(listLease)):
            current = listLease[i]
            name = current.getLessee()
            start = current.getLeaseStart()
            print(f'{str(i + 1) + ": ":>4}{name:36}{start}')
        print()
        print(f'{str(0) + ": ":>4}{" Back"}')
        print()
        command = input("Enter Command: ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 0): return None
        if(command < 1 or command > len(listLease)): continue
        lease = listLease[command - 1]
        return Lease(lease)