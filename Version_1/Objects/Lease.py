from datetime import date

class Lease:
    def __init__(self, toCopy = None):
        # Person Table
        self.__leaseID:     int         = None
        self.__lifeTime:    tuple       = ()    #(leaseStart: Date, leaseEnd: Date)
        self.__rent:        float       = None  
        self.__orgID:       int         = None

        # Intersection Table
        self.__person:      list[int]   = []    #[personID]                     * Person_has_Lease
        self.__space:       list[tuple] = []    #[(buldingID: int, unit: str)]  * LeasedSpace

        # Copy constructor functionality
        if toCopy is not None:
            self.__leaseID  = toCopy.getLeaseID()
            self.__lifeTime = toCopy.getLifeTime()
            self.__rent     = toCopy.getRent()
            self.__orgID    = toCopy.getOrgID()

            self.__person   = toCopy.getPerson()
            self.__space    = toCopy.getSpace()



# LEASE ID
    def getLeaseID(self) -> int:
        return self.__leaseID
    def setLeaseID(self, leaseID) -> None:
        self.__leaseID = leaseID

# LIFETIME
    def getLifeTime(self) -> tuple:
        '''  return => (leaseStart: Date, leaseEnd: Date) '''
        return self.__lifeTime
    def setLifeTime(self, lifeTime: tuple) -> None:
        '''  return => (leaseStart: Date, leaseEnd: Date) '''
        self.__lifeTime = lifeTime

# RENT
    def getRent(self) -> float:
        return self.__rent
    def setRent(self, rent: float) -> None:
        self.__rent = rent

# ORAGNIZATION ID
    def getOrgID(self) -> int:
        return self.__orgID
    def setOrgID(self, orgID: int) -> None:
        self.__orgID = orgID

# PERSON
    def getPerson(self) -> list[int]:
        ''' return => [personID: int] '''
        newList = []
        for personID in self.__person:
            newList.append(personID)
        return newList
    def addPerson(self, personID: int) -> None:
        if personID in self.__person: return None
        self.__person.append(personID)
    def removePerson(self, personID: int) -> None:
        if personID not in self.__person: return None
        self.__person.remove(personID)

# SPACE
    def getSpace(self) -> list[tuple]:
        '''  return => [(buldingID: int, unit: str)] '''
        newList = []
        for data in self.__space:
            newList.append(data)
        return newList
    def addSpace(self, space: tuple) -> None:
        ''' space => (buldingID: int, unit: str) '''
        if space in self.__space: return None
        self.__space.append(space)
    def removeSpace(self, space: tuple) -> None:
        ''' space => (buldingID: int, unit: str) '''
        if space not in self.__space: return None
        self.__space.remove(space)

# POPULATE
    def populateLease(self, data: tuple) -> None:
        '''  data => (leaseStart: Date, leaseEnd: Date, rent: float, orgID: int) '''
        (leaseStart, leaseEnd, rent, orgID) = data
        lifeTime = (leaseStart, leaseEnd)
        self.setLifeTime(lifeTime)
        self.setRent(rent)
        self.setOrgID(orgID)

    def populatePerson(self, data: tuple) -> None:
        ''' data => (personID: int)  '''
        (personID,) = data
        self.addPerson(personID)

    def populateSpace(self, data: tuple) -> None:
        '''  data => (buldingID: int, unit: str) '''
        self.addSpace(data)

# PROCESS

# VALIDATE