
class Building:
    def __init__(self, toCopy = None):
        # Person Table
        self.__buildingID:      int         = None
        self.__buildingName:    tuple       = ()    #(firstName: str, lastName: str)
        self.__location:        tuple       = ()    #(street: str, city: str, state: str, zip: str)

        self.__unit:            list[tuple] = []    #[(spaceID: int, unit: str, squareFeet: int)]   * BuildingSpace



        # Copy constructor functionality
        if toCopy is not None:
            self.__buildingID       = toCopy.getPersonID()
            self.__buildingName     = toCopy.getFullName()
            self.__location         = toCopy.getLocation()
            
            self.__unit             = toCopy.getUnit()


# BUILDING ID
    def getBuildingID(self) -> int:
        return self.__buildingID
    def setBuildingID(self, buildingID: int) -> None:
        self.__buildingID = buildingID

# BUILDING NAME
    def getBuildingName(self) -> str:
        return self.__buildingName
    def setBuildingName(self, buildingName: str) -> None:
        self.__buildingName = buildingName

# LOCATION
    def getLocation(self) -> tuple:
        return self.__location
    def setLocation(self, location: tuple) -> None:
        self.__location = location

# UNIT
    def getUnit(self) -> list[tuple]:
        ''' return => [(spaceID: int, unit: str, squareFeet: int)] '''
        newList = []
        for data in self.__unit:
            newList.append(data)
        return newList
    def addUnit(self, data: tuple) -> None:
        ''' data => (spaceID: int, unit: str, squareFeet: int) '''
        self.__unit.append(data)
    def removeUnit(self, data: tuple) -> None:
        ''' data => (spaceID: int, unit: str, squareFeet: int) '''
        self.__unit.remove(data)   

# POPULATE
    def populateBuilding(self, data: tuple) -> None:
        ''' data => (BuildingName: str
                     street: str, city: str, state: str, zip: str)''' 
        (buildingName, street, city, state, zip) = data
        self.setBuildingName(buildingName)
        location = (street, city, state, zip)
        self.setLocation(location)

    def populateUnit(self, data: tuple) -> None:
        ''' data => (spaceID: int, unit: str, squareFeet: int) '''
        self.__unit.append(data)

# PROCESS

# VALIDATE