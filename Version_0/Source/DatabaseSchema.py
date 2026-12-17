
def command1() -> str:
    return "SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;"

def command2() -> str:
    return "SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;"

def command3() -> str:
    return "SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';"

def command4() -> str:
    return "CREATE SCHEMA IF NOT EXISTS `southworks` DEFAULT CHARACTER SET utf8mb4 ;"

def command5() -> str:
    return "USE `southworks` ;"

def command6() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Contact` ;"

def command7() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Contact` (
                `contactID` INT NOT NULL AUTO_INCREMENT,
                `firstName` VARCHAR(45) NOT NULL,
                `lastName` VARCHAR(45) NOT NULL,
                `email` VARCHAR(45) NULL,
                `street` VARCHAR(45) NULL,
                `city` VARCHAR(45) NULL,
                `state` VARCHAR(2) NULL,
                `zip` INT NULL,
                PRIMARY KEY (`contactID`))
            ENGINE = InnoDB;
            """

def command8() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`ContactPhone`;"

def command9() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`ContactPhone` (
                `contactID` INT NOT NULL,
                `phoneType` VARCHAR(45) NULL,
                `phone` VARCHAR(25) NOT NULL,
                PRIMARY KEY (`contactID`, `phone`),
                CONSTRAINT `fk_ContactPhone_Contact`
                FOREIGN KEY (`contactID`)
                REFERENCES `southworks`.`Contact` (`contactID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command10() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`ContactType`;"

def command11() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`ContactType` (
                `contactTypeID` INT NOT NULL AUTO_INCREMENT,
                `contactType` VARCHAR(45) NOT NULL,
                `description` VARCHAR(45) NULL,
                PRIMARY KEY (`contactTypeID`))
            ENGINE = InnoDB;
            """

def command12() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`Building`;"

def command13() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Building` (
                `buildingID` INT NOT NULL AUTO_INCREMENT,
                `buildName` VARCHAR(45) NOT NULL,
                PRIMARY KEY (`buildingID`))
            ENGINE = InnoDB;
            """

def command14() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`BuildingSpace` ;"

def command15() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`BuildingSpace` (
                `spaceID` INT NOT NULL AUTO_INCREMENT,
                `unitNo` INT NOT NULL,
                `squareFeet` INT NULL,
                `buildingID` INT NOT NULL,
                PRIMARY KEY (`spaceID`),
                INDEX `fk_BuildingSpace_Building1_idx` (`buildingID` ASC) VISIBLE,
                CONSTRAINT `fk_BuildingSpace_Building1`
                FOREIGN KEY (`buildingID`)
                REFERENCES `southworks`.`Building` (`buildingID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command16() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`SubcontractorDetails` ;"

def command17() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`SubcontractorDetails` (
                `subDetailsID` INT NOT NULL AUTO_INCREMENT,
                `isSupplier` TINYINT NOT NULL,
                `isContractor` TINYINT NOT NULL,
                PRIMARY KEY (`subDetailsID`))
            ENGINE = InnoDB;
            """

def command18() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Organization` ;"

def command19() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Organization` (
                `orgID` INT NOT NULL AUTO_INCREMENT,
                `orgName` VARCHAR(45) NOT NULL,
                `street` VARCHAR(45) NULL,
                `city` VARCHAR(45) NULL,
                `state` VARCHAR(2) NULL,
                `zip` INT NULL,
                `subDetailsID` INT NULL,
                PRIMARY KEY (`orgID`),
                INDEX `fk_Organization_SubcontractorDetails1_idx` (`subDetailsID` ASC) VISIBLE,
                CONSTRAINT `fk_Organization_SubcontractorDetails1`
                FOREIGN KEY (`subDetailsID`)
                REFERENCES `southworks`.`SubcontractorDetails` (`subDetailsID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command20() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Lease` ;"

def command21() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Lease` (
                `leaseID` INT NOT NULL AUTO_INCREMENT,
                `lessee` VARCHAR(45) NOT NULL,
                `leaseStart` DATE NOT NULL,
                `leaseEnd` DATE NOT NULL,
                `rent` INT NOT NULL,
                `orgID` INT NULL,
                PRIMARY KEY (`leaseID`),
                INDEX `fk_Lease_Organization1_idx` (`orgID` ASC) VISIBLE,
                CONSTRAINT `fk_Lease_Organization1`
                FOREIGN KEY (`orgID`)
                REFERENCES `southworks`.`Organization` (`orgID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command22() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`OrgPhone` ;"

def command23() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`OrgPhone` (
                `orgID` INT NOT NULL,
                `phoneType` VARCHAR(45) NULL,
                `phone` VARCHAR(25) NOT NULL,
                PRIMARY KEY (`orgID`, `phone`),
                CONSTRAINT `fk_OrgPhone_Organization1`
                FOREIGN KEY (`orgID`)
                REFERENCES `southworks`.`Organization` (`orgID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command24() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`OrgType` ;"

def command25() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`OrgType` (
                `orgTypeID` INT NOT NULL AUTO_INCREMENT,
                `orgType` VARCHAR(45) NOT NULL,
                `description` VARCHAR(45) NULL,
                PRIMARY KEY (`orgTypeID`))
            ENGINE = InnoDB;
            """

