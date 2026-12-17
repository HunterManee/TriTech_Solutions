def command1() -> str:
    return "SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;"

def command2() -> str:
    return "SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;"

def command3() -> str:
    return "SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';"

def command4() -> str:
    return "USE `southworks`;"

def command5() -> str:
    return  "START TRANSACTION;"

def command6() -> str:
    return  """
            INSERT INTO `Building` (`buildingID`, `buildName`) VALUES
                (1, 'Foundry Hall'),
                (2, 'Mill House'),
                (3, 'Boiler Works'),
                (4, 'Switch House'),
                (5, 'Pump House'),
                (6, 'Timber Shop'),
                (7, 'Paint Shop'),
                (8, 'Carriage Barn'),
                (9, 'Rail Office'),
                (10, 'Pattern House'),
                (11, 'Gatehouse'),
                (12, 'West Annex');
            """

def command7() -> str:
    return  """
            INSERT INTO `BuildingSpace` (`spaceID`, `unitNo`, `squareFeet`, `buildingID`) VALUES
                (1, 101, 1600, 1),
                (2, 102, 550, 1),
                (3, 101, 1250, 2),
                (4, 102, 1000, 2),
                (5, 101, 3200, 3),
                (6, 101, 1900, 4),
                (7, 101, 2400, 5),
                (8, 101, 2800, 6),
                (9, 101, 900, 7),
                (10, 101, 3600, 8),
                (11, 101, 700, 9),
                (12, 101, 480, 10),
                (13, 101, 600, 11),
                (14, 101, 2100, 12);
            """

def command8() -> str:
    return  """
            INSERT INTO `Contact`
                (`contactID`, `firstName`, `lastName`, `email`, `street`, `city`, `state`, `zip`) VALUES
                (1, 'Maya', 'Ellison', 'maya.ellison@example.com', '18 Lantern Walk', 'Ithaca', 'NY', 14850),
                (2, 'Leo', 'Morales', 'leo.morales@example.com', '72 Clover Trace', 'Dryden', 'NY', 13053),
                (3, 'Priya', 'Shah', 'priya.shah@example.com', '26 Foxfern Lane', 'Lansing', 'NY', 14882),
                (4, 'Jonah', 'Bell', 'jonah.bell@example.com', '84 Red Maple Way', 'Newfield', 'NY', 14867),
                (5, 'Elena', 'Rivera', 'elena.rivera@example.com', '31 Copper Beech Court', 'Ithaca', 'NY', 14850),
                (6, 'Marcus', 'Chen', 'marcus.chen@example.com', '46 Quarry Finch Drive', 'Groton', 'NY', 13073),
                (7, 'Nora', 'Watkins', 'nora.watkins@example.com', '51 Clover Ridge Lane', 'Trumansburg', 'NY', 14886),
                (8, 'Amir', 'Patel', 'amir.patel@example.com', '24 Alder Wren Lane', 'Brooktondale', 'NY', 14817),
                (9, 'Sofia', 'Dawson', 'sofia.dawson@example.com', '65 Hawthorn Path', 'Danby', 'NY', 14850),
                (10, 'Caleb', 'Nguyen', 'caleb.nguyen@example.com', '19 Finch Hollow Court', 'Ithaca', 'NY', 14850),
                (11, 'Tessa', 'Reed', 'tessa.reed@example.com', '43 Cedar Knoll Way', 'Lansing', 'NY', 14882),
                (12, 'Owen', 'Brooks', 'owen.brooks@example.com', '55 Spruce Bend', 'Ithaca', 'NY', 14850),
                (13, 'Imani', 'Hayes', 'imani.hayes@example.com', '28 Meadow Finch Drive', 'Freeville', 'NY', 13068),
                (14, 'Grace', 'Kim', NULL, '37 Laurel Mews', 'Ithaca', 'NY', 14850);
            """

