import SearchRecord
import AddRecord
import UpdateRecord
import UpdateRemove

def clearDisplay() -> None:
    print("\033[2J\033[H", end="")
    return

def displayHome(cur) -> bool:
    clearDisplay()
    print("Welcome Home")
    print('-' * 30)
    print(f'{"1:":3}{"Search":20}')
    print(f'{"2:":3}{"Add Record":20}')
    print(f'{"3:":3}{"Update Contact":20}')
    print(f'{"4:":3}{"Remove Contact":20}')
    print(f'{"0:":3}{"Exit":20}')
    print()
    command = input("Enter Command Number => ")
    if(not command.isdigit()): return True
    else: command = int(command)
    if(command not in display): return True
    return display[command](cur)

'''
Search Display Section
'''

def displaySearchRecord(cur) -> bool:
    command = None
    while(command != 0):
        clearDisplay()
        print("Search Record")
        print('-' * 30)
        print(f'{"1:":3}{"Contact":20}')
        print(f'{"2:":3}{"Organization":20}')
        print(f'{"3:":3}{"Building":20}')
        print(f'{"4:":3}{"Lease":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in SearchRecord.searchOptions): continue
        SearchRecord.searchOptions[command](cur)
    return True

'''
Add Record Selection
'''

def displayAddRecord(cur) -> bool:
    command = None
    while(command != 0):
        clearDisplay()
        print("Add Record")
        print('-' * 30)
        print(f'{"1:":3}{"Contact":20}')
        print(f'{"2:":3}{"Organization":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in AddRecord.recordOptions): continue
        AddRecord.recordOptions[command](cur)
    return True

'''
Update Contact Selection
'''

def displayUpdateRecord(cur) -> bool:
    command = None
    while(command != 0):
        clearDisplay()
        print("Update Contact")
        print('-' * 30)
        print(f'{"1:":3}{"Name":20}')
        print(f'{"2:":3}{"Organization":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in UpdateRecord.recordOptions): continue
        UpdateRecord.recordOptions[command](cur)
    return True

'''
Remove Contact Selection
'''

def displayRemoveContact(cur) -> bool:
    contactID = UpdateRecord.pickContact(cur)
    if(contactID is None): return True

    leases  = UpdateRemove.getContactLeases(cur, contactID)
    contact = UpdateRemove.getContact(cur, contactID)
    clearDisplay()
    if(leases):
        print(f'{contact.getFirstName()} {contact.getLastName()} has signed the following leases and may not be removed:')
        for leaseID, lessee, start, end in leases:
            print(f'  Lease {leaseID}: {lessee} ({start} to {end})')
    else:
        contact.print(("contact", "phone", "organization"))
        if(input("\nRemove this contact permanently? (y/n): ") == "y"):
            UpdateRemove.removeContact(cur, contactID)
            print("Contact Removed")
    input("press ENTER to continue...")
    return True


def exitApplication(cur) -> bool:
    return False

display = {
    1 : displaySearchRecord,
    2 : displayAddRecord,
    3 : displayUpdateRecord,
    4 : displayRemoveContact,
    0 : exitApplication
}
