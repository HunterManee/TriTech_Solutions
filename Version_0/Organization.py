
class Organization:

    #Fun Fact No overloading constructors
    def __init__(self, toCopy = None ):
        # Private instance variables
        self.__orgID                    = 0
        self.__name                     = ""
        self.__orgTypes                 = {}    #{orgType, orgTypeID}: dict
        self.__phone                    = {}    #{phoneNumber, phoneType}: dict
        self.__designations             = {}    #{desName, designationID}: dict
        self.__street                   = ""
        self.__city                     = ""
        self.__state                    = ""
        self.__zip                      = ""
        self.__contractorSpecialties    = {}    #{specName, specID}: dict
        self.__supplierSpecialties      = {}    #{specName, specID}: dict

        # Copy constructor functionality
        if toCopy is not None:
            self.__orgID = toCopy.getOrgID()
            self.__name = toCopy.getName()
            self.__orgTypes = toCopy.getOrgTypes()
            self.__phone = toCopy.getPhoneNumbers()
            self.__designations = toCopy.getDesignations()
            self.__street = toCopy.getStreet()
            self.__city = toCopy.getCity()
            self.__state = toCopy.getState()
            self.__zip = toCopy.getZipCode()
            self.__contractorSpecialties = toCopy.getContractorSpecialties()
            self.__supplierSpecialties = toCopy.getSupplierSpecialties()

    #OrgID
    def getOrgID(self) -> int:
        return self.__orgID
    def setOrgID(self, orgID : int) -> None:
        self.__orgID = orgID

    #Name
    def getName(self) -> str:
        return self.__name
    def setName(self, name: str) -> None:
        self.__name = name

    #OrgType
    def getOrgTypes(self) -> dict:
        newOrgTypes = {}
        for key, value in self.__orgTypes.items():
            newOrgTypes[key] = value
        return newOrgTypes
    def addOrgType(self, orgType: str, orgTypeID: int) -> None:
        if(orgType in self.__orgTypes): return
        self.__orgTypes[orgType] = orgTypeID
    def removeOrgType(self, orgType: str) -> None:
        if(orgType not in self.__orgTypes): return
        del self.__orgTypes[orgType]

    #Phone Information
    def getPhoneNumbers(self) -> dict:
        newPhoneNumber = {}
        for key, value in self.__phone.items():
            newPhoneNumber[key] = value
        return newPhoneNumber
    def addPhoneNumber(self, phoneNumber:str, phoneType:str = None) -> None:
        if(phoneType is None): phoneType = ""
        self.__phone[phoneNumber] = phoneType
    def removePhoneNumber(self, phoneNumber) -> None:
        if(phoneNumber not in self.__phone): return
        self.__phone.pop(phoneNumber)

    #Designations
    def getDesignations(self) -> dict:
        newDesignation = {}
        for key, value in self.__designations.items():
            newDesignation[key] = value
        return newDesignation
    def addDesignation(self, desName: str, designationID: id) -> None:
        if(desName is None): return
        if(desName in self.__designations): return
        self.__designations[desName] = designationID
    def removeDesignation(self, desName: str) -> None:
        if(desName not in self.__designations): return
        del self.__designations[desName]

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

    #Contractor Specialty
    def isContractor(self) -> int:
        return int(len(self.__contractorSpecialties) > 0)
    def getContractorSpecialties(self) -> dict:
        newSpecialties = {}
        for key, value in self.__contractorSpecialties.items():
            newSpecialties[key] = value
        return newSpecialties
    def addContractorSpecialty(self, specName: str, specID: int) -> None:
        if(specName is None): return
        if(specName in self.__contractorSpecialties): return
        self.__contractorSpecialties[specName] = specID
    def removeContractorSpecialty(self, specName: str) -> None:
        if(specName not in self.__contractorSpecialties): return
        del self.__contractorSpecialties[specName]

    #Supplier Specialty
    def isSupplier(self) -> int:
        return int(len(self.__supplierSpecialties) > 0)
    def getSupplierSpecialties(self) -> dict:
        newSpecialties = {}
        for key, value in self.__supplierSpecialties.items():
            newSpecialties[key] = value
        return newSpecialties
    def addSupplierSpecialty(self, specName:str, specID: int) -> None:
        if(specName is None): return
        if(specName in self.__supplierSpecialties): return
        self.__supplierSpecialties[specName] = specID
    def removeSupplierSpecialty(self, specName:str) -> None:
        if(specName not in self.__supplierSpecialties): return
        del self.__supplierSpecialties[specName]

    #Populate
    def populateOrganization(self, line: tuple) -> None:
        '''
        Expected input tuple:\n
        (Organization.orgId, orgName, phone, phoneType, orgType, OrgType.orgTypeID,\n
         desName, Designation.designationID, street, city, state, zip, specName, Specialty.specialtyID)
        '''
        self.setOrgID(line[0])
        self.setName(line[1])
        self.addPhoneNumber(line[2], line[3])
        self.addOrgType(line[4], line[5])
        self.addDesignation(line[6], line[7])
        self.setStreet(line[8])
        self.setCity(line[9])
        self.setState(line[10])
        self.setZipCode(line[11])

        specialtyID = line[13]
        if(specialtyID == None): return
        if(specialtyID < 23): 
            self.addContractorSpecialty(line[12], line[13])
        else:
            self.addSupplierSpecialty(line[12], line[13])

    #Process
    def processOrganization(self) -> tuple:
        '''
        Expected input typle:
        (orgID, orgName, street, city, state, zip)
        '''
        orgID = self.__orgID
        orgName = self.__name
        street = self.__street
        if(street == ""): street = None
        city = self.__city
        if(city == ""): city = None
        state = self.__state
        if(state == ""): state = None
        zip = self.__zip
        if(zip == ""): zip = None
        return(orgID, orgName, street, city, state, zip)

    def processOrg_has_Type(self, index = 0) -> tuple:
        '''
        (orgID, orgTypeID): tuple\n
        '''
        if(index >= len(self.__orgTypes)): return None
        orgID = self.__orgID
        orgTypeID = list(self.__orgTypes.values())[index]
        return (orgID, orgTypeID)

    def precessOrgPhone(self, index = 0) -> tuple:
        '''
        (orgID, phoneType, phone): tuple\n
        '''
        if(index >= len(self.__phone)): return None
        orgID = self.__orgID
        (phoneNumber, phoneType) = list(self.__phone.items())[index]
        if(phoneType == ""): phoneType = None
        return (orgID, phoneType, phoneNumber)   

    def processOrg_has_Designation(self, index = 0) -> tuple:
        '''
        (designationID, orgID): tuple\n
        '''
        if(index >= len(self.__designations)): return None
        orgID = self.__orgID
        designationID = list(self.__designations.values())[index]
        return (designationID, orgID)

    def processOrgSpecialty(self, index = 0) -> tuple:
        '''
        (orgID, isContractor, isSupplier, specialtyID): tuple\n
        '''
        orgID = self.__orgID
        isContractor = self.isContractor()
        isSupplier = self.isSupplier()
        specialtyList = list(self.__contractorSpecialties.values()) + list(self.__supplierSpecialties.values())
        if(index >= len(specialtyList)): return 0
        specialtyID = specialtyList[index]
        return (orgID, isContractor, isSupplier, specialtyID)
        
            
    #Validation
    def isValid(self) -> bool:
        return (self.__name != "" and len(self.__orgTypes) > 0 and
                len(self.__phone) > 0)

    #Print
    def print(self, printOptions:tuple = None) -> None:
        if(printOptions is None): 
            printOptions = ("id", "orgName", "orgType", "phone", 
                            "designation", "location", "specialties")

        if("id" in printOptions):print(f'{"ID:":30}{self.__orgID}')
        if("orgName" in printOptions): print(f'{"Organization: ":30}{self.__name}')
        if("orgType" in printOptions):
            print("Organization Type")
            for orgType in self.__orgTypes:
                print(f'{"  L->":30}{orgType}')
        if("phone" in printOptions):
            print("Phone")
            for key, value in self.__phone.items():
                print(f'{"L->":>5}{value:25}{key}')
        if("designation" in printOptions):
            print("Designation")
            for designation in self.__designations:
                print(f'{"  L->":30}{designation}')
        if("location" in printOptions):
            print("Location")
            print(f'{"L->":>5}{"Street:":25}{self.__street}')
            print(f'{"L->":>5}{"City:":25}{self.__city}')
            print(f'{"L->":>5}{"State:":25}{self.__state}')
            print(f'{"L->":>5}{"Zip Code:":25}{self.__zip}')
        if("contractor" in printOptions or "specialties" in printOptions):
            print("Contractor Specialties")
            for specialty in self.__contractorSpecialties:
                print(f'{"  L->":30}{specialty}')
        if("supplier" in printOptions or "specialties" in printOptions):
            print("Supplier Specialties")
            for specialty in self.__supplierSpecialties:
                print(f'{"  L->":30}{specialty}')

            