

class Person:
    def __init__(self, toCopy = None):
        # Person Table
        self.__personID:    int         = None
        self.__fullName:    tuple       = ()    #(firstName: str, lastName: str)
        self.__location:    tuple       = ()    #(street: str, city: str, state: str, zip: str)

        #Intersection Tables
        self.__contact:     list[tuple] = []    #[(contact: str, contactTypeID: int)]   * Person_has_Contact
        self.__perRole:     list[int]   = []    #[roleID: int]                          * Person_has_Role
        self.__orgRole:     list[tuple] = []    #[(orgID: int, roleID: int)]            * Org_has_PersonRole


        # Copy constructor functionality
        if toCopy is not None:
            self.__personID     = toCopy.getPersonID()
            self.__fullName     = toCopy.getFullName()
            self.__location     = toCopy.getLocation()

            self.__contact      = toCopy.getContact()
            self.__perRole      = toCopy.getPerRole()
            self.__orgRole      = toCopy.getOrgRole()

# PERSON ID
    def getPersonID(self) -> int:
        return self.__personID
    def setPersonID(self, personID: int) -> None:
        self.__personID = personID

# First Name
    def getFirstName(self) -> str:
        return self.__fullName[0]
# Last Name
    def getLastName(self) -> str:
        return self.__fullName[1]
# FULL NAME
    def getFullName(self) -> tuple:
        ''' (firstName: str, lastName: str) '''
        return self.__fullName
    def setFullName(self, fullName: tuple) -> None:
        ''' (firstName: str, lastName: str) '''
        first:  str = fullName[0].strip()
        last:   str = fullName[1].strip()
        if(first    == ""): first = None
        if(last     == ""): last = None
        self.__fullName = (first, last)

# Street
    def getStreet(self) -> str:
        return self.__location[0]
# City
    def getCity(self) -> str:
        return self.__location[1]
# State
    def getState(self) -> str:
        return self.__location[2]
# Zip
    def getZip(self) -> str:
        return self.__location[3]
# LOCATION
    def getLocation(self) -> tuple:
        ''' (street: str, city: str, state: str, zip: str) '''
        return self.__location
    def setLocation(self, location: tuple) -> None:
        ''' (street: str, city: str, state: str, zip: str) '''

        street: str = location[0]
        city:   str = location[1]
        state:  str = location[2]
        zip:    str = location[3]
        if(street   == None): street  = ""
        if(city     == None): city    = ""
        if(state    == None): state   = ""
        if(zip      == None): zip     = ""
        self.__location = (street, city, state, zip)


# CONTACT
    def getContact(self) -> list[tuple]:
        ''' data => (contact: str, contactTypeID: int) '''
        newList = []
        for data in self.__contact:
            newList.append(data)
        return newList
    def addContact(self, data: tuple) -> None:
        ''' data => (contact: str, contactTypeID: int) '''
        if data in self.__contact: return None
        contact:        str = data[0].strip()
        contactTypeID:  int = data[1]
        self.__contact.append((contact, contactTypeID))
    def removeContact(self, data: tuple) -> None:
        ''' data => (personID: int, contact: str, contactTypeID: int) '''
        if data not in self.__contact: return None
        self.__contact.remove(data)

# PERSON ROLE
    def getPerRole(self) -> list[int]:
        ''' return => [roleID: int] '''
        newList = []
        for data in self.__perRole:
            newList.append(data)
        return newList
    def addPerRole(self, roleID: int) -> None:
        if roleID in self.__perRole: return None
        self.__perRole.append(roleID)
    def removePerRole(self, roleID: int) -> None:
        if roleID not in self.__perRole: return None
        self.__perRole.remove(roleID)

# ORGANIZATION ROLE
    def getOrgRole(self) -> list[tuple]:
        ''' return => [(orgID: int, roleID: int)] '''
        newList = []
        for data in self.__orgRole:
            newList.append(data)
        return newList
    def addOrgRole(self, t: tuple) -> None:
        ''' t => (orgID: int, roleID: int) '''
        if t in self.__orgRole: return None
        self.__orgRole.append(t)
    def removeOrgRole(self, t: tuple) -> None:
        ''' t => (orgID: int, roleID: int) '''
        if t not in self.__orgRole: return None
        self.__orgRole.remove(t)

# POPULATE
    def populatePerson(self, t: tuple) -> None:
        ''' t => (firstName: str, lastName: str,
                  street: str, city: str, state: str, zip: str)'''
        (firstName, lastName, street, city, state,  zip) = t
        fullName = (firstName, lastName)
        self.setFullName(fullName)
        location = (street, city, state, zip)
        self.setLocation(location)

    def populatePerson_has_Contact(self, t: tuple) -> None:
        ''' t => (contact: str, contactTypeID: int) '''
        self.addContact(t)


    def populatePerson_has_Role(self, t: tuple) -> None:
        ''' t => (roleID: int) '''
        (roleID,) = t
        self.addPerRole(roleID)
    
    def populateOrg_has_Person(self, t: tuple) -> None:
        ''' t => (orgID: int, roleID: int) '''
        self.addOrgRole(t)

# PROCESS
    def processPerson(self) -> tuple:
        ''' return => (firstName: str, lastName: str,
                       street: str, city: str, state: str, zip: str)'''
        firstName   = self.getFirstName()
        lastName    = self.getLastName()
        street      = self.getStreet()
        city        = self.getCity()
        state       = self.getState()
        zip         = self.getZip()
        return (firstName, lastName, street, city, state, zip)   

    def processPerson_has_Contact(self, index = 0) -> tuple:
        ''' return => (contact: str, contactTypeID: int) '''
        if len(self.__contact) == 0: return None
        if len(self.__contact) <= index: return None
        return self.__contact[index]

    def processPerson_has_Role(self, index = 0) -> tuple:
        ''' return => (personID: int, roleID: int) '''
        if len(self.__perRole) == 0:        return None
        if len(self.__perRole) <= index:    return None
        return self.__perRole[index] 

    def processOrg_has_Person(self, index = 0) -> tuple:
        ''' return => (orgID:int, personID: int, roleID: int) '''
        if len(self.__orgRole) == 0:        return None
        if len(self.__orgRole) <= index:    return None
        return self.__orgRole[index]

#VALIDATE
    def validatePerson(self) -> list[str]:
        errors = []
        if self.getFirstName() == "":
            errors.append("Person must have a first name")
        if self.getLastName() == "":
            errors.append("Person must have a last name")
        if len(self.__contact) == 0:
            errors.append("Person must have a contact on record")
        return errors
