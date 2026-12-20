"""
SouthWorks compact test dataset.

Built against the current southworks schema in Schema.py only.
Run the schema creation script first, then execute these commands in order.

This is deliberately a different dataset from SmallDataSet.py:
- different people, organizations, addresses, contacts, roles, and specialties
- organizations with overlapping contractor specialties, supplier specialties,
  and designations
- fewer core records, with deliberately uneven relationship coverage
- includes unassigned leases, people with no contact records, an organization
  with multiple types, and a person associated with multiple organizations
- includes both one-space and multi-space leases

The explicit relationship IDs assume a freshly-created schema and that these
commands are run in numerical order.
"""


def command1() -> str:
    return """INSERT INTO `southworks`.`Person` (firstName, lastName, street, city, state, zip)
VALUES
  ('Evelyn', 'Brooks', '8 Maple Row', 'Salem', 'MA', '01970'),
  ('Noah', 'Williams', '41 Granite St', 'Lowell', 'MA', '01852'),
  ('Amina', 'Hassan', NULL, 'Worcester', 'MA', '01608'),
  ('Gabriel', 'Silva', '206 Lakeview Dr', 'Nashua', 'NH', '03060'),
  ('Mei', 'Tanaka', '17 Orchard Way', 'Portsmouth', 'NH', NULL);"""


def command2() -> str:
    return """INSERT INTO `southworks`.`ContactType` (contactType)
VALUES
  ('Telephone'),
  ('Email'),
  ('Fax'),
  ('Other');"""


def command3() -> str:
    return """INSERT INTO `southworks`.`Person_has_Contact` (personID, contact, contactTypeID)
VALUES
  (1, '978-555-0142', 1),
  (1, 'e.brooks@example.test', 2),
  (1, '978-555-0199', 3),
  (2, 'noah.w@example.test', 2),
  (3, '508-555-0166', 1),
  (5, 'mei.t@example.test', 2);"""


def command4() -> str:
    return """INSERT INTO `southworks`.`PersonRole` (role, description)
VALUES
  ('Inspector', 'Inspects leased properties'),
  ('Facilities Coordinator', 'Coordinates building services'),
  ('Legal Representative', 'Handles lease matters');"""


def command5() -> str:
    return """INSERT INTO `southworks`.`Building` (buildName, street, city, state, zip)
VALUES
  ('Cedar Point Complex', '125 Harbor View Rd', 'Salem', 'MA', '01970'),
  ('North Mill', '48 Foundry St', 'Nashua', 'NH', '03060'),
  ('Station Court', '210 Main St', 'Worcester', 'MA', '01608');"""


def command6() -> str:
    return """INSERT INTO `southworks`.`BuildingSpace` (buildingID, unit, squareFeet)
VALUES
  (1, 'G1', 640),
  (1, 'G2', 640),
  (1, 'U10', 1875),
  (2, 'SHOP', 4250),
  (2, 'OFF1', 720),
  (3, '2A', NULL);"""


def command7() -> str:
    return """INSERT INTO `southworks`.`Organization` (orgName, street, city, state, zip)
VALUES
  ('Juniper Design Studio', '90 Bridge St', 'Salem', 'MA', '01970'),
  ('Granite State Cycle Works', '5 Foundry Rd', 'Nashua', 'NH', '03060'),
  ('Common Table Cooperative', '311 Pleasant St', 'Worcester', 'MA', '01609'),
  ('Blue Lantern Services', NULL, 'Portsmouth', 'NH', NULL),
  ('Evergreen Property Group', '72 Elm Street', 'Salem', 'MA', '01970'),
  ('Northstar Facilities Supply', '14 Commerce Way', 'Nashua', 'NH', '03060'),
  ('Harborlight Renovations', '205 Water Street', 'Portsmouth', 'NH', '03801');"""


def command8() -> str:
    return """INSERT INTO `southworks`.`Lease` (leaseStart, leaseEnd, rent, orgID)
VALUES
  ('2026-02-01', '2028-01-31', 1875.50, 1),
  ('2026-07-01', '2027-06-30', 3250.00, 2),
  ('2025-04-15', '2026-04-14', 975.00, 3),
  ('2027-01-01', '2027-12-31', 0.00, 4),
  ('2026-11-01', '2027-10-31', 540.00, NULL);"""


