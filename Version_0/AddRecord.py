import Display
import AddQueries
import UpdateRemove
from Contact import Contact
from Organization import Organization

#V2
def pickOrganization(cur):
    '''
    Searches Organization names and returns a list of matches to pick from.
    Returns chosen Organization name.
    '''

    message = ""
    while(True):
        Display.clearDisplay()
        print("Find Organization")
        print("-"*80)
        if(message != ""): print(message + "\n")
        name = input("Enter part of the organization's name, or leave blank to go back => ").strip()
        if(name== ""): return None

        matches = AddQueries.searchOrganizations(cur, name)
        more = matches.pop("more")
        if(not matches):
            message = f'No organizations match "{name}". Please try again.'
            continue

        while(True):
            Display.clearDisplay()
            print(f'Organizations matching "{name}": ')
            print("-" *80)
            for key, value in matches.items():
                print(f'{str(key) + ":":5}{value}')
            if(more): print("\nShowing first 25 matches, type more to narrow down:")
            print()
            print(f'{"s:":5}{"Search again"}')
            print(f'{"0:":5}{"Back"}')
            print()
            command = input("Enter Command => ")
            if(command == "s"): message = ""; break
            if(not command.isdigit()): continue
            command = int(command)
            if(command == 0): return None
            if(command in matches): return matches [command]
            


#V0
def addContact(cur) -> None:
    NewContact = Contact()
    
    valid = False
    while(not valid):
        Display.clearDisplay()
        print("New Contact")
        print("-" * 80)
        print(f'{"1:":3}{"Contact":27}')
        print(f'{"L->":>8}{"First Name: ":22}{NewContact.getFirstName()}')
        print(f'{"L->":>8}{"Last Name: ":22}{NewContact.getLastName()}')
        print(f'{"2:":3}{"Contact Type":27}')
        for contactType in NewContact.getContactTypes():
            print(f'{"     L->":30}{contactType}')
        print(f'{"3:":3}{"Phone"}')
        for key, value in NewContact.getPhoneNumbers().items():
            print(f'{"L->":>8}{value:22}{key}')
        print(f'{"4:":3}{"Email: ":27}{NewContact.getEmail()}')
        print(f'{"5:":3}{"Location":27}')
        print(f'{"L->":>8}{"Street:":22}{NewContact.getStreet()}')
        print(f'{"L->":>8}{"City:":22}{NewContact.getCity()}')
        print(f'{"L->":>8}{"State:":22}{NewContact.getState()}')
        print(f'{"L->":>8}{"Zip Code:":22}{NewContact.getZipCode()}')
        print(f'{"6:":3}{"Organization":27}')
        for organization in NewContact.getOrganizations():
            print(f'{"     L->":30}{organization}')
        print()
        print(f'{"c:":3}{"Cancel":27}')
        print(f'{"s:":3}{"Submit":27}')
        print()
        command = input("Enter Command => ")
        if(command == 'c'): return None
        elif(command == 's'): valid = contactValidation(NewContact)
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionsNewContact): continue
        NewContact = Contact(optionsNewContact[command](NewContact, cur))
    AddQueries.insertNewContact(NewContact, cur)

#V0
def contactName(NewContact : Contact, cur = None) -> Contact:
    newContact = Contact(NewContact)

    valid = False
    messageL1 = ""
    messageL2 = ""
    while(not valid): #command not next or back and isComplete
        Display.clearDisplay()
        print("Contact")
        print('-' * 80)
        print(f'{"1:":3}{"First Name":20}{newContact.getFirstName():20}')
        print(f'{"2:":3}{"Last Name":20}{newContact.getLastName():20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(messageL1 != ""): print(messageL1)
        if(messageL2 != ""): print(messageL2)
        command = input("Enter Command => ")
        if(command == 'c'): return NewContact
        if(command == 's'): 
            messageL1 = ""
            messageL2 = ""
            valid = newContact.getFirstName() != "" and newContact.getLastName() != ""
            if(newContact.getFirstName() == ""): messageL1 = "new contact must have first name"
            if(newContact.getLastName() == ""): messageL2 = "new contact must have last name"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 1): newContact.setFirstName(input("Enter First Name => "))
        elif(command == 2): newContact.setLastName(input("Enter Last Name => "))
    return newContact

