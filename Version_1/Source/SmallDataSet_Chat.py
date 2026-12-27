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
- includes SpaceStatus and SpaceType lookup records for every space
- includes 10 additional leases (IDs 6-15), with one-space and multi-space
  assignments, varied organization links, and person-to-lease relationships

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
    return """INSERT INTO `southworks`.`Building` (buildingName, street, city, state, zip)
VALUES
  ('Cedar Point Complex', '125 Harbor View Rd', 'Salem', 'MA', '01970'),
  ('North Mill', '48 Foundry St', 'Nashua', 'NH', '03060'),
  ('Station Court', '210 Main St', 'Worcester', 'MA', '01608'),
  ('Riverside Exchange', '16 Canal St', 'Lowell', 'MA', '01852'),
  ('Granite Works', '88 Mill Rd', 'Nashua', 'NH', '03060'),
  ('Maple Trade Center', '240 Main St', 'Salem', 'MA', '01970');"""


def command6() -> str:
    return """INSERT INTO `southworks`.`SpaceStatus` (statusName)
VALUES
  ('Available'),
  ('Unavailable'),
  ('Under Maintenance'),
  ('Not Marketed');"""


def command7() -> str:
    return """INSERT INTO `southworks`.`SpaceType` (typeName)
VALUES
  ('Residential'),
  ('Retail'),
  ('Office'),
  ('Industrial'),
  ('Maker / Workshop');"""


def command8() -> str:
    return """INSERT INTO `southworks`.`BuildingSpace`
    (buildingID, unit, squareFeet, statusID, spaceTypeID)
VALUES
  -- Unit numbers use a consistent three-digit format: 101-105 in each building.
  -- Preserve the original six records first to keep existing LeasedSpace IDs valid.
  (1, '101', 640, 2, 3),
  (1, '102', 640, 2, 3),
  (1, '103', 1875, 2, 5),
  (2, '101', 4250, 2, 4),
  (2, '102', 720, 1, 2),
  (3, '101', NULL, 2, 1),

  -- Cedar Point Complex
  (1, '104', 700, 1, 3),
  (1, '105', 950, 3, 2),

  -- North Mill
  (2, '103', 4100, 1, 4),
  (2, '104', 800, 3, 2),
  (2, '105', 1150, 4, 3),

  -- Station Court
  (3, '102', 680, 1, 1),
  (3, '103', 1050, 1, 3),
  (3, '104', 1050, 3, 3),
  (3, '105', 920, 4, 2),

  -- Riverside Exchange
  (4, '101', 1250, 1, 3),
  (4, '102', 1250, 2, 3),
  (4, '103', 2100, 3, 5),
  (4, '104', 1800, 4, 4),
  (4, '105', 900, 1, 2),

  -- Granite Works
  (5, '101', 3600, 2, 4),
  (5, '102', 3600, 1, 4),
  (5, '103', 1400, 3, 5),
  (5, '104', 950, 1, 2),
  (5, '105', 950, 4, 2),

  -- Maple Trade Center
  (6, '101', 700, 1, 1),
  (6, '102', 700, 2, 1),
  (6, '103', 1100, 1, 3),
  (6, '104', 1100, 3, 3),
  (6, '105', 1600, 4, 5);"""


def command9() -> str:
    return """INSERT INTO `southworks`.`Organization` (orgName, street, city, state, zip)
VALUES
  ('Juniper Design Studio', '90 Bridge St', 'Salem', 'MA', '01970'),
  ('Granite State Cycle Works', '5 Foundry Rd', 'Nashua', 'NH', '03060'),
  ('Common Table Cooperative', '311 Pleasant St', 'Worcester', 'MA', '01609'),
  ('Blue Lantern Services', NULL, 'Portsmouth', 'NH', NULL),
  ('Evergreen Property Group', '72 Elm Street', 'Salem', 'MA', '01970'),
  ('Northstar Facilities Supply', '14 Commerce Way', 'Nashua', 'NH', '03060'),
  ('Harborlight Renovations', '205 Water Street', 'Portsmouth', 'NH', '03801');"""


def command10() -> str:
    return """INSERT INTO `southworks`.`Lease` (leaseStart, leaseEnd, rent, orgID)
VALUES
  ('2026-02-01', '2028-01-31', 1875.50, 1),
  ('2026-07-01', '2027-06-30', 3250.00, 2),
  ('2025-04-15', '2026-04-14', 975.00, 3),
  ('2027-01-01', '2027-12-31', 0.00, 4),
  ('2026-11-01', '2027-10-31', 540.00, NULL);"""


def command11() -> str:
    return """INSERT INTO `southworks`.`Org_has_Contact` (orgID, contact, contactTypeID)
VALUES
  (1, '978-555-0201', 1),
  (1, 'studio@juniper.example.test', 2),
  (2, 'service@granitecycle.example.test', 2),
  (2, '603-555-0202', 1),
  (2, '603-555-0290', 3),
  (3, '508-555-0203', 1),
  (4, 'hello@bluelantern.example.test', 2);"""