def command9() -> str:
    return  """
            INSERT INTO `ContactPhone` (`contactID`, `phoneType`, `phone`) VALUES
            (1, 'Office', '607-555-6694'),
            (1, 'Home', '607-555-0230'),
            (2, 'Office', '607-555-6481'),
            (2, 'Home', '607-555-8217'),
            (3, 'Office', '607-555-3408'),
            (4, 'Home', '607-555-4734'),
            (5, 'Mobile', '607-555-7937'),
            (6, 'Mobile', '607-555-5460'),
            (7, 'Office', '607-555-7106'),
            (7, 'Home', '607-555-1391'),
            (8, 'Mobile', '607-555-4745'),
            (8, 'Office', '607-555-9225'),
            (9, 'Home', '607-555-6716'),
            (10, 'Mobile', '607-555-7998'),
            (11, 'Home', '607-555-9510'),
            (12, 'Mobile', '607-555-0690'),
            (13, 'Office', '607-555-8798'),
            (13, 'Home', '607-555-8204'),
            (14, 'Home', '607-555-2401'),
            (14, 'Office', '607-555-3390');
            """

def command10() -> str:
    return  """
            INSERT INTO `ContactType` (`contactTypeID`, `contactType`, `description`) VALUES
                (1, 'Owner', 'Business owner or managing partner'),
                (2, 'Lease Signatory', 'Authorized to sign lease documents'),
                (3, 'Billing', 'Handles invoices and payments'),
                (4, 'Operations', 'Coordinates day-to-day operations'),
                (5, 'Dispatch', 'Schedules field service calls'),
                (6, 'Project Manager', 'Coordinates construction projects'),
                (7, 'Shop Manager', 'Oversees workshop operations'),
                (8, 'Site Supervisor', 'Supervises work on site'),
                (9, 'Sales', 'Handles quotes and customer orders'),
                (10, 'Purchasing', 'Orders materials and equipment'),
                (11, 'Safety', 'Coordinates workplace safety'),
                (12, 'Individual Tenant', 'Leases space in a personal capacity');
            """

def command11() -> str:
    return  """
            INSERT INTO `Contact_has_Type` (`contactID`, `contactTypeID`) VALUES
                (1, 1), (1, 2), (2, 2), (2, 4), (3, 2), (4, 1), (5, 5), (6, 6),
                (7, 7), (8, 8), (9, 3), (10, 9), (11, 11), (12, 12), (13, 10), (14, 3);
            """

def command12() -> str:
    return  """
            INSERT INTO `SubcontractorDetails`
                (`subDetailsID`, `isSupplier`, `isContractor`) VALUES
                (1, 1, 1),
                (2, 0, 1),
                (3, 1, 1),
                (4, 1, 1),
                (5, 0, 1),
                (6, 1, 0),
                (7, 1, 0),
                (8, 0, 1),
                (9, 1, 0);
            """

def command13() -> str:
    return  """
            INSERT INTO `Organization`
            (`orgID`, `orgName`, `street`, `city`, `state`, `zip`, `subDetailsID`) VALUES
                (1, 'Hemlock Draft Architecture', '100 Southworks Way', 'Ithaca', 'NY', 14850, NULL),
                (2, 'Stonecrop Coffee Roasters', '120 Southworks Way', 'Ithaca', 'NY', 14850, NULL),
                (3, 'Fernbridge Physical Therapy', '120 Southworks Way', 'Ithaca', 'NY', 14850, NULL),
                (4, 'Copperleaf Fabrication', '130 Southworks Way', 'Ithaca', 'NY', 14850, 1),
                (5, 'Lantern Ridge Electric', '140 Southworks Way', 'Ithaca', 'NY', 14850, 2),
                (6, 'Cedar Run Mechanical', '150 Southworks Way', 'Ithaca', 'NY', 14850, 3),
                (7, 'Juniper Bench Millwork', '160 Southworks Way', 'Ithaca', 'NY', 14850, 4),
                (8, 'Slate Creek Painting', '170 Southworks Way', 'Ithaca', 'NY', 14850, 5),
                (9, 'Aldercommand Janitorial Supply', '180 Southworks Way', 'Ithaca', 'NY', 14850, 6),
                (10, 'Fox Hollow Building Materials', '62 Sawmill Spur', 'Ithaca', 'NY', 14850, 7),
                (11, 'Clear Wren Fire Protection', '41 Serviceberry Drive', 'Lansing', 'NY', 14882, 8),
                (12, 'Meadow Finch Landscape Supply', '89 Spruce Yard Road', 'Freeville', 'NY', 13068, 9);
            """

