
class Organization:
    def __init__(self, toCopy = None):
        # Person Table
        self.__orgID:       int     = 0
        self.__orgName:     str     = ""
        self.__location:    tuple       = ()    #(street: str, city: str, state: str, zip: str)

        #Intersection Tables
        self.__contact:     list[tuple] = []    #[(contact: str, contactTypeID: int)]   * Org_has_Contact
        self.__orgType:     list[int]   = []    #[orgTypeID: int]                       * Org_has_Type
        self.__designation: list[int]   = []    #[desID: int]
        self.__supplier:    list[int]   = []    #[specID: int]
        self.__contractor:  list[int]   = []    #[specID: int]
        self.__perRole:     list[tuple] = []    #[(personID: int, roleID: int)]                          * 


        # Copy constructor functionality
        if toCopy is not None:
            self.__orgID        = toCopy.getOrgID()
            self.__orgName      = toCopy.getOrgName()
            self.__location     = toCopy.getLocation()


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
        street: str = location[0].strip()
        city:   str = location[1].strip()
        state:  str = location[2].strip()
        zip:    str = location[3].strip()
        if(street   == ""): street  = None
        if(city     == ""): city    = None
        if(state    == ""): state   = None
        if(zip      == ""): zip     = None
        self.__location = (street, city, state, zip)

    
# CONTACT
# ORGANIZATION TYPE
# DESIGNATION
# SUPPLIER
# CONTRACTOR
# PERSON ROLE

# POPULATE
    def populateOrg(self, t: tuple) -> None:
        ''' t => (orgName: str
                  street: str, city: str, state: str, zip: str)''' 
        (orgName, street, city, state, zip) = t
        self.setOrgName(orgName)
        location = (street, city, state, zip)
        self.setLocation(location)

# PROCESS

#VALIDATE
