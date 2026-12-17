from datetime import date

class Lease:
        #Fun Fact No overloading constructors
    def __init__(self, toCopy=None):
        # Private instance variables
        self.__leaseID      = 0
        self.__lessee       = ""
        self.__orgName      = ""
        self.__leaseStart   = None
        self.__leaseEnd     = None
        self.__rent         = 0
        self.__units        = {}    #{unitNo, (squareFeet, buildingName)}

        # Copy constructor functionality
        if toCopy is not None:
            self.__leaseID      = toCopy.getLeaseID()
            self.__lessee       = toCopy.getLessee()
            self.__orgName      = toCopy.getOrgName()
            self.__leaseStart   = toCopy.getLeaseStart()
            self.__leaseEnd     = toCopy.getLeaseEnd()
            self.__rent         = toCopy.getRent()
            self.__units        = toCopy.getUnits()

    #LeaseID
    def getLeaseID(self) -> int:
        return self.__leaseID
    def setLeaseID(self, leaseID: int) -> None:
        self.__leaseID = leaseID

    #Lessee
    def getLessee(self) -> str:
        return self.__lessee
    def setLessee(self, lessee: str) -> None:
        self.__lessee = lessee

    #OrgName
    def getOrgName(self) -> str:
        return self.__orgName
    def setOrgName(self, orgName: str) -> None:
        self.__orgName = orgName

    #LeaseStart
    def getLeaseStart(self) -> date:
        return self.__leaseStart
    def setLeaseStart(self, Date: date) -> None:
        self.__leaseStart = Date

    #LeaseEnd
    def getLeaseEnd(self) -> date:
        return self.__leaseEnd
    def setLeaseEnd(self, Date: date) -> None:
        self.__leaseEnd = Date

    #Rent
    def getRent(self) -> int:
        return self.__rent
    def setRent(self, rent: int) -> None:
        self.__rent = rent

    #Unit
    def getUnits(self) -> dict:
        newUnits = {}
        for unitNo, value in self.__units.items():
            (squareFeet, buildingName) = value
            newUnits[unitNo] = (squareFeet, buildingName)
        return newUnits
    def addUnit(self, unitNo: int, unitInfo: tuple) -> None:
        '''
        (squareFeet, buildingName): tuple
        '''
        if(unitNo is None): return
        if(unitNo in self.__units): return
        self.__units[unitNo] = unitInfo
    def removeUnit(self, unitNo: int) -> None:
        if(unitNo not in self.__units): return
        del self.__units[unitNo]

    #Populate
    def populateLease(self, line: tuple) -> None:
        '''
        (Lease.leaseID, lessee, orgName, leaseStart, leaseEnd, rent, 
        squareFeet, buildName, unitNo): tuple
        '''
        self.setLeaseID(line[0])
        self.setLessee(line[1])
        self.setOrgName(line[2])
        self.setLeaseStart(line[3])
        self.setLeaseEnd(line[4])
        self.setRent(line[5])
        unitInfo = (line[6], line[7])
        self.addUnit(line[8], unitInfo)

    #Print
    def print(self, printOptions: tuple = None) -> None:
        if(printOptions == None):
            printOptions = ("id", "lessee", "orgName", "dates", "rent", "units")
        if("id" in printOptions): print(f'{"ID:":30}{self.__leaseID}')
        if("lessee" in printOptions): print(f'{"Lessee:":30}{self.__lessee}')
        if("orgName" in printOptions): print(f'{"Organization:":30}{self.__orgName}')
        if("dates" in printOptions): 
            print(f'{"Dates":30}')
            print(f'{"L->":>5}{"Start Date:":25}{self.__leaseStart}')
            print(f'{"L->":>5}{"End Date:":25}{self.__leaseEnd}')
        if("rent" in printOptions): print(f'{"Rent:":30}{self.__rent}')
        if("units" in printOptions):
            print("Units")
            for key, value in self.__units.items():
                print(f'{"L->":>5}{key:<10}{value[0]:<5}{" sqft":<10}{value[1]}')