def command26() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`Specialty` ;"

def command27() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Specialty` (
                `specialtyID` INT NOT NULL AUTO_INCREMENT,
                `specName` VARCHAR(45) NOT NULL,
                PRIMARY KEY (`specialtyID`))
            ENGINE = InnoDB;
            """

def command28() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`Designation` ;"

def command29() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Designation` (
                `designationID` INT NOT NULL AUTO_INCREMENT,
                `desName` VARCHAR(45) NOT NULL,
                PRIMARY KEY (`designationID`))
            ENGINE = InnoDB;
            """

def command30() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Contact_has_Type` ;"

def command31() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Contact_has_Type` (
                `contactID` INT NOT NULL,
                `contactTypeID` INT NOT NULL,
                PRIMARY KEY (`contactID`, `contactTypeID`),
                INDEX `fk_Contact_ContactType_ContactType1_idx` (`contactTypeID` ASC) VISIBLE,
                CONSTRAINT `fk_Contact_ContactType_Contact1`
                FOREIGN KEY (`contactID`)
                REFERENCES `southworks`.`Contact` (`contactID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Contact_ContactType_ContactType1`
                FOREIGN KEY (`contactTypeID`)
                REFERENCES `southworks`.`ContactType` (`contactTypeID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command32() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`Org_has_Contact` ;"

def command33() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Contact` (
                `orgID` INT NOT NULL,
                `contactID` INT NOT NULL,
                PRIMARY KEY (`orgID`, `contactID`),
                INDEX `fk_Organization_has_Contact_Contact1_idx` (`contactID` ASC) VISIBLE,
                INDEX `fk_Organization_has_Contact_Organization1_idx` (`orgID` ASC) VISIBLE,
                CONSTRAINT `fk_Organization_has_Contact_Organization1`
                FOREIGN KEY (`orgID`)
                REFERENCES `southworks`.`Organization` (`orgID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Organization_has_Contact_Contact1`
                FOREIGN KEY (`contactID`)
                REFERENCES `southworks`.`Contact` (`contactID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command34() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`LeasedSpace` ;"

def command35() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`LeasedSpace` (
                `leaseID` INT NOT NULL,
                `spaceID` INT NOT NULL,
                PRIMARY KEY (`leaseID`, `spaceID`),
                INDEX `fk_Lease_has_BuildingSpace_BuildingSpace1_idx` (`spaceID` ASC) VISIBLE,
                INDEX `fk_Lease_has_BuildingSpace_Lease1_idx` (`leaseID` ASC) VISIBLE,
                CONSTRAINT `fk_Lease_has_BuildingSpace_Lease1`
                FOREIGN KEY (`leaseID`)
                REFERENCES `southworks`.`Lease` (`leaseID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Lease_has_BuildingSpace_BuildingSpace1`
                FOREIGN KEY (`spaceID`)
                REFERENCES `southworks`.`BuildingSpace` (`spaceID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command36() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Contact_has_Lease` ;"

def command37() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Contact_has_Lease` (
                `contactID` INT NOT NULL,
                `leaseID` INT NOT NULL,
                PRIMARY KEY (`contactID`, `leaseID`),
                INDEX `fk_Contact_has_Lease_Lease1_idx` (`leaseID` ASC) VISIBLE,
                INDEX `fk_Contact_has_Lease_Contact1_idx` (`contactID` ASC) VISIBLE,
                CONSTRAINT `fk_Contact_has_Lease_Contact1`
                FOREIGN KEY (`contactID`)
                REFERENCES `southworks`.`Contact` (`contactID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Contact_has_Lease_Lease1`
                FOREIGN KEY (`leaseID`)
                REFERENCES `southworks`.`Lease` (`leaseID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command38() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Org_has_Type` ;"

def command39() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Type` (
                `orgID` INT NOT NULL,
                `orgTypeID` INT NOT NULL,
                PRIMARY KEY (`orgID`, `orgTypeID`),
                INDEX `fk_Organization_has_OrganizationType_OrganizationType1_idx` (`orgTypeID` ASC) VISIBLE,
                INDEX `fk_Organization_has_OrganizationType_Organization1_idx` (`orgID` ASC) VISIBLE,
                CONSTRAINT `fk_Organization_has_OrganizationType_Organization1`
                FOREIGN KEY (`orgID`)
                REFERENCES `southworks`.`Organization` (`orgID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Organization_has_OrganizationType_OrganizationType1`
                FOREIGN KEY (`orgTypeID`)
                REFERENCES `southworks`.`OrgType` (`orgTypeID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command40() -> str:
    return  "DROP TABLE IF EXISTS `southworks`.`Sub_has_Specialty` ;"

def command41() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Sub_has_Specialty` (
                `subDetailsID` INT NOT NULL,
                `specialtyID` INT NOT NULL,
                PRIMARY KEY (`subDetailsID`, `specialtyID`),
                INDEX `fk_SubcontractorDetails_has_Specialty_Specialty1_idx` (`specialtyID` ASC) VISIBLE,
                INDEX `fk_SubcontractorDetails_has_Specialty_SubcontractorDetails1_idx` (`subDetailsID` ASC) VISIBLE,
                CONSTRAINT `fk_SubcontractorDetails_has_Specialty_SubcontractorDetails1`
                FOREIGN KEY (`subDetailsID`)
                REFERENCES `southworks`.`SubcontractorDetails` (`subDetailsID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_SubcontractorDetails_has_Specialty_Specialty1`
                FOREIGN KEY (`specialtyID`)
                REFERENCES `southworks`.`Specialty` (`specialtyID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command42() -> str:
    return "DROP TABLE IF EXISTS `southworks`.`Org_has_Designation` ;"

def command43() -> str:
    return  """
            CREATE TABLE IF NOT EXISTS `southworks`.`Org_has_Designation` (
                `designationID` INT NOT NULL,
                `orgID` INT NOT NULL,
                PRIMARY KEY (`designationID`, `orgID`),
                INDEX `fk_Designation_has_Organization_Organization1_idx` (`orgID` ASC) VISIBLE,
                INDEX `fk_Designation_has_Organization_Designation1_idx` (`designationID` ASC) VISIBLE,
                CONSTRAINT `fk_Designation_has_Organization_Designation1`
                FOREIGN KEY (`designationID`)
                REFERENCES `southworks`.`Designation` (`designationID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION,
                CONSTRAINT `fk_Designation_has_Organization_Organization1`
                FOREIGN KEY (`orgID`)
                REFERENCES `southworks`.`Organization` (`orgID`)
                ON DELETE NO ACTION
                ON UPDATE NO ACTION)
            ENGINE = InnoDB;
            """

def command44() -> str:
    return  "SET SQL_MODE=@OLD_SQL_MODE;"

def command45() -> str:
    return  "SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;"

def command46() -> str:
    return  "SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;"

commands = {
    1: command1,
    2: command2,
    3: command3,
    4: command4,
    5: command5,
    6: command6,
    7: command7,
    8: command8,
    9: command9,
    10: command10,
    11: command11,
    12: command12,
    13: command13,
    14: command14,
    15: command15,
    16: command16,
    17: command17,
    18: command18,
    19: command19,
    20: command20,
    21: command21,
    22: command22,
    23: command23,
    24: command24,
    25: command25,
    26: command26,
    27: command27,
    28: command28,
    29: command29,
    30: command30,
    31: command31,
    32: command32,
    33: command33,
    34: command34,
    35: command35,
    36: command36,
    37: command37,
    38: command38,
    39: command39,
    40: command40,
    41: command41,
    42: command42,
    43: command43,
    44: command44,
    45: command45,
    46: command46
}