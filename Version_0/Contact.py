
class Contact:

    #Fun Fact No overloading constructors
    def __init__(self, toCopy=None):
        # Private instance variables
        self.__contactID        = 0
        self.__firstName        = ""
        self.__lastName         = ""
        self.__contactTypes     = {}    #{contactType, contactTypeID}: dict
        self.__phone            = {}    #{phoneNumber, phoneType}: dict
        self.__email            = ""
        self.__street           = ""
        self.__city             = ""
        self.__state            = ""
        self.__zip              = ""
        self.__organizations    = {}    #{orgName, orgID}: dict

        # Copy constructor functionality
        if toCopy is not None:
            self.__contactID = toCopy.getContactID()
            self.__firstName = toCopy.getFirstName()
            self.__lastName = toCopy.getLastName()
            self.__contactTypes = toCopy.getContactTypes()
            self.__phone = toCopy.getPhoneNumbers()
            self.__email = toCopy.getEmail()
            self.__street = toCopy.getStreet()
            self.__city = toCopy.getCity()
            self.__state = toCopy.getState()
            self.__zip = toCopy.getZipCode()
            self.__organizations = toCopy.getOrganizations()

    #Contact ID
    def getContactID(self) -> int:
        return self.__contactID
    def setContactID(self, contactID : int) -> None:
        self.__contactID = contactID

    #First Name
    def getFirstName(self) -> str:
        return self.__firstName
    def setFirstName(self, firstName : str) -> None:
        self.__firstName = firstName

    #Last Name
    def getLastName(self) -> str:
        return self.__lastName
    def setLastName(self, lastName : str) -> None:
        self.__lastName = lastName

    #Contact Type
    def getContactTypes(self) -> dict:
        newContactTypes = {}
        for key, value in self.__contactTypes.items():
            newContactTypes[key] = value
        return newContactTypes
    def addContactType(self, contactType: str, contactTypeID: int) -> None:
        if(contactType in self.__contactTypes): return
        self.__contactTypes[contactType] = contactTypeID
    def removeContactType(self, contactType) -> None:
        if(contactType not in self.__contactTypes): return
        del self.__contactTypes[contactType]

    #Phone Information
    def getPhoneNumbers(self) -> dict:
        newPhoneNumbers = {}
        for key, value in self.__phone.items():
            newPhoneNumbers[key] = value
        return newPhoneNumbers
    def addPhoneNumber(self, phoneNumber:str, phoneType:str = None) -> None:
        if(phoneNumber is None): return
        if(phoneType is None): phoneType = ""
        self.__phone[phoneNumber] = phoneType
    def removePhoneNumber(self, phoneNumber) -> None:
        if(phoneNumber not in self.__phone): return
        del self.__phone[phoneNumber]

    #Email
    def getEmail(self):
        return self.__email
    def setEmail(self, email : str):
        if(email is None): return
        self.__email = email

    #Street
    def getStreet(self) -> str:
        return self.__street
    def setStreet(self, street:str) -> None:
        if(street is None): return
        self.__street = street

    #City
    def getCity(self) -> str:
        return self.__city
    def setCity(self, city:str) -> None:
        if(city is None): return
        self.__city = city

    #State
    def getState(self) -> str:
        return self.__state
    def setState(self, state:str) -> str:
        if(state is None): return
        self.__state = state

    #Zip
    def getZipCode(self) -> str:
        return self.__zip
    def setZipCode(self, zip:str) -> None:
        if(zip is None): return
        self.__zip = zip

    #Organization
    def getOrganizations(self) -> dict:
        newOrganizations = {}
        for key, value in self.__organizations.items():
            newOrganizations[key] = value
        return newOrganizations
    def addOrganization(self, organization:str, orgID: int) -> None:
        if(organization is None): return
        if(organization in self.__organizations): return
        self.__organizations[organization] = orgID
    def removeOrganization(self, organization:str) -> None:
        if(organization not in self.__organizations): return
        del self.__organizations[organization]

    #Populate
    def populateContact(self, line: tuple) -> None:
        '''
        Expected input tuple:\n
        (Contact.contactID, firstName, lastName, contactType, ContactType.contactTypeID, phone, phoneType, 
        email, Contact.street, Contact.city, Contact.state, Contact.zip, orgName, Organization.orgID)
        '''
        self.setContactID(line[0])
        self.setFirstName(line[1])   
        self.setLastName(line[2])            
        self.addContactType(line[3], line[4])            
        self.addPhoneNumber(line[5], line[6])  
        self.setEmail(line[7])          
        self.setStreet(line[8])
        self.setCity(line[9])
        self.setState(line[10])
        self.setZipCode(line[11])
        self.addOrganization(line[12], line[13])

    #Process
    def processContact(self) -> tuple:
        '''
        Expected input typle:
        (contactID, firstName, lastName, email, street, city, state, zip)
        '''

        contactID = self.__contactID
        firstName = self.__firstName
        lastName = self.__lastName
        email = self.__email
        if(email == ""): email = None
        street = self.__street
        if(street == ""): street = None
        city = self.__city
        if(city == ""): city = None
        state = self.__state
        if(state == ""): state = None
        zip = self.__zip
        if(zip == ""): zip = None
        else: zip = int(zip)
        return (contactID, firstName, lastName, email, street, city, state, zip)

    def processContact_has_Type(self, index = 0) -> tuple:
        '''
        (contactID, contactTypeID): tuple\n
        '''
        if(index >= len(self.__contactTypes)): return None
        contactID = self.__contactID
        contactTypeID = list(self.__contactTypes.values())[index]
        return(contactID, contactTypeID)

    def processContactPhone(self, index = 0) -> tuple:
        '''
        (contactID, phoneType, phone): tuple\n
        '''
        if(index >= len(self.__phone)): return None
        contactID = self.__contactID
        (phoneNumber, phoneType) = list(self.__phone.items())[index]
        if(phoneType == ""): phoneType = None
        return (contactID, phoneType, phoneNumber)

    def processContact_has_Org(self, index = 0) -> tuple:
        '''
        (orgID, contactID): tuple\n
        '''
        if(index >= len(self.__organizations)): return None
        contactID = self.__contactID
        orgID = list(self.__organizations.values())[index]
        return (orgID, contactID)

    #Validation
    def isValid(self) -> bool:
        return (self.__firstName != "" and self.__lastName != "" and
                len(self.__contactTypes) > 0 and len(self.__phone) > 0)

    #Print
    def print(self, printOptions:tuple = None) -> None:
        #Python doesn'printOptions overload
        if(printOptions is None): 
            printOptions = ("id", "contact", "contactType", "phone", "email", "location", "organization")
        if("id" in printOptions):print(f'{"ID:":30}{self.__contactID}')
        if("firstName" in printOptions or "lastName" in printOptions or "contact" in printOptions):
            print("Contact")
            if("firstName" in printOptions or "contact" in printOptions): print(f'{"L->":>5}{"First Name:":25}{self.__firstName}')
            if("lastName" in printOptions  or "contact" in printOptions): print(f'{"L->":>5}{"Last Name:":25}{self.__lastName}')
        if("contactType" in printOptions):
            print("ContactType")
            for contactType in self.__contactTypes:
                print(f'{"  L->":30}{contactType}')
        if("phone" in printOptions):
            print("Phone")
            for key, value in self.__phone.items():
                print(f'{"L->":>5}{value:25}{key}')
        if("email" in printOptions): print(f'{"Email:":30}{self.__email}')
        if("location" in printOptions):
            print("Location")
            print(f'{"L->":>5}{"Street:":25}{self.__street}')
            print(f'{"L->":>5}{"City:":25}{self.__city}')
            print(f'{"L->":>5}{"State:":25}{self.__state}')
            print(f'{"L->":>5}{"Zip Code:":25}{self.__zip}')
        if("organization" in printOptions): 
            print(f'{"Organization:":30}')
            for organization in self.__organizations:
                print(f'{"  L->":30}{organization}')
        