#V0
def contactType(NewContact : Contact, cur = None) -> Contact:
    newContact = Contact(NewContact)
    optionsContactTypes = AddQueries.getContactTypes(cur)

    newContactType = ("", 0)
    if(len(newContact.getContactTypes()) > 0): 
        (cType, ctID) = list(newContact.getContactTypes().items())[0]
        newContactType = (cType, ctID)

    valid = False
    message = ""
    while(not valid):
        Display.clearDisplay()
        print(f'Contact Type: {newContactType[0]}') 
        print('-' * 80)
        for key, value in optionsContactTypes.items():
            print(f'{str(key) + ": ":>4}{value}')
        print()
        print(f'{"c:":>3}{" Cancel"}')
        print(f'{"s:":>3}{" Submit"}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command => ")
        if(command == 'c'): return NewContact
        if(command == 's'): 
            valid = newContactType != ("", 0)
            message = "new contact entry must have a contact type"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionsContactTypes): continue
        newContactType = (optionsContactTypes[command], command)

    if(len(newContact.getContactTypes()) > 0):
        oldContactType = list(newContact.getContactTypes().keys())[0]
        newContact.removeContactType(oldContactType)

    newContact.addContactType(newContactType[0], newContactType[1])


    return newContact

#V0
def contactPhone(NewContact : Contact, cur = None) -> Contact:
    newContact = Contact(NewContact)

    newPhone = ("", "")
    if(len(newContact.getPhoneNumbers()) > 0):
        (phoneNumber, phoneType) = list(newContact.getPhoneNumbers().items())[0]
        newPhone = (phoneNumber, phoneType)

    valid = False
    message = "" 
    while(not valid):
        Display.clearDisplay()
        if(newPhone[0] == ""): print(f'Phone:')
        else: print(f'Phone: {newPhone[0]} ({newPhone[1]})')
        print('-' * 80)
        print()
        if(newPhone[0] == ""): print(f'{"a:":3}{"Add:":20}')
        else: print(f'{"o:":3}{"Overwrite:":20}')
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command => ")
        if(command == 'a' or command == 'o'): 
            newPhone = newContactPhone(newPhone, cur)
        if(command == 'c'): return NewContact
        if(command == 's'): 
            valid = newPhone[0] != ""
            message = "a new contact must have a phone number on record"

    if(len(newContact.getPhoneNumbers()) > 0):
        phoneNumber = list(newContact.getPhoneNumbers().keys())[0]
        newContact.removePhoneNumber(phoneNumber)

    newContact.addPhoneNumber(newPhone[0], newPhone[1])
    
    return newContact

#V0
def contactPhoneType(newPhone: tuple, cur = None) -> tuple:
    phoneTypes = AddQueries.getContactPhoneTypes(cur)

    valid = False
    while(not valid):
        Display.clearDisplay()
        print(f'Phone Type: {newPhone[0]}')
        print('-' * 80)
        for key, value in phoneTypes.items():
            print(f'{str(key) + ":":3}{value:20}')
        print()
        command = input("Enter Command => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in phoneTypes): continue
        newPhone = (newPhone[0], phoneTypes[command])
        valid = True
    return newPhone

#V0
def newContactPhone(NewPhone:tuple ,cur = None) -> tuple:
    Display.clearDisplay()
    print("New Phone")
    print('-' * 80)
    newPhone = (input("Enter Phone Number => "), "")
    newPhone = contactPhoneType(newPhone, cur)
    Display.clearDisplay()
    if(input(f'would you like to add {newPhone[0]} (y/n): ') == 'y'): return newPhone
    else: return NewPhone

#V0
def contactEmail(NewContact : Contact, cur = None) -> Contact:
    newContact = Contact(NewContact)
    command = None
    while(True):
        Display.clearDisplay()
        print("Email")
        print('-' * 80)
        print(f'{"1:":3}{"Email:":20}{newContact.getEmail():20}')
        print()
        print(f'{"c:":3}{"Cancel:":20}')
        print(f'{"s:":3}{"Submit:":20}')
        print()
        command = input("Enter Command Number => ")
        if(command == "c"): return NewContact
        if(command == "s"): return newContact
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 1): newContact.setEmail(input("Enter Email: "))