def command12() -> str:
    return """INSERT INTO `southworks`.`OrgType` (orgType, description)
VALUES
  ('Retail', 'Sells goods directly'),
  ('Professional Service', 'Provides professional services'),
  ('Community Organization', 'Operates for community benefit'),
  ('Workshop', 'Produces or repairs goods');"""


def command13() -> str:
    return """INSERT INTO `southworks`.`Designation` (desName, description)
VALUES
  ('Small Business', 'Meets small business criteria'),
  ('Woman-Owned', 'Woman-owned organization'),
  ('Nonprofit', 'Registered nonprofit organization'),
  ('Regional', 'Serves the regional area');"""


def command14() -> str:
    return """INSERT INTO `southworks`.`Person_has_Role` (personID, roleID)
VALUES
  (1, 1),
  (1, 2),
  (2, 2),
  (4, 3);"""


def command15() -> str:
    return """INSERT INTO `southworks`.`OrganizationRole` (role, description)
VALUES
  ('Director', 'Leads the organization'),
  ('Operations Contact', 'Coordinates daily operations'),
  ('Accounts Payable', 'Handles outgoing payments');"""


def command16() -> str:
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


def command17() -> str:
    return """INSERT INTO `southworks`.`LeasedSpace`
    (leaseID, buildingID, unit)
VALUES
  (1, 1, '101'),
  (1, 1, '102'),
  (1, 1, '103'),
  (2, 2, '101'),
  (3, 2, '102'),
  (4, 3, '101');"""


def command18() -> str:
    return """INSERT INTO `southworks`.`Person_has_Lease` (personID, leaseID)
VALUES
  (1, 1),
  (2, 2),
  (3, 3),
  (4, 4);"""


def command19() -> str:
    return """INSERT INTO `southworks`.`Org_has_Type` (orgID, orgTypeID)
VALUES
  (1, 2),
  (1, 4),
  (2, 1),
  (2, 4),
  (3, 3),
  (4, 2);"""


def command20() -> str:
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


def command21() -> str:
    return """INSERT INTO `southworks`.`SupplierSpecialty` (specName, description)
VALUES
  ('Bicycle Parts', 'Parts and accessories'),
  ('Office Furniture', 'Desks and seating'),
  ('Food Service', 'Kitchen and dining supplies');"""


def command22() -> str:
    return """INSERT INTO `southworks`.`ContractorSpecialty` (specName, description)
VALUES
  ('Carpentry', 'Wood framing and finish work'),
  ('Security Systems', 'Access and alarm systems'),
  ('Painting', 'Interior and exterior painting');"""


def command23() -> str:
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


def command24() -> str:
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


def command25() -> str:
    return """INSERT INTO `southworks`.`Lease` (leaseStart, leaseEnd, rent, orgID)
VALUES
  ('2026-03-01', '2027-02-28', 1450.00, 5),
  ('2026-05-15', '2028-05-14', 2800.00, 6),
  ('2026-09-01', '2027-08-31', 1125.00, 7),
  ('2027-02-01', '2028-01-31', 1950.00, 1),
  ('2025-10-01', '2026-09-30', 875.00, 2),
  ('2026-12-01', '2027-11-30', 1675.00, 3),
  ('2027-04-01', '2029-03-31', 3100.00, 5),
  ('2026-08-01', '2027-07-31', 0.00, NULL),
  ('2027-06-01', '2028-05-31', 2250.00, 6),
  ('2025-01-01', '2025-12-31', 990.00, 7);"""


def command26() -> str:
    return """INSERT INTO `southworks`.`LeasedSpace`
    (leaseID, buildingID, unit)
VALUES
  -- Lease 6: two adjacent office units
  (6, 1, '104'),
  (6, 1, '105'),

  -- Lease 7: a large industrial unit
  (7, 2, '103'),

  -- Lease 8: two spaces in different buildings
  (8, 2, '104'),
  (8, 3, '102'),

  -- Lease 9: one office unit
  (9, 3, '103'),

  -- Lease 10: a multi-space retail lease
  (10, 4, '101'),
  (10, 4, '105'),

  -- Lease 11: one workshop
  (11, 4, '103'),

  -- Lease 12: two units in Granite Works
  (12, 5, '102'),
  (12, 5, '104'),

  -- Lease 13: one unit in Maple Trade Center
  (13, 6, '101'),

  -- Lease 14: one unit in Maple Trade Center
  (14, 6, '103'),

  -- Lease 15: one unit in Granite Works
  (15, 5, '105');"""


def command27() -> str:
    return """INSERT INTO `southworks`.`Person_has_Lease` (personID, leaseID)
VALUES
  (5, 6),
  (4, 7),
  (2, 8),
  (1, 9),
  (3, 10),
  (5, 11),
  (2, 12),
  (4, 13),
  (1, 14),
  (3, 15);"""


def command28() -> str:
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
    25: command25,
    26: command26,
    27: command27,
    28: command28
}
