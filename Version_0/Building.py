from Lease import Lease

class Building:
    #Fun Fact No overloading constructors
    def __init__(self, toCopy=None):
        # Private instance variables
        self.__buildingID       = 0
        self.__buildingName     = ""
        self.__units            = {}    #{unitNo, (squareFeet, spaceID)}: dict

        # Copy constructor functionality
        if toCopy is not None:
            self.__buildingID = toCopy.getBuildingID()
            self.__buildingName = toCopy.getBuildingName()
            self.__units = toCopy.getUnits()

    #Bulding ID
    def getBuildingID(self) -> int:
        return self.__buildingID
    def setBuildingID(self, buildingID: int) -> None:
        self.__buildingID = buildingID

    #Building Name
    def getBuildingName(self) -> str:
        return self.__buildingName
    def setBuildingName(self, buildingName: str) -> None:
        self.__buildingName = buildingName

    #Unit
    def getUnits(self) -> dict:
        newUnit = {}
        for key, value in self.__units.items():
            (squareFeet, spaceID) = value
            newUnit[key] = (squareFeet, spaceID)
        return newUnit
    def addUnit(self, unitNo:int, unitInfo: tuple) -> None:
        '''
        (squareFeet, unitID): tuple
        '''
        if(unitNo is None): return
        if(unitNo in self.__units): return
        self.__units[unitNo] = unitInfo
    def removeUnit(self, unitNo: int) -> None:
        if(unitNo not in self.__units): return
        del self.__units[unitNo]

    #Populate
    def populateBuilding(self, line: tuple) -> None:
        '''
        Expected input typle:
        (buildingID, buildName, squareFeet, spaceID, unitNo)
        '''
        self.setBuildingID(line[0])
        self.setBuildingName(line[1])
        unitInfo = (line[2], line[3])
        self.addUnit(line[4], unitInfo)

    #Print
    def print(self, printOptions: tuple = None) -> None:
        if(printOptions == None):
            printOptions = ("id", "building", "squareFeet", "units")
        if("id" in printOptions): print(f'{"ID:":30}{self.__buildingID}')
        if("building" in printOptions): print(f'{"Building:":30}{self.__buildingName}')
        if("units" in printOptions):
            print("Units")
            for key, value in self.__units.items():
                print(f'{"L->":>5}{key:<25}{value[0]:<5}{" sqft"}')


    