from Contact import Contact

def beginChanges(cur) -> None:
    cur.execute("START TRANSACTION;")

def commitChanges(cur) -> None:
    cur.execute("COMMIT;")

def rollbackChanges(cur) -> None:
        cur.execute("ROLLBACK;")


'''
Find contact for selection by name or organization
'''
def findContactsByName(cur, name : str) -> dict:
    ''' 
    Returns partial matches on first, last or full name
    '''
    
    SQL = '''
        SELECT 
            c.contactID,
            CONCAT(c.firstName, ' ', c.lastName),
            IFNULL(GROUP_CONCAT(DISTINCT o.orgName ORDER BY o.orgName SEPARATOR ', '),
                IFNULL(c.email, 'no organization'))
        FROM Contact AS c
        LEFT JOIN
            Org_has_Contact AS oc 
                ON c.contactID = oc.contactID
        LEFT JOIN
            Organization AS o 
                ON oc.orgID = o.orgID
        WHERE
            c.firstName LIKE %s
            OR c.lastName LIKE %s
            OR CONCAT(c.firstName, ' ', c.lastName) LIKE %s
        GROUP BY
            c.contactID,
            c.firstName,
            c.lastName,
            c.email
        ORDER BY
            c.lastName ASC,
            c.firstName ASC;
    '''
    search = f"%{name}%"
    cur.execute(SQL, (search, search, search))
    results = {}
    for number, (contactID, fullName, detail) in enumerate(cur.fetchall(), start=1):
        results[number] = (contactID, f"{fullName} - {detail}")
    
    return results

def findContactsByOrganization(cur, orgName : str) -> dict:
    '''
    Returns partial matches on an organization's name
    '''

    SQL = '''
        SELECT
            c.contactID,
            CONCAT(c.firstName, ' ', c.lastName),
            o.orgName
        FROM 
            Contact AS c
        INNER JOIN
            Org_has_Contact AS oc
                ON c.contactID = oc.contactID
        INNER JOIN
            Organization AS o
                ON oc.orgID = o.orgID
        WHERE
            o.orgName LIKE %s
        ORDER BY
            o.orgName ASC,
            c.lastName ASC;
    '''
    cur.execute(SQL, (f"%{orgName}%",))
    results = {}
    for number, (contactID, fullName, org) in enumerate(cur.fetchall(), start=1):
        results[number] = (contactID, f"{fullName} - {org}")
    
    return results


'''
Contact selection
'''

def getContact(cur, contactID : int) -> Contact:
    '''
    Loads a contact into a Contact object.
    Returns None if it doesn't exist.
    '''
    cur.execute('''
        SELECT contactID, firstName, lastName, email, street, city, state, zip
        FROM Contact
        WHERE contactID = %s;
        ''', (contactID,))
    row = cur.fetchone()
    if row is None:
        return None

    (contactID, firstName, lastName, email, street, city, state, zipCode) = row
    contact = Contact()
    contact.setContactID(contactID)
    contact.setFirstName(firstName)
    contact.setLastName(lastName)
    contact.setEmail(email)
    contact.setStreet(street)
    contact.setCity(city)
    contact.setState(state)
    contact.setZipCode(str(zipCode) if zipCode is not None else None)

    cur.execute('''
        SELECT phone, phoneType
        FROM ContactPhone
        WHERE contactID = %s
        ORDER BY phoneType;
        ''', (contactID,))
    for phone, phoneType in cur.fetchall():
        contact.addPhoneNumber(phone, phoneType or "")

    cur.execute('''
        SELECT ct.contactType, ct.contactTypeID
        FROM Contact_has_Type AS cht
        INNER JOIN ContactType AS ct 
            ON cht.contactTypeID = ct.contactTypeID
        WHERE cht.contactID =%s
        ORDER BY ct.contactType;
    ''', (contactID,))
    for (contactType, contactTypeID) in cur.fetchall():
        contact.addContactType(contactType, contactTypeID)

    cur.execute('''
        SELECT o.orgName, o.orgID
        FROM Org_has_Contact AS oc
        INNER JOIN Organization AS o
            ON oc.orgID = o.orgID
        WHERE oc.contactID = %s
        ORDER BY o.orgName;
    ''', (contactID,))
    for (orgName, orgID) in cur.fetchall():
        contact.addOrganization(orgName, orgID)

    return contact

'''
Update contact
'''

def updateContactDetails(cur, contact : dict) -> None:
    '''
    Saves contact details and sends the whole dictionary from getContact() with edits.
    Blank strings saved as NULL
    
    '''

    SQL = '''
        UPDATE Contact
        SET
            firstName   = %s,
            lastName    = %s,
            email       = %s,
            street      = %s,
            city        = %s,
            state       = %s,
            zip         = %s
        WHERE
            contactID = %s;
    '''
    def blankToNone(value):
        return value if value != "" else None

    zipCode = int(contact.getZipCode()) if contact.getZipCode().isdigit() else None

    cur.execute(SQL, (
        contact.getFirstName(),
        contact.getLastName(),
        blankToNone(contact.getEmail()),
        blankToNone(contact.getStreet()),
        blankToNone(contact.getCity()),
        blankToNone(contact.getState()),
        zipCode,
        contact.getContactID(),
    ))

