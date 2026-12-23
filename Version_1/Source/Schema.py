def command1() -> str:
    return """DROP SCHEMA IF EXISTS `southworks`;"""


def command2() -> str:
    return """CREATE SCHEMA IF NOT EXISTS `southworks`;"""


def command3() -> str:
    return """USE `southworks`;"""


def command4() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Person`;"""


def command5() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Person` (
  personID INT NOT NULL AUTO_INCREMENT,
  firstName VARCHAR(45) NOT NULL,
  lastName VARCHAR(45) NOT NULL,
  street VARCHAR(100) NULL,
  city VARCHAR(50) NULL,
  state VARCHAR(2) NULL,
  zip VARCHAR(10) NULL,
  PRIMARY KEY (personID)
);"""


def command6() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`ContactType`;"""


def command7() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`ContactType` (
  contactTypeID INT NOT NULL AUTO_INCREMENT,
  contactType VARCHAR(45) NOT NULL,
  PRIMARY KEY (contactTypeID)
);"""


def command8() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Person_has_Contact`;"""


def command9() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Person_has_Contact` (
  personID INT NOT NULL,
  contact VARCHAR(100) NOT NULL,
  contactTypeID INT NOT NULL,
  PRIMARY KEY (personID, contact),
  FOREIGN KEY (personID)
    REFERENCES `southworks`.`Person` (personID),
  FOREIGN KEY (contactTypeID)
    REFERENCES `southworks`.`ContactType` (contactTypeID)
);"""


def command10() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`PersonRole`;"""


def command11() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`PersonRole` (
  roleID INT NOT NULL AUTO_INCREMENT,
  role VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (roleID)
);"""


def command12() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Building`;"""


def command13() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Building` (
  buildingID INT NOT NULL AUTO_INCREMENT,
  buildingName VARCHAR(45) NOT NULL,
  street VARCHAR(100) NOT NULL,
  city VARCHAR(50) NOT NULL,
  state VARCHAR(2) NOT NULL,
  zip VARCHAR(10) NOT NULL,
  PRIMARY KEY (buildingID)
);"""


def command14() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`SpaceStatus`;"""


def command15() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`SpaceStatus` (
  statusID INT NOT NULL AUTO_INCREMENT,
  statusName VARCHAR(45) NOT NULL,
  PRIMARY KEY (statusID)
);"""


def command16() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`SpaceType`;"""


def command17() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`SpaceType` (
  spaceTypeID INT NOT NULL AUTO_INCREMENT,
  typeName VARCHAR(45) NOT NULL,
  PRIMARY KEY (spaceTypeID)
);"""


def command18() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`BuildingSpace`;"""


def command19() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`BuildingSpace` (
  buildingID INT NOT NULL,
  unit VARCHAR(5) NOT NULL,
  squareFeet INT NULL,
  statusID INT NOT NULL,
  spaceTypeID INT NOT NULL,
  PRIMARY KEY (buildingID, unit),
  FOREIGN KEY (buildingID)
    REFERENCES `southworks`.`Building` (buildingID),
  FOREIGN KEY (statusID)
    REFERENCES `southworks`.`SpaceStatus` (statusID),
  FOREIGN KEY (spaceTypeID)
    REFERENCES `southworks`.`SpaceType` (spaceTypeID)
);"""


def command20() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Organization`;"""


def command21() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Organization` (
  orgID INT NOT NULL AUTO_INCREMENT,
  orgName VARCHAR(45) NOT NULL,
  street VARCHAR(100) NULL,
  city VARCHAR(50) NULL,
  state VARCHAR(2) NULL,
  zip VARCHAR(10) NULL,
  PRIMARY KEY (orgID)
);"""


def command22() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Lease`;"""


def command23() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Lease` (
  leaseID INT NOT NULL AUTO_INCREMENT,
  leaseStart DATE NOT NULL,
  leaseEnd DATE NOT NULL,
  rent DECIMAL(10,2) NOT NULL,
  orgID INT NULL,
  PRIMARY KEY (leaseID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID)
);"""


def command24() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Contact`;"""


def command25() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Contact` (
  orgID INT NOT NULL,
  contact VARCHAR(100) NOT NULL,
  contactTypeID INT NOT NULL,
  PRIMARY KEY (orgID, contact),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (contactTypeID)
    REFERENCES `southworks`.`ContactType` (contactTypeID)
);"""


def command26() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`OrgType`;"""


def command27() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`OrgType` (
  orgTypeID INT NOT NULL AUTO_INCREMENT,
  orgType VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (orgTypeID)
);"""


def command28() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Designation`;"""


def command29() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Designation` (
  desID INT NOT NULL AUTO_INCREMENT,
  desName VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (desID)
);"""


def command30() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Person_has_Role`;"""