#V0
def contactLocation(NewContact : Contact, cur = None) -> Contact:
    command = None
    newContact = Contact(NewContact)
    while(True): #command not next or back and isComplete
        Display.clearDisplay()
        print("Location")
        print('-' * 80)
        print(f'{"1:":3}{"Street:":20}{newContact.getStreet():20}')
        print(f'{"2:":3}{"City:":20}{newContact.getCity():20}')
        print(f'{"3:":3}{"State:":20}{newContact.getState():20}')
        print(f'{"4:":3}{"Zip:":20}{newContact.getZipCode():20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        command = input("Enter Command Number => ")
        if(command == 'c'): return NewContact
        if(command == 's'): return newContact
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 1): newContact.setStreet(input("Enter Street Address => "))
        elif(command == 2): newContact.setCity(input("Enter City Name => "))
        elif(command == 3): newContact.setState(input("Enter State Name => "))
        elif(command == 4): newContact.setZipCode(input("Enter Zip Code => "))

#V1
def contactOrganization(NewContact : Contact, cur = None) -> Contact:
    newContact = Contact(NewContact)
    message = ""
    while(True):
        Display.clearDisplay()
        print("Organizations")
        print('-' * 80)
        if(len(newContact.getOrganizations()) == 0): print("  (none)")
        for orgName in newContact.getOrganizations():
            print(f'{"L->":>5}{orgName}')
        print()
        print(f'{"1:":3}{"Add Organization":20}')
        print(f'{"2:":3}{"Remove Organization":20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""):
            print(message)
        message = ""
        command = input("Enter Command => ")
        if(command == "c"):
            return NewContact
        if(command == "s"):
            return newContact

        if(command == "1"):
            orgName = pickOrganization(cur)
            if(orgName is None):
                continue
            newContact.addOrganization(orgName, UpdateRemove.getOrganizationID(cur, orgName))
            message = f"{orgName} has been added..."

        elif(command == "2"):
            current = {i + 1: name for i, name in enumerate(newContact.getOrganizations())}
            if(len(current) == 0):
                continue
            for key, value in current.items():
                print(f'{str(key) + ":":5}{value}')
            choice = input("Remove which number? Leave blank if none => ")
            if(choice.isdigit() and int(choice) in current):
                newContact.removeOrganization(current[int(choice)])
                message = f"{current[int(choice)]} has been removed..."


#V0
def contactValidation(NewContact : Contact) -> bool:
    Display.clearDisplay()
    isValid = NewContact.isValid()
    if(isValid): return True

    if(NewContact.getFirstName() == ""): print("A contact must have a first name")
    if(NewContact.getLastName() == ""): print("A contact must have a last name")
    if(len(NewContact.getContactTypes()) == 0): print("A contact must have a contact type")
    if(len(NewContact.getPhoneNumbers()) == 0): print("A contact must have a phone number on record")
    input("press ENTER to continue...")
    return False

#V0
optionsNewContact = {
    1 : contactName,
    2 : contactType,
    3 : contactPhone,
    4 : contactEmail,
    5 : contactLocation,
    6 : contactOrganization
}

#V0
def addOrganization(cur) -> None:
    NewOrganization = Organization()

    valid = False
    while(not valid):
        Display.clearDisplay()
        print("New Organization")
        print('-' * 80)
        print(f'{"1:":3}{"Organization":27}')
        print(f'{"L->":>8}{"Name: ":22}{NewOrganization.getName()}')
        print(f'{"2:":3}{"Organization Type":27}')
        for orgType in NewOrganization.getOrgTypes():
            print(f'{"     L->":30}{orgType}')
        print(f'{"3:":3}{"Phone"}')
        for key, value in NewOrganization.getPhoneNumbers().items():
            print(f'{"L->":>8}{value:22}{key}')        
        print(f'{"4:":3}{"Designations"}')
        for designation in NewOrganization.getDesignations():
            print(f'{"     L->":30}{designation}')
        print(f'{"5:":3}{"Location":27}')
        print(f'{"L->":>8}{"Street:":22}{NewOrganization.getStreet()}')
        print(f'{"L->":>8}{"City:":22}{NewOrganization.getCity()}')
        print(f'{"L->":>8}{"State:":22}{NewOrganization.getState()}')
        print(f'{"L->":>8}{"Zip Code:":22}{NewOrganization.getZipCode()}')
        print(f'{"6:":3}{"Contractor":20}')
        for specialty in NewOrganization.getContractorSpecialties():
            print(f'{"     L->":30}{specialty}')
        print(f'{"7:":3}{"Supplier":20}')
        for specialty in NewOrganization.getSupplierSpecialties():
            print(f'{"     L->":30}{specialty}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        command = input("Enter Command Number => ")
        if(command == 'c'): return None
        if(command == 's'): valid = organizationConfirmation(NewOrganization)
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionsNewOrganization): continue
        NewOrganization = optionsNewOrganization[command](NewOrganization, cur)
    AddQueries.insertNewOrganization(NewOrganization, cur)

#VO
def organizationName(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)

    valid = False
    message = ""
    while(not valid): #command not next or back and isComplete
        Display.clearDisplay()
        print(f'Organization: {newOrganization.getName()}')
        print('-' * 80)
        print(f'{"1:":3}{"Name":20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command => ")
        if(command == 'c'): return NewOrganization
        if(command == 's'): 
            valid = newOrganization.getName() != ""
            message = "new organization must have a name"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 1): newOrganization.setName(input("Enter Name => "))

    return newOrganization

#VO
def organizationType(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)
    orgTypes = AddQueries.getOrganizationTypes(cur)

    newOrganizationType = ("", 0)
    if(len(newOrganization.getOrgTypes()) > 0):
        (orgType, orgID) = list(newOrganization.getOrgTypes().items())[0]
        newOrganizationType = (orgType, orgID)

    valid = False
    message = ""
    while(not valid):
        Display.clearDisplay()
        print(f'Organization Type: {newOrganizationType[0]}')
        print('-' * 80)
        for key, value in orgTypes.items():
            print(f'{str(key) + ":":>3}{" " + value:20}')
        print()
        print(f'{"c:":>3}{" Cancel":20}')
        print(f'{"s:":>3}{" Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command Number => ")
        if(command == "c"): return NewOrganization
        if(command == "s"):
            valid = newOrganizationType != ("", 0)
            message = "new organization entry must have a organization type"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in orgTypes): continue
        newOrganizationType = (orgTypes[command], command)

    if(len(newOrganization.getOrgTypes()) > 0):
        oldOrgType = list(newOrganization.getOrgTypes().keys())[0]
        newOrganization.removeOrgType(oldOrgType)

    newOrganization.addOrgType(newOrganizationType[0], newOrganizationType[1])
    
    return newOrganization

#VO
def organizationPhone(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)
    
    newPhone = ("", "")
    if(len(newOrganization.getPhoneNumbers()) > 0):
        (phoneNumber, phoneType) = list(newOrganization.getPhoneNumbers().items())[0]
        newPhone = (phoneNumber, phoneType)

    valid = False
    message = ""
    while(not valid):
        Display.clearDisplay()
        if(newPhone[0] == ""): print(f'Phone:')
        else: print(f'Phone: {newPhone[0]} ({newPhone[1]})')
        print('-' * 80)
        print()
        if(newPhone[0] == ""): print(f'{"a:":3}{"Add:":20}')
        else: print(f'{"o:":3}{"Overwrite:":20}')
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command => ")
        if(command == 'a' or command == 'o'): 
            newPhone = newOrganizationPhone(newPhone, cur)
        if(command == 'c'): return NewOrganization
        if(command == 's'): 
            valid = newPhone[0] != ""
            message = "a new organization must have a phone number on record"

    if(len(newOrganization.getPhoneNumbers()) > 0):
        phoneNumber = list(newOrganization.getPhoneNumbers().keys())[0]
        newOrganization.removePhoneNumber(phoneNumber)

    newOrganization.addPhoneNumber(newPhone[0], newPhone[1])

    return newOrganization

#VO
def organizationPhoneType(newPhone: tuple, cur = None) -> tuple:
    phoneTypes = AddQueries.getOrganizationPhoneTypes(cur)

    valid = False
    while(not valid):
        Display.clearDisplay()
        print(f'Phone Type: {newPhone[0]}')
        print('-' * 80)
        for key, value in phoneTypes.items():
            print(f'{str(key) + ":":3}{value:20}')
        print()
        command = input("Enter Command => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in phoneTypes): continue
        newPhone = (newPhone[0], phoneTypes[command])
        valid = True
    return newPhone

#VO
def newOrganizationPhone(NewPhone:tuple ,cur = None) -> tuple:
    Display.clearDisplay()
    print("New Phone")
    print('-' * 80)
    newPhone = (input("Enter Phone Number => "), "")
    newPhone = organizationPhoneType(newPhone, cur)
    Display.clearDisplay()
    if(input(f'would you like to add {newPhone[0]} (y/n): ') == 'y'): return newPhone
    else: return NewPhone

#VO
def organizationDesignation(NewOrganization: Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)
    orgDesignations = AddQueries.getOrganizationDesignations(cur)

    newOrgDesignation = ("", 0)
    if(len(newOrganization.getDesignations()) > 0):
        (desName, desID) = list(newOrganization.getDesignations().items())[0]
        newOrgDesignation = (desName, desID)

    valid = False
    message = ""
    while(not valid):
        Display.clearDisplay()
        print(f'Organization Designation: {newOrgDesignation[0]}')
        print('-' * 80)
        for key, value in orgDesignations.items():
            print(f'{str(key) + ":":>3}{" " + value:20}')
        print()
        print(f'{"c:":>3}{" Cancel":20}')
        print(f'{"s:":>3}{" Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command Number => ")
        if(command == "c"): return NewOrganization
        if(command == "s"):
            valid = newOrgDesignation != ("", 0)
            message = "new organization entry must have a organization type"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in orgDesignations): continue
        newOrgDesignation = (orgDesignations[command], command)

    if(len(newOrganization.getDesignations()) > 0):
        oldOrgType = list(newOrganization.getDesignations().keys())[0]
        newOrganization.removeDesignation(oldOrgType)

    newOrganization.addDesignation(newOrgDesignation[0], newOrgDesignation[1])
    
    return newOrganization

#VO
def organizationLocation(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)

    while(True): #command not next or back and isComplete
        Display.clearDisplay()
        print("Location")
        print('-' * 80)
        print(f'{"1:":3}{"Street:":20}{newOrganization.getStreet():20}')
        print(f'{"2:":3}{"City:":20}{newOrganization.getCity():20}')
        print(f'{"3:":3}{"State:":20}{newOrganization.getState():20}')
        print(f'{"4:":3}{"Zip:":20}{newOrganization.getZipCode():20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        command = input("Enter Command Number => ")
        if(command == 'c'): return NewOrganization
        if(command == 's'): return newOrganization
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command == 1): newOrganization.setStreet(input("Enter Street Address => "))
        elif(command == 2): newOrganization.setCity(input("Enter City Name => "))
        elif(command == 3): newOrganization.setState(input("Enter State Name => "))
        elif(command == 4): newOrganization.setZipCode(input("Enter Zip Code => "))

#VO
def organizationContractor(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)

    specialty = ("", 0)
    if(len(newOrganization.getContractorSpecialties()) > 0):
        (specName, specID) = list(newOrganization.getContractorSpecialties().items())[0]
        specialty = (specName, specID)

    valid = False
    message = ""
    commandOptions = AddQueries.getContractSpecialties(cur)
    while(not valid):
        Display.clearDisplay()
        print(f'Contractor Specialties: {specialty[0]}')
        print('-' * 80)
        for c, v in list(commandOptions.items()):
            print(f'{str(c) + ":":>3}{" " + str(v[0]):20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command =>")
        if(command == "c"): return NewOrganization
        if(command == "s"):
            valid = specialty != ("", 0)
            message = "must select specialty before submitting"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in commandOptions): continue
        (specName, specID) = commandOptions[command]
        specialty = (specName, specID)
        
    if(len(newOrganization.getContractorSpecialties()) > 0):
        specName = list(newOrganization.getContractorSpecialties().keys())[0]
        newOrganization.removeContractorSpecialty(specName)

    newOrganization.addContractorSpecialty(specialty[0], specialty[1])

    return newOrganization

#VO
def organizationSupplier(NewOrganization : Organization, cur = None) -> Organization:
    newOrganization = Organization(NewOrganization)
    
    specialty = ("", 0)
    if(len(newOrganization.getSupplierSpecialties()) > 0):
        (specName, specID) = list(newOrganization.getSupplierSpecialties().items())[0]
        specialty = (specName, specID)

    valid = False
    message = ""
    commandOptions = AddQueries.getSupplierSpecialties(cur)
    while(not valid):
        Display.clearDisplay()
        print(f'Contractor Specialties: {specialty[0]}')
        print('-' * 80)
        for c, v in list(commandOptions.items()):
            print(f'{str(c) + ":":>3}{" " + str(v[0]):20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print(f'{"s:":3}{"Submit":20}')
        print()
        if(message != ""): print(message)
        command = input("Enter Command =>")
        if(command == "c"): return NewOrganization
        if(command == "s"):
            valid = specialty != ("", 0)
            message = "must select specialty before submitting"
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in commandOptions): continue
        (specName, specID) = commandOptions[command]
        specialty = (specName, specID)
        
    if(len(newOrganization.getSupplierSpecialties()) > 0):
        specName = list(newOrganization.getSupplierSpecialties().keys())[0]
        newOrganization.removeSupplierSpecialty(specName)

    newOrganization.addSupplierSpecialty(specialty[0], specialty[1])

    return newOrganization

#VO
def organizationConfirmation(NewOrganization : Organization) -> bool:
    Display.clearDisplay()
    if(NewOrganization.isValid()):
        return True

    if(NewOrganization.getName() == ""):
        print("An organization must have a name!")
    if(len(NewOrganization.getOrgTypes()) == 0):
        print("An organization must have an organization type!")
    if(len(NewOrganization.getPhoneNumbers()) == 0):
        print("An organization must have a phone number!")

    input("press ENTER to continue...")
    return False

#VO
optionsNewOrganization = {
    1 : organizationName,
    2 : organizationType,
    3 : organizationPhone,
    4 : organizationDesignation,
    5 : organizationLocation,
    6 : organizationContractor,
    7 : organizationSupplier
}

recordOptions = {
    1 : addContact,
    2 : addOrganization
}