def command14() -> str:
    return  """
            INSERT INTO `Org_has_Contact` (`orgID`, `contactID`) VALUES
                (1, 1), (1, 14), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
                (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 13);                       
            """

def command15() -> str:
    return  """
            INSERT INTO `OrgPhone` (`orgID`, `phoneType`, `phone`) VALUES
                (1, 'Main', '607-555-3817'),
                (2, 'Main', '607-555-7450'),
                (3, 'Main', '607-555-6586'),
                (4, 'Main', '607-555-3581'),
                (5, 'Main', '607-555-0395'),
                (5, 'Dispatch', '607-555-9576'),
                (5, 'Sales', '607-555-1260'),
                (6, 'Main', '607-555-2984'),
                (6, 'Billing', '607-555-0313'),
                (7, 'Main', '607-555-1696'),
                (7, 'Billing', '607-555-0109'),
                (8, 'Main', '315-555-2668'),
                (8, 'Billing', '315-555-6195'),
                (8, 'Sales', '315-555-9766'),
                (9, 'Main', '607-555-7185'),
                (9, 'Sales', '607-555-5005'),
                (10, 'Main', '607-555-9636'),
                (10, 'Billing', '607-555-9830'),
                (11, 'Main', '315-555-2104'),
                (11, 'Dispatch', '315-555-4302'),
                (12, 'Main', '315-555-6985'),
                (12, 'Billing', '315-555-5676');
            """

def command16() -> str:
    return  """
            INSERT INTO `OrgType` (`orgTypeID`, `orgType`, `description`) VALUES
                (1, 'Architecture Firm', 'Building design and planning'),
                (2, 'Food Producer', 'Prepares or processes food products'),
                (3, 'Healthcare Practice', 'Provides outpatient healthcare'),
                (4, 'Manufacturer', 'Fabricates products in a workshop'),
                (5, 'Trade Contractor', 'Performs specialty work on site'),
                (6, 'Wholesaler', 'Sells products to businesses in bulk'),
                (7, 'Retailer', 'Sells products directly to consumers'),
                (8, 'Engineering Firm', 'Provides technical design services'),
                (9, 'Property Manager', 'Manages commercial properties'),
                (10, 'Nonprofit', 'Operates for a charitable purpose'),
                (11, 'Public Agency', 'Provides public services'),
                (12, 'Logistics Provider', 'Provides freight or storage services');
            """

def command17() -> str:
    return  """
            INSERT INTO `Org_has_Type` (`orgID`, `orgTypeID`) VALUES
                (1, 1), (2, 2), (2, 7), (3, 3), (4, 4), (4, 5), (5, 5),
                (6, 5), (7, 4), (7, 5), (8, 5), (9, 6), (10, 6), (11, 5), (12, 6);
            """

def command18() -> str:
    return  """
            INSERT INTO `Specialty` (`specialtyID`, `specName`) VALUES
                (1, 'Roofing'),
                (2, 'Electrical'),
                (3, 'Plumbing'),
                (4, 'HVAC'),
                (5, 'Carpentry'),
                (6, 'Masonry'),
                (7, 'Concrete'),
                (8, 'Excavation'),
                (9, 'Painting'),
                (10, 'Drywall'),
                (11, 'Flooring'),
                (12, 'Window Installation'),
                (13, 'Glazing'),
                (14, 'Fire Protection'),
                (15, 'Landscaping'),
                (16, 'Demolition'),
                (17, 'Environmental Remediation'),
                (18, 'Structural Steel'),
                (19, 'Insulation'),
                (20, 'Elevator Service'),
                (21, 'Paving'),
                (22, 'Surveying'),
                (23, 'Lumber and Sheet Goods'),
                (24, 'Building Materials Supply'),
                (25, 'Electrical Supply'),
                (26, 'Plumbing Supply'),
                (27, 'Concrete Supply'),
                (28, 'Roofing Supply');
            """

