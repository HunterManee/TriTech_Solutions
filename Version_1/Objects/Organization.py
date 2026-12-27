
class Organization:
    def __init__(self, toCopy = None):
        # Organization Table
        self.__orgID:       int         = 0
        self.__orgName:     str         = ""
        self.__location:    tuple       = ()    #(street: str, city: str, state: str, zip: str)

        # Intersection Tables
        self.__contact:     list[tuple] = []    #[(contact: str, contactTypeID: int)]   * Org_has_Contact
        self.__orgType:     list[int]   = []    #[orgTypeID: int]                       * Org_has_Type
        self.__designation: list[int]   = []    #[desID: int]                           * Org_has_Designation
        self.__supplier:    list[int]   = []    #[specID: int]                          * ORg_has_Supplier
        self.__contractor:  list[int]   = []    #[specID: int]                          * Org_has_Contractor
        self.__orgRole:     list[tuple] = []    #[(personID: int, roleID: int)]         * Org_has_Person


        # Copy constructor functionality
        if toCopy is not None:
            self.__orgID        = toCopy.getOrgID()
            self.__orgName      = toCopy.getOrgName()
            self.__location     = toCopy.getLocation()

            self.__contact      = toCopy.getContact()
            self.__orgType      = toCopy.getOrgType()
            self.__designation  = toCopy.getDesignation()
            self.__supplier     = toCopy.getSupplier()
            self.__contractor   = toCopy.getContractor()
            self.__orgRole      = toCopy.getPersonRole()


# ORG ID
    def getOrgID(self) -> int:
        return self.__orgID
    def setOrgID(self, orgID: int) -> None:
        self.__orgID = orgID

# ORGANIZATION NAME
    def getOrgName(self) -> str:
        return self.__orgName
    def setOrgName(self, orgName: str) -> None:
        self.__orgName = orgName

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
        if(street   == ""): street  = None
        if(city     == ""): city    = None
        if(state    == ""): state   = None
        if(zip      == ""): zip     = None
        self.__location = (street, city, state, zip)

# CONTACT
    def getContact(self) -> list[tuple]:
        ''' data => [(contact: str, contactTypeID: int)] '''
        newList = []
        for data in self.__contact:
            newList.append(data)
        return newList
    def addContact(self, data: tuple) -> None:
        ''' data => (contact: str, contactTypeID: int) '''
        if data in self.__contact: return None
        self.__contact.append(data)
    def removeContact(self, data: tuple) -> None:
        ''' data => (contact: str, contaactTypeID: int) '''
        if data not in self.__contact: return None
        self.__contact.remove(data)

# ORGANIZATION TYPE
    def getOrgType(self) -> list[int]:
        ''' return => [orgTypeID: int] '''
        newList = []
        for data in self.__orgType:
            newList.append(data)
        return newList
    def addOrgType(self, orgTypeID: int) -> None:
        if orgTypeID in self.__orgType: return None
        self.__orgType.append(orgTypeID)
    def removeOrgType(self, orgTypeID: int) -> None:
        if orgTypeID not in self.__orgType: return None
        self.__orgType.remove(orgTypeID)

# DESIGNATION
    def getDesignation(self) -> list[int]:
        ''' return => [desID: int] '''
        newList = []
        for data in self.__designation:
            newList.append(data)
        return newList
    def addDesignation(self, desID: int) -> None:
        if desID in self.__designation: return None
        self.__designation.append(desID)
    def removeDesignation(self, desID: int) -> None:
        if desID not in self.__designation: return None
        self.__designation.remove(desID)

# SUPPLIER
    def getSupplier(self) -> list[int]:
        ''' return => [specID: int] '''
        newList = []
        for data in self.__supplier:
            newList.append(data)
        return newList
    def addSupplier(self, specID: int) -> None:
        if specID in self.__supplier: return None
        self.__supplier.append(specID)
    def removeSupplier(self, specID: int) -> None:
        if specID not in self.__supplier: return None
        self.__supplier.remove(specID)

# CONTRACTOR
    def getContractor(self) -> list[int]:
        ''' return => [specID: int] '''
        newList = []
        for data in self.__contractor:
            newList.append(data)
        return newList
    def addContractor(self, specID: int) -> None:
        if specID in self.__contractor: return None
        self.__contractor.append(specID)
    def removeContractor(self, specID: int) -> None:
        if specID not in self.__contractor: return None
        self.__contractor.remove(specID)

# ORGANIZATION ROLE
    def getOrgRole(self) -> list[tuple]:
        ''' return => [(personID: int, roleID: int)] '''
        newList = []
        for data in self.__orgRole:
            newList.append(data)
        return newList
    def addOrgRole(self, data: tuple) -> None:
        if data in self.__orgRole: return
        self.__orgRole.append(data)
    def removeOrgRole(self, data: tuple) -> None:
        if data not in self.__orgRole: return
        self.__orgRole.remove(data)        

# POPULATE
    def populateOrg(self, data: tuple) -> None:
        ''' data => (orgName: str
                  street: str, city: str, state: str, zip: str)''' 
        (orgName, street, city, state, zip) = data
        self.setOrgName(orgName)
        location = (street, city, state, zip)
        self.setLocation(location)

    def populateOrg_has_Contact(self, data: tuple) -> None:
        ''' data => (contact: str, contactTypeID: int) '''
        self.addContact(data)

    def populateOrgType(self, data: tuple) -> None:
        ''' data => (orgTypeID: int) '''
        (orgTypeID, ) = data
        self.addOrgType(orgTypeID)

    def populateOrg_has_Designation(self, data: tuple) -> None:
        ''' data => (desID: int) '''
        (desID, ) = data
        self.addDesignation(desID)

    def populateOrg_has_Supplier(self, data: tuple) -> None:
        ''' data => (specID: int) '''
        (specID, ) = data
        self.addSupplier(specID)

    def populateOrg_has_Contractor(self, data: tuple) -> None:
        ''' data => (specID: int) '''
        (specID, ) = data
        self.addContractor(specID)

    def populateOrg_has_Person(self, data: tuple) -> None:
        ''' data => (personID: int, roleID: int) '''
        self.addOrgRole(data)


# PROCESS

#VALIDATE