def addContactPhone(cur, contactID : int, phone : str, phoneType : str) -> bool:
    '''
    Returns false if contact number already extists
    '''
    
    SQL = '''
        INSERT INTO ContactPhone (contactID, phoneType, phone)
        SELECT %s, %s, %s
        FROM DUAL
        WHERE NOT EXISTS (
            SELECT 1 FROM ContactPhone
            WHERE contactID = %s AND phone = %s);
    '''
    cur.execute(SQL, (contactID, phoneType, phone, contactID, phone))
    return cur.rowcount > 0

def removeContactPhone(cur,contactID : int, phone : str) -> bool:
    '''
    Every contact needs at least one phone number, returns False and 
    refuses removal if you attempt to delete last remaining phone number
    '''
    
    cur.execute('''
        SELECT COUNT(*)
        FROM ContactPhone
        WHERE contactID = %s;
        ''', (contactID,))
    if cur.fetchone()[0] <= 1:
        return False
    
    SQL = '''
        DELETE FROM ContactPhone
        WHERE
            contactID = %s
            AND phone = %s;
        '''
    cur.execute(SQL, (contactID, phone))
    return cur.rowcount > 0

def changeContactPhoneType(cur, contactID : int, phone : str, newPhoneType : str) -> None:
    SQL = '''
        UPDATE ContactPhone
        SET
            phoneType = %s
        WHERE
            contactID = %s
            AND phone = %s;
    '''
    cur.execute(SQL, (newPhoneType, contactID, phone))

def addContactType(cur, contactID : int, contactType : str) -> bool:
    '''
    Uses type NAME and returns False if contact doesn't exist or already has entered name
    '''

    SQL = '''
        INSERT INTO Contact_has_Type (contactID, contactTypeID)
        SELECT %s, ct.contactTypeID
        FROM
        ContactType AS ct
        WHERE
            ct.contactType = %s
            AND NOT EXISTS(
                SELECT 1 FROM Contact_has_Type AS cht
                WHERE cht.contactID = %s
                AND cht.contactTypeID = ct.contactTypeID);
    '''
    cur.execute(SQL, (contactID, contactType, contactID))
    return cur.rowcount > 0

def removeContactType(cur, contactID : int, contactType : str) -> bool:
    '''
    Business Rule: Every contact nees at least one contact type.
    Returns False and refuses removal if you're trying to remove the last existing type for a contact
    '''

    cur.execute('''
        SELECT COUNT(*)
        FROM Contact_has_Type
        WHERE contactID = %s;
    ''', (contactID,))
    if cur.fetchone()[0] <=1:
        return False

    SQL = '''
        DELETE cht
        FROM Contact_has_Type AS cht
        INNER JOIN ContactType AS ct
            ON cht.contactTypeID = ct.contactTypeID
        WHERE
            cht.contactID       = %s
            AND ct.contactType  = %s;
    '''
    cur.execute(SQL, (contactID, contactType))
    return cur.rowcount > 0

def linkOrganization(cur, contactID : int, orgName : str) -> bool:
    '''
    Uses Organization name and returns false if already linked or non-existent
    '''

    SQL = '''
        INSERT INTO Org_has_Contact (orgID, contactID)
        SELECT o.orgID, %s
        FROM Organization as o
        WHERE
            o.orgName = %s
            AND NOT EXISTS(
                SELECT 1 FROM Org_has_Contact AS oc
                WHERE oc.orgID = o.orgID
                AND oc.contactID = %s);
    '''
    cur.execute(SQL, (contactID, orgName, contactID))
    return cur.rowcount > 0

def unlinkOrganization(cur, contactID : int, orgName : str) -> bool:

    SQL = '''
        DELETE oc
        FROM Org_has_Contact as oc
        INNER JOIN Organization as o
            ON oc.orgID = o.orgID
        WHERE
            oc.contactID    = %s
            AND o.orgname   = %s
    '''
    cur.execute(SQL, (contactID, orgName))
    return cur.rowcount > 0

def getOrganizationID(cur, orgName : str) -> int:
    '''
    Returns orgID for an organization's name, or None if it doesn't exist
    '''

    SQL = '''
        SELECT orgID
        FROM Organization
        WHERE orgName = %s;
    '''
    cur.execute(SQL, (orgName,))
    row = cur.fetchone()
    return row[0] if row else None

'''
Remove Contact
'''


def getContactLeases(cur, contactID : int) -> list:
    '''
    Checks if contact to be removed has existing lease, and blocks removal to maintain
    the business rule that one least MUST have one contact.
    '''

    SQL = '''
        SELECT
            l.leaseID,
            l.lessee,
            l.leaseStart,
            l.leaseEnd
        FROM
            Contact_has_Lease as chl
        INNER JOIN
            Lease AS l
                ON chl.leaseID = l.leaseID
        WHERE
            chl.contactID = %s
        ORDER BY
            l.leaseStart DESC;
    '''
    cur.execute(SQL, (contactID,))
    return cur.fetchall()

def removeContact(cur, contactID : int) -> bool:
    '''
    Deletes contact and all info attached to them. Returns False and deletes nothing
    if contact has signed a lease.
    '''

    if getContactLeases(cur, contactID):
        return False

    beginChanges(cur)
    try:
        cur.execute("DELETE FROM ContactPhone WHERE contactID = %s;", (contactID,))
        cur.execute("DELETE FROM Contact_has_Type WHERE contactID = %s;", (contactID,))
        cur.execute("DELETE FROM Org_has_Contact WHERE contactID = %s;", (contactID,))
        cur.execute("DELETE FROM Contact WHERE contactID = %s;", (contactID,))
        commitChanges(cur)
        return True
    except Exception:
        rollbackChanges(cur)
        raise