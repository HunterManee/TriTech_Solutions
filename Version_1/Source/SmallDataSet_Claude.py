def command1():
    return """INSERT INTO `southworks`.`Person` (firstName, lastName, street, city, state, zip)
VALUES
  ('Maria', 'Alvarez', '12 Mill St', 'Fall River', 'MA', '02720'),
  ('James', 'Chen', '48 Elm Ave', 'Providence', 'RI', '02903'),
  ('Priya', 'Patel', '7 Harbor Rd', 'Newport', 'RI', '02840'),
  ('Tom', 'Becker', '230 Main St', 'Taunton', 'MA', '02780'),
  ('Linda', 'Okafor', '91 Oak Ln', 'Warwick', 'RI', '02886'),
  ('Marcus', 'Reed', '5 Pine Ct', 'Boston', 'MA', '02108'),
  ('Sofia', 'Rossi', '66 River Dr', 'Fall River', 'MA', '02721'),
  ('Daniel', 'Kim', '18 Cedar St', 'Somerset', 'MA', NULL);"""


def command2():
    return """INSERT INTO `southworks`.`ContactType` (contactType)
VALUES
  ('Phone'),
  ('Email'),
  ('Fax');"""


def command3():
    return """INSERT INTO `southworks`.`Person_has_Contact` (personID, contact, contactTypeID)
VALUES
  (1, '508-555-0101', 1),
  (1, 'maria.alvarez@example.com', 2),
  (2, '401-555-0102', 1),
  (2, 'james.chen@example.com', 2),
  (3, '401-555-0103', 1),
  (4, '508-555-0104', 1),
  (5, 'linda.okafor@example.com', 2),
  (6, '617-555-0105', 1),
  (7, 'sofia.rossi@example.com', 2),
  (8, '508-555-0106', 1);"""


def command4():
    return """INSERT INTO `southworks`.`PersonRole` (role, description)
VALUES
  ('Property Manager', 'Manages the buildings'),
  ('Tenant Contact', 'Represents a tenant'),
  ('Maintenance', 'Repairs and upkeep'),
  ('Accountant', 'Rent and billing');"""


def command5():
    return """INSERT INTO `southworks`.`Building` (buildingName, street, city, state, zip)
VALUES
  ('Main Hall', '100 South Main St', 'Fall River', 'MA', '02721'),
  ('Foundry Annex', '45 Foundry St', 'Fall River', 'MA', '02720'),
  ('Riverside Warehouse', '8 Water St', 'Fall River', 'MA', '02721');"""


def command6():
    return """INSERT INTO `southworks`.`SpaceStatus` (status)
VALUES
  ('Available'),
  ('Leased'),
  ('Under Maintenance');"""


def command7():
    return """INSERT INTO `southworks`.`SpaceType` (typeName)
VALUES
  ('Office'),
  ('Retail'),
  ('Warehouse');"""


def command8():
    return """INSERT INTO `southworks`.`BuildingSpace` (buildingID, unit, squareFeet, statusID, spaceTypeID)
VALUES
  (1, '101', 1200, 2, 2),
  (1, '102', 800, 2, 2),
  (1, '201', 1500, 1, 1),
  (2, 'A', 2000, 1, 1),
  (2, 'B', 950, 1, 1),
  (3, '1', 3000, 2, 3),
  (3, '2', 2200, 1, 3),
  (3, '3', NULL, 3, 3);"""


def command9():
    return """INSERT INTO `southworks`.`Organization` (orgName, street, city, state, zip)
VALUES
  ('Harbor Coffee Co.', '101 Water St', 'Fall River', 'MA', '02720'),
  ('Bright Dental Group', '22 Park Ave', 'Providence', 'RI', '02903'),
  ('Ironwood Architects', '300 Summer St', 'Boston', 'MA', '02210'),
  ('Delta Electric LLC', '14 Industrial Way', 'Taunton', 'MA', '02780'),
  ('Northside Plumbing', '73 Bay Rd', 'Warwick', 'RI', '02886'),
  ('Metro Office Supply', '500 Commerce Blvd', 'Providence', 'RI', '02905'),
  ('Greenline Cleaning Supply', '9 Depot St', 'Somerset', 'MA', '02726');"""


