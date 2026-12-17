import Display
import UpdateRemove
import AddRecord
import AddQueries
from Contact import Contact
from mysql.connector import Error


'''
Find and pick a contact for update or removal
'''

def pickContact(cur, searchBy : str = None):
    '''
    Search by name or organization, then choose contact from a numbered list.
    Returns chosen contactID, or None if the user backs out
    '''

    if(searchBy is None):
        Display.clearDisplay()
        print("Find Contact")
        print('-' * 30)
        print(f'{"1:":3}{"By Name":20}')
        print(f'{"2:":3}{"By Organization":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(command == "1"): searchBy = "name"
        elif(command == "2"): searchBy = "organization"
        else: return None

    Display.clearDisplay()
    if(searchBy == "name"):
        matches = UpdateRemove.findContactsByName(cur, input("Enter contact name => "))
    else:
        matches = UpdateRemove.findContactsByOrganization(cur, input("Enter organization name => "))

    while(True):
        Display.clearDisplay()
        if(not matches):
            input("No contacts found, press ENTER to continue...")
            return None
        print("Select Contact")
        print("-" *80)
        for number, (contactID, label) in matches.items():
            print(f'{str(number) + ":":5}{label}')
        print(f'{"0:":5}{"Back"}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        command = int(command)
        if(command == 0): return None
        if(command in matches): return matches[command][0]

'''
Update Contact
'''

def updateByName(cur) -> None:
    updateContact(cur, pickContact(cur, "name"))

def updateByOrganization(cur) -> None:
    updateContact(cur, pickContact(cur, "organization"))

def updateContact(cur, contactID) -> None:
    if(contactID is None): return
    contact = UpdateRemove.getContact(cur, contactID)
    if(contact is None): return

    UpdateRemove.beginChanges(cur)
    message = ""
    try:
        while(True):
            Display.clearDisplay()
            print(f'Update Contact: {contact.getFirstName()} {contact.getLastName()}')
            print('-' * 80)
            contact.print(("contact", "contactType", "phone", "email", "location", "organization"))
            print('-' * 80)
            print(f'{"1:":3}{"Name":20}')
            print(f'{"2:":3}{"Email":20}')
            print(f'{"3:":3}{"Location":20}')
            print(f'{"4:":3}{"Phone Numbers":20}')
            print(f'{"5:":3}{"Contact Types":20}')
            print(f'{"6:":3}{"Organizations":20}')
            print()
            print(f'{"s:":3}{"Save Changes":20}')
            print(f'{"c:":3}{"Cancel (discard changes)":20}')
            print()
            if(message != ""): print(message)
            message = ""
            command = input("Enter Command => ")

            if(command == "s"):
                UpdateRemove.updateContactDetails(cur,contact)
                UpdateRemove.commitChanges(cur)
                input("Changes saved. \nPress ENTER to continue...")
                return
            if(command == "c"):
                UpdateRemove.rollbackChanges(cur)
                input("Changes discarded. \nPress ENTER to continue...")
                return

            if(command == "1"): contact = Contact(AddRecord.contactName(contact, cur))
            elif(command == "2"): contact = Contact(AddRecord.contactEmail(contact, cur))
            elif(command == "3"): contact = Contact(AddRecord.contactLocation(contact, cur))
            elif(command == "4"): message = updatePhones(cur, contact)
            elif(command == "5"): message = updateContactTypes(cur,contact)
            elif(command == "6"): message = updateOrganizations(cur,contact)

    except Error as e:
        UpdateRemove.rollbackChanges(cur)
        input(f"Nothing was saved: {e}\nPress ENTER to continue...")

def pickFromDict(options : dict, title : str):
    '''
    Shows a numbered dictionary and returns chosen value or None
    '''

    while(True):
        Display.clearDisplay()
        print(title)
        print('-' * 80)
        for key, value in options.items():
            print(f'{str(key) + ":":5}{value}')
        print(f'{"0:":5}{"Back"}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        command = int(command)
        if(command == 0): return None
        if(command in options): return options[command]

def updatePhones(cur, contact: Contact) -> str:
    Display.clearDisplay()
    print("Phone Numbers")
    print('-' *80)
    for phone, phoneType in contact.getPhoneNumbers().items():
        print(f'{"L->":>5}{phoneType:25}{phone}')
    print()
    print(f'{"1:":3}{"Add Number":20}')
    print(f'{"2:":3}{"Remove Number":20}')
    print(f'{"3:":3}{"Change Number Type":20}')
    print(f'{"0:":3}{"Back":20}')
    print()

    command = input("Enter Command Number => ")
    contactID = contact.getContactID()
    phones = {i + 1: phone for i, phone in enumerate(contact.getPhoneNumbers())}

    if(command == "1"):
        phone = input("Enter Phone Number => ").strip()
        if(phone == ""): return ""
        phoneType = pickFromDict(AddQueries.getContactPhoneTypes(cur), "Phone Type")
        if(phoneType is None): return ""
        if(UpdateRemove.addContactPhone(cur, contactID, phone, phoneType)):
            contact.addPhoneNumber(phone, phoneType)
            return f"{phone} added."
        return f"{phone} is already on record for this contact."

    if(command == "2"):
        phone = pickFromDict(phones, "Select Number For Removal:")
        if(phone is None): return ""
        if(UpdateRemove.removeContactPhone(cur, contactID, phone)):
            contact.removePhoneNumber(phone)
            return f"{phone} has been removed."
        return "A contact must have at least one phone number."

    if(command == "3"):
        phone = pickFromDict(phones, "Select Number to Change:")
        if(phone is None): return ""
        phoneType = pickFromDict(AddQueries.getContactPhoneTypes(cur), "New Phone Type")
        if(phoneType is None): return ""
        UpdateRemove.changeContactPhoneType(cur, contactID, phone, phoneType)
        contact.addPhoneNumber(phone, phoneType)
        return f"{phone} is now {phoneType}."
    return ""

def updateContactTypes(cur, contact : Contact) -> str:
    Display.clearDisplay()
    print("Contact Types")
    print("-"*80)
    for contactType in contact.getContactTypes():
        print(f'{"L->":>5}{contactType}')
    print()
    print(f'{"1:":3}{"Add Type":20}')
    print(f'{"2:":3}{"Remove Type":20}')
    print(f'{"0:":3}{"Back":20}')
    print()
    command = input("Enter Command Number =>")
    contactID = contact.getContactID()

    if(command == "1"):
        contactTypes = AddQueries.getContactTypes(cur)
        contactType  = pickFromDict(contactTypes, "Select Contact Type to Add: ")
        if(contactType is None): return ""
        contactTypeID = next(typeID for typeID, name in contactTypes.items() if name == contactType)
        if(UpdateRemove.addContactType(cur, contactID, contactType)):
            contact.addContactType(contactType, contactTypeID)    
            return f"{contactType} has been added."
        return f"Contact is already listed as {contactType}."

    if(command == "2"):
        current = {i + 1: t for i, t in enumerate(contact.getContactTypes())}
        contactType = pickFromDict(current, "Select Contact Type to Remove:")
        if(contactType is None): return ""
        if(UpdateRemove.removeContactType(cur, contactID, contactType)):
            contact.removeContactType(contactType)
            return f"{contactType} has been removed."
        return "A contact must have at least one contact type."
    return ""

def updateOrganizations(cur, contact : Contact) -> str:
    Display.clearDisplay()
    print("Organizations")
    print("-"*80)
    for orgName in contact.getOrganizations():
        print(f'{"L->":>5}{orgName}')
    print()
    print(f'{"1:":3}{"Link Organization":20}')
    print(f'{"2:":3}{"Unlink Organization":20}')
    print(f'{"0:":3}{"Back":20}')
    print()
    command = input("Enter Command Number => ")
    contactID = contact.getContactID()

    if(command == "1"):
        orgName = AddRecord.pickOrganization(cur)
        if(orgName is None): return ""
        if(UpdateRemove.linkOrganization(cur, contactID, orgName)):
            contact.addOrganization(orgName, UpdateRemove.getOrganizationID(cur, orgName))
            return f"Linked to {orgName}."
        return f"Already linked to {orgName}."

    if(command == "2"):
        current = {i + 1: o for i, o in enumerate(contact.getOrganizations())}
        orgName = pickFromDict(current, "Select Organization to Unlink:")
        if(orgName is None): return ""
        UpdateRemove.unlinkOrganization(cur, contactID, orgName)
        contact.removeOrganization(orgName)
        return f"Unlinked from {orgName}."
    return ""

'''
Remove Contact- handled in Display.py now (stephen- 12/4)
'''

'''def removeContact(cur) -> None:
    contactID = pickContact(cur)
    if(contactID is None): return
    contact = UpdateRemove.getContact(cur, contactID)
    if(contact is None): return

    Display.clearDisplay()
    leases = UpdateRemove.getContactLeases(cur, contactID)
    if(leases):
        print(f'{contact.getFirstName()} {contact.getLastName()} signed these leases and cannot be removed:')
        print('-' * 80)
        for leaseID, lessee, start, end in leases:
            print(f'  Lease {leaseID}: {lessee} ({start} to {end})')
        print()
        input("press ENTER to continue...")
        return

    print("Remove Contact")    
    print('-' * 80)
    contact.print(("contact", "contactType", "phone", "email", "organization"))
    print('-' * 80)
    if(input("Remove this contact permanently? (y/n): ") != "y"): return
    if(UpdateRemove.removeContact(cur, contactID)):     # commits inside
        input("Contact removed. press ENTER to continue...")
 '''
 
recordOptions = {
    1 : updateByName,
    2 : updateByOrganization
}