def command31() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Person_has_Role` (
  personID INT NOT NULL,
  roleID INT NOT NULL,
  PRIMARY KEY (personID, roleID),
  FOREIGN KEY (personID)
    REFERENCES `southworks`.`Person` (personID),
  FOREIGN KEY (roleID)
    REFERENCES `southworks`.`PersonRole` (roleID)
);"""


def command32() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`OrganizationRole`;"""


def command33() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`OrganizationRole` (
  roleID INT NOT NULL AUTO_INCREMENT,
  role VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (roleID)
);"""


def command34() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Person`;"""


def command35() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Person` (
  orgID INT NOT NULL,
  personID INT NOT NULL,
  roleID INT NOT NULL,
  PRIMARY KEY (orgID, personID, roleID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (personID)
    REFERENCES `southworks`.`Person` (personID),
  FOREIGN KEY (roleID)
    REFERENCES `southworks`.`OrganizationRole` (roleID)
);"""


def command36() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`LeasedSpace`;"""


def command37() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`LeasedSpace` (
  `leaseID` INT NOT NULL,
  `buildingID` INT NOT NULL,
  `unit` VARCHAR(5) NOT NULL,
  PRIMARY KEY (`leaseID`, `buildingID`, `unit`),
  FOREIGN KEY (`leaseID`)
    REFERENCES `southworks`.`Lease` (`leaseID`),
  FOREIGN KEY (`buildingID` , `unit`)
    REFERENCES `southworks`.`BuildingSpace` (`buildingID` , `unit`)
);"""


def command38() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Person_has_Lease`;"""


def command39() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Person_has_Lease` (
  personID INT NOT NULL,
  leaseID INT NOT NULL,
  PRIMARY KEY (personID, leaseID),
  FOREIGN KEY (personID)
    REFERENCES `southworks`.`Person` (personID),
  FOREIGN KEY (leaseID)
    REFERENCES `southworks`.`Lease` (leaseID)
);"""


def command40() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Type`;"""


def command41() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Type` (
  orgID INT NOT NULL,
  orgTypeID INT NOT NULL,
  PRIMARY KEY (orgID, orgTypeID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (orgTypeID)
    REFERENCES `southworks`.`OrgType` (orgTypeID)
);"""


def command42() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Designation`;"""


def command43() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Designation` (
  orgID INT NOT NULL,
  desID INT NOT NULL,
  PRIMARY KEY (orgID, desID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (desID)
    REFERENCES `southworks`.`Designation` (desID)
);"""


def command44() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`SupplierSpecialty`;"""


def command45() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`SupplierSpecialty` (
  specID INT NOT NULL AUTO_INCREMENT,
  specName VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (specID)
);"""


def command46() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`ContractorSpecialty`;"""


def command47() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`ContractorSpecialty` (
  specID INT NOT NULL AUTO_INCREMENT,
  specName VARCHAR(45) NOT NULL,
  description VARCHAR(45) NULL,
  PRIMARY KEY (specID)
);"""


def command48() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Contractor`;"""


def command49() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Contractor` (
  orgID INT NOT NULL,
  specID INT NOT NULL,
  PRIMARY KEY (orgID, specID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (specID)
    REFERENCES `southworks`.`ContractorSpecialty` (specID)
);"""


def command50() -> str:
    return """DROP TABLE IF EXISTS `southworks`.`Org_has_Supplier`;"""


def command51() -> str:
    return """CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Supplier` (
  orgID INT NOT NULL,
  specID INT NOT NULL,
  PRIMARY KEY (orgID, specID),
  FOREIGN KEY (orgID)
    REFERENCES `southworks`.`Organization` (orgID),
  FOREIGN KEY (specID)
    REFERENCES `southworks`.`SupplierSpecialty` (specID)
);"""

commands = {
    1 : command1,
    2 : command2,
    3 : command3,
    4 : command4,
    5 : command5,
    6 : command6,
    7 : command7,
    8 : command8,
    9 : command9,
    10 : command10,
    11 : command11,
    12 : command12,
    13 : command13,
    14 : command14,
    15 : command15,
    16 : command16,
    17 : command17,
    18 : command18,
    19 : command19,
    20 : command20,
    21 : command21,
    22 : command22,
    23 : command23,
    24 : command24,
    25 : command25,
    26 : command26,
    27 : command27,
    28 : command28,
    29 : command29,
    30 : command30,
    31 : command31,
    32 : command32,
    33 : command33,
    34 : command34,
    35 : command35,
    36 : command36,
    37 : command37,
    38 : command38,
    39 : command39,
    40 : command40,
    41 : command41,
    42 : command42,
    43 : command43,
    44 : command44,
    45 : command45,
    46 : command46,
    47 : command47,
    48 : command48,
    49 : command49,
    50 : command50,
    51 : command51
}