def command19() -> str:
    return  """
            INSERT INTO `Sub_has_Specialty` (`subDetailsID`, `specialtyID`) VALUES
                (1, 1), (2, 2), (2, 11), (3, 3), (3, 4), (4, 5), (4, 12),
                (5, 6), (6, 7), (7, 8), (8, 9), (9, 10);
            """

def command20() -> str:
    return  """
            INSERT INTO `Designation` (`designationID`, `desName`) VALUES
                (1, 'Preferred Design Partner'),
                (2, 'Approved Vendor'),
                (3, 'Emergency Callout Vendor'),
                (4, 'Insurance on File'),
                (5, 'Lease Renewal Pending'),
                (6, 'Seasonal Vendor'),
                (7, 'Local Delivery Available'),
                (8, 'Insurance Review Pending'),
                (9, 'Preferred Vendor'),
                (10, 'Weekend Service Available'),
                (11, 'New Tenant Orientation Complete'),
                (12, 'Move-In Scheduled');
            """

def command21() -> str:
    return  """
            INSERT INTO `Org_has_Designation` (`designationID`, `orgID`) VALUES
                (1, 1), (2, 5), (2, 10), (3, 5), (4, 4), (4, 5), (5, 3),
                (6, 12), (7, 10), (8, 11), (9, 5), (10, 6), (11, 8), (12, 2);
            """

def command22() -> str:
    return  """
            INSERT INTO `Lease` (`leaseID`, `lessee`, `leaseStart`, `leaseEnd`, `rent`, `orgID`) VALUES
                (1, 'Hemlock Draft Architecture', '2024-10-01', '2026-09-30', 2100, 1),
                (2, 'Hemlock Draft Architecture', '2026-10-01', '2028-09-30', 2950, 1),
                (3, 'Stonecrop Coffee Roasters', '2025-02-01', '2028-01-31', 1875, 2),
                (4, 'Fernbridge Physical Therapy', '2024-01-01', '2026-12-31', 1700, 3),
                (5, 'Copperleaf Fabrication', '2025-06-01', '2028-05-31', 3250, 4),
                (6, 'Lantern Ridge Electric', '2026-03-01', '2028-02-29', 2050, 5),
                (7, 'Cedar Run Mechanical', '2026-05-01', '2029-04-30', 2550, 6),
                (8, 'Juniper Bench Millwork', '2025-08-01', '2028-07-31', 2825, 7),
                (9, 'Slate Creek Painting', '2026-07-01', '2027-06-30', 1100, 8),
                (10, 'Aldercommand Janitorial Supply', '2025-11-01', '2028-10-31', 3400, 9),
                (11, 'Stonecrop Coffee Roasters', '2027-02-01', '2028-01-31', 850, 2),
                (12, 'Owen Brooks', '2026-09-01', '2027-08-31', 620, NULL);
            """

def command23() -> str:
    return  """
            INSERT INTO `LeasedSpace` (`leaseID`, `spaceID`) VALUES
                (1, 1), (2, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
                (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12);
            """

def command24() -> str:
    return  """
            INSERT INTO `Contact_has_Lease` (`contactID`, `leaseID`) VALUES
                (1, 1), (1, 2), (14, 2), (2, 3), (3, 4), (4, 5), (5, 6),
                (6, 7), (7, 8), (8, 9), (9, 10), (2, 11), (12, 12);
            """

def command25() -> str:    
    return "COMMIT;"

def command26() -> str:
    return  "SET SQL_MODE=@OLD_SQL_MODE;"

def command27() -> str:
    return  "SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;"

def command28() -> str:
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
    28: command28
}