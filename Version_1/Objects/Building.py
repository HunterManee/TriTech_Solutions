
class Building:
    def __init__(self, toCopy = None):
        # Building Table
        self.__buildingID:      int         = None
        self.__buildingName:    tuple       = ()    #(firstName: str, lastName: str)
        self.__location:        tuple       = ()    #(street: str, city: str, state: str, zip: str)

        # Intersection Table
        self.__unit:            list[tuple] = []    #[(unit: str, squareFeet: int, spaceTypeID: int, statusID: int)]   * BuildingSpace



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
        
# UNIT
    def getUnit(self) -> list[tuple]:
        ''' return => [(unit: str, squareFeet: int, spaceTypeID: int, statusID: int)] '''
        newList = []
        for data in self.__unit:
            newList.append(data)
        return newList
    def addUnit(self, data: tuple) -> None:
        ''' data => (unit: str, squareFeet: int, spaceTypeID: int, statusID: int) '''
        self.__unit.append(data)
    def removeUnit(self, data: tuple) -> None:
        ''' data => (unit: str, squareFeet: int, spaceTypeID: int, statusID: int) '''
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
        ''' data => (unit: str, squareFeet: int, spaceTypeID: int, statusID: int) '''
        self.__unit.append(data)

# PROCESS

# VALIDATE