def command9() -> str:
    return """INSERT INTO `southworks`.`Org_has_Contact` (orgID, contact, contactTypeID)
VALUES
  (1, '978-555-0201', 1),
  (1, 'studio@juniper.example.test', 2),
  (2, 'service@granitecycle.example.test', 2),
  (2, '603-555-0202', 1),
  (2, '603-555-0290', 3),
  (3, '508-555-0203', 1),
  (4, 'hello@bluelantern.example.test', 2);"""


def command10() -> str:
    return """INSERT INTO `southworks`.`OrgType` (orgType, description)
VALUES
  ('Retail', 'Sells goods directly'),
  ('Professional Service', 'Provides professional services'),
  ('Community Organization', 'Operates for community benefit'),
  ('Workshop', 'Produces or repairs goods');"""


def command11() -> str:
    return """INSERT INTO `southworks`.`Designation` (desName, description)
VALUES
  ('Small Business', 'Meets small business criteria'),
  ('Woman-Owned', 'Woman-owned organization'),
  ('Nonprofit', 'Registered nonprofit organization'),
  ('Regional', 'Serves the regional area');"""


def command12() -> str:
    return """INSERT INTO `southworks`.`Person_has_Role` (personID, roleID)
VALUES
  (1, 1),
  (1, 2),
  (2, 2),
  (4, 3);"""


def command13() -> str:
    return """INSERT INTO `southworks`.`OrganizationRole` (role, description)
VALUES
  ('Director', 'Leads the organization'),
  ('Operations Contact', 'Coordinates daily operations'),
  ('Accounts Payable', 'Handles outgoing payments');"""


def command14() -> str:
    return """INSERT INTO `southworks`.`Org_has_Person` (orgID, personID, roleID)
VALUES
  (1, 1, 1),
  (1, 1, 2),
  (1, 3, 3),
  (2, 2, 1),
  (2, 4, 2),
  (3, 3, 1),
  (3, 5, 2),
  (4, 1, 2);"""


def command15() -> str:
    return """INSERT INTO `southworks`.`LeasedSpace` (leaseID, spaceID)
VALUES
  (1, 1),
  (1, 2),
  (1, 3),
  (2, 4),
  (3, 5),
  (4, 6);"""


def command16() -> str:
    return """INSERT INTO `southworks`.`Person_has_Lease` (personID, leaseID)
VALUES
  (1, 1),
  (2, 2),
  (3, 3),
  (4, 4);"""


def command17() -> str:
    return """INSERT INTO `southworks`.`Org_has_Type` (orgID, orgTypeID)
VALUES
  (1, 2),
  (1, 4),
  (2, 1),
  (2, 4),
  (3, 3),
  (4, 2);"""


def command18() -> str:
    return """INSERT INTO `southworks`.`Org_has_Designation` (orgID, desID)
VALUES
  (1, 1),
  (1, 2),
  (2, 1),
  (2, 4),
  (3, 3),
  (4, 4),
  (5, 1),
  (5, 2),
  (5, 4),
  (6, 1),
  (6, 4),
  (7, 2),
  (7, 4);"""


def command19() -> str:
    return """INSERT INTO `southworks`.`SupplierSpecialty` (specName, description)
VALUES
  ('Bicycle Parts', 'Parts and accessories'),
  ('Office Furniture', 'Desks and seating'),
  ('Food Service', 'Kitchen and dining supplies');"""


def command20() -> str:
    return """INSERT INTO `southworks`.`ContractorSpecialty` (specName, description)
VALUES
  ('Carpentry', 'Wood framing and finish work'),
  ('Security Systems', 'Access and alarm systems'),
  ('Painting', 'Interior and exterior painting');"""


def command21() -> str:
    return """INSERT INTO `southworks`.`Org_has_Contractor` (orgID, specID)
VALUES
  (4, 1),
  (4, 2),
  (1, 3),
  (5, 1),
  (5, 3),
  (6, 2),
  (7, 1),
  (7, 3);"""


def command22() -> str:
    return """INSERT INTO `southworks`.`Org_has_Supplier` (orgID, specID)
VALUES
  (2, 1),
  (1, 2),
  (3, 3),
  (5, 2),
  (5, 3),
  (6, 1),
  (6, 2),
  (7, 3);"""


def command23() -> str:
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
    23: command23
}