def command10():
    return """INSERT INTO `southworks`.`Lease` (leaseStart, leaseEnd, rent, orgID)
VALUES
  ('2025-01-01', '2027-12-31', 2400.0, 1),
  ('2024-06-01', '2026-05-31', 3100.0, 2),
  ('2026-03-01', '2029-02-28', 4200.0, 3),
  ('2026-01-01', '2026-12-31', 1800.0, 1),
  ('2025-09-01', '2026-08-31', 2750.0, 3);"""


def command11():
    return """INSERT INTO `southworks`.`Org_has_Contact` (orgID, contact, contactTypeID)
VALUES
  (1, '508-555-0201', 1),
  (1, 'hi@harborcoffee.example', 2),
  (2, '401-555-0202', 1),
  (3, 'info@ironwood.example', 2),
  (3, '617-555-0203', 1),
  (4, '508-555-0204', 1),
  (5, '401-555-0205', 1),
  (6, 'sales@metro.example', 2),
  (6, '401-555-0206', 3),
  (7, '508-555-0207', 1);"""


def command12():
    return """INSERT INTO `southworks`.`OrgType` (orgType, description)
VALUES
  ('Tenant', 'Leases space in a building'),
  ('Contractor', 'Provides services'),
  ('Supplier', 'Provides goods');"""


def command13():
    return """INSERT INTO `southworks`.`Designation` (desName, description)
VALUES
  ('Preferred Vendor', 'Approved first-choice vendor'),
  ('Local Business', 'Based in the local area'),
  ('Minority-Owned', 'Minority-owned business');"""


def command14():
    return """INSERT INTO `southworks`.`Person_has_Role` (personID, roleID)
VALUES
  (1, 1),
  (1, 4),
  (2, 2),
  (3, 2),
  (4, 3),
  (5, 4),
  (6, 2),
  (7, 2),
  (8, 3);"""


def command15():
    return """INSERT INTO `southworks`.`OrganizationRole` (role, description)
VALUES
  ('Owner', 'Owns the organization'),
  ('Primary Contact', 'Main point of contact'),
  ('Billing Contact', 'Receives invoices');"""


def command16():
    return """INSERT INTO `southworks`.`Org_has_Person` (orgID, personID, roleID)
VALUES
  (1, 2, 1),
  (1, 2, 2),
  (2, 3, 1),
  (3, 6, 1),
  (3, 7, 3),
  (4, 4, 1),
  (5, 8, 1),
  (6, 5, 2),
  (7, 5, 2);"""


def command17():
    return """INSERT INTO `southworks`.`LeasedSpace` (leaseID, spaceID)
VALUES
  (1, 1),
  (2, 3),
  (3, 6),
  (4, 2),
  (5, 4),
  (5, 5);"""


def command18():
    return """INSERT INTO `southworks`.`Person_has_Lease` (personID, leaseID)
VALUES
  (2, 1),
  (3, 2),
  (6, 3),
  (2, 4),
  (7, 5);"""


def command19():
    return """INSERT INTO `southworks`.`Org_has_Type` (orgID, orgTypeID)
VALUES
  (1, 1),
  (2, 1),
  (3, 1),
  (4, 2),
  (5, 2),
  (6, 3),
  (7, 3);"""


def command20():
    return """INSERT INTO `southworks`.`Org_has_Designation` (orgID, desID)
VALUES
  (1, 2),
  (1, 3),
  (2, 2),
  (4, 1),
  (4, 2),
  (5, 2),
  (5, 3),
  (6, 1),
  (6, 3),
  (7, 1),
  (7, 2);"""


def command21():
    return """INSERT INTO `southworks`.`SupplierSpecialty` (specName, description)
VALUES
  ('Office Supplies', 'Paper, toner, furniture'),
  ('Cleaning Supplies', 'Janitorial products'),
  ('Building Materials', 'Lumber, fixtures, hardware');"""


def command22():
    return """INSERT INTO `southworks`.`ContractorSpecialty` (specName, description)
VALUES
  ('Electrical', 'Wiring and lighting'),
  ('Plumbing', 'Pipes and fixtures'),
  ('HVAC', 'Heating and cooling');"""


def command23():
    return """INSERT INTO `southworks`.`Org_has_Contractor` (orgID, specID)
VALUES
  (4, 1),
  (4, 3),
  (5, 2),
  (5, 3);"""


def command24():
    return """INSERT INTO `southworks`.`Org_has_Supplier` (orgID, specID)
VALUES
  (6, 1),
  (6, 2),
  (6, 3),
  (7, 1),
  (7, 2);"""


def command25() -> str:
    return "COMMIT;"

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
    25: command25
}
