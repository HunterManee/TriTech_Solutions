from Contact import Contact
from Organization import Organization
import UpdateRemove
from mysql.connector import Error

#V2
def searchOrganizations(cur, name : str) -> dict:
    '''
    Returns at most 25 organization names for user selection.
    '''

    SQL = '''
        SELECT orgName, IFNULL(city, '')
        FROM Organization
        WHERE orgName LIKE %s
        ORDER BY orgName
        LIMIT 26;
    '''
    cur.execute(SQL, (f"%{name}%",))
    output = cur.fetchall()

    organizations = {}
    for i in range(0, min(len(output), 25)):
        organizations[i + 1] = output [i][0]
    organizations["more"] = len(output) > 25

    return organizations

#V2
def insertNewContact(NewContact : Contact, cur = None) -> None:
    def blankToNone(v): 
        return v if v != "" else None
    UpdateRemove.beginChanges(cur)
    try:
        zipCode = NewContact.getZipCode()
        cur.execute('''
            INSERT INTO Contact (firstName, lastName, email,street, city, state, zip) VALUES (%s, %s, %s, %s, %s, %s, %s);
        ''', (NewContact.getFirstName(), NewContact.getLastName(), blankToNone(NewContact.getEmail()), 
              blankToNone(NewContact.getStreet()), blankToNone(NewContact.getCity()), blankToNone(NewContact.getState()),
              int(zipCode) if zipCode.isdigit() else None))
        contactID = cur.lastrowid

        for phone, phoneType in NewContact.getPhoneNumbers().items():
            UpdateRemove.addContactPhone(cur, contactID, phone, phoneType)
        for contactType in NewContact.getContactTypes():
            UpdateRemove.addContactType(cur, contactID, contactType)
        for orgName in NewContact.getOrganizations():
            UpdateRemove.linkOrganization(cur, contactID, orgName)

        UpdateRemove.commitChanges(cur)
        print(f"Contact Saved to ID# {contactID}.")

    except Error as e:
        UpdateRemove.rollbackChanges(cur)
        print(f"Nothing was saved: {e}")
    input("press ENTER to continue...")

#V3
def insertNewOrganization(NewOrganization : Organization, cur = None) -> None:
    UpdateRemove.beginChanges(cur)
    try:
        subDetailsID = None
        if(NewOrganization.isContractor() or NewOrganization.isSupplier()):
            SQL = '''
                INSERT INTO SubcontractorDetails (isSupplier, isContractor)
                VALUES (%s, %s);
            '''
            cur.execute(SQL, (NewOrganization.isSupplier(), NewOrganization.isContractor()))
            subDetailsID = cur.lastrowid

        SQL = '''
            INSERT INTO Organization (orgName, street, city, state, zip, subDetailsID)
            VALUES (%s, %s, %s, %s, %s, %s);
        '''
        cur.execute(SQL, NewOrganization.processOrganization()[1:] + (subDetailsID,))
        NewOrganization.setOrgID(cur.lastrowid)

        SQL = '''
            INSERT INTO OrgPhone (orgID, phoneType, phone)
            VALUES (%s, %s, %s);
        '''
        for i in range(0,len(NewOrganization.getPhoneNumbers())):
            cur.execute(SQL, NewOrganization.precessOrgPhone(i))

        SQL = '''
            INSERT INTO Org_has_Type (orgID, orgTypeID)
            VALUES (%s, %s);
        '''
        for i in range(0, len(NewOrganization.getOrgTypes())):
            cur.execute(SQL, NewOrganization.processOrg_has_Type(i))

        SQL = '''
            INSERT INTO Org_has_Designation (designationID, orgID)
            VALUES (%s, %s);
        '''
        for i in range(0, len(NewOrganization.getDesignations())):
            cur.execute(SQL, NewOrganization.processOrg_has_Designation(i))

        SQL = '''
            INSERT INTO Sub_has_Specialty (subDetailsID, specialtyID)
            VALUES (%s, %s);
        '''
        specialtyIDs = (list(NewOrganization.getContractorSpecialties().values()) +
                        list(NewOrganization.getSupplierSpecialties().values()))
        for specialtyID in specialtyIDs:
            cur.execute(SQL, (subDetailsID, specialtyID))

        UpdateRemove.commitChanges(cur)
        print(f"Organization saved to ID #{NewOrganization.getOrgID()}.")
    except Error as e:
        UpdateRemove.rollbackChanges(cur)
        print(f"Nothing was saved: {e}")

    input("press ENTER to continue...")

#V0
def getContactTypes(cur) -> dict:

    contactTypes = {}
    SQL = f''' 
           SELECT contactTypeID, contactType FROM ContactType;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for (contactID, contactType) in output:
        contactTypes[contactID] = contactType

    return contactTypes

#V0
def getContactPhoneTypes(cur) -> dict:
    phoneTypes = {}
    SQL = f''' 
            SELECT DISTINCT phoneType FROM ContactPhone;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for i in range(0, len(output)):
        phoneTypes[i + 1] = output[i][0]

    return phoneTypes

#V0
def getOrganizationNames(cur) -> dict:
    organizationNames = {}
    SQL = f''' 
            SELECT orgID, orgName FROM Organization;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for (orgID, orgName) in output:
        organizationNames[orgID] = orgName

    return organizationNames


#V0
def getOrganizationTypes(cur) -> dict:
    organizationTypes = {}
    SQL = f''' 
            SELECT DISTINCT orgTypeID, orgType FROM OrgType;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for orgTypeID, orgType in output:
        organizationTypes[orgTypeID] = orgType

    return organizationTypes

#V0
def getOrganizationPhoneTypes(cur) -> dict:
    phoneTypes = {}
    SQL = f''' 
            SELECT DISTINCT phoneType FROM OrgPhone;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for i in range(0, len(output)):
        phoneTypes[i + 1] = output[i][0]

    return phoneTypes
#V0
def getOrganizationDesignations(cur) -> dict:
    designations = {}
    SQL = f''' 
            SELECT DISTINCT designationID, desName FROM Designation;
          '''
    cur.execute(SQL)
    output = cur.fetchall()

    for desID, desName in output:
        designations[desID] = desName

    return designations

'''
Contract Specialties (specialtyID): 1-22
Supplier Specialties (specialtyID): 23-28
'''
#V0
def getContractSpecialties(cur) -> dict:
    '''
    returns {command, (specName, specID)}
    '''
    contractSpecialties = {}
    SQL = f''' 
            SELECT specialtyID, specName FROM Specialty;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for i in range(0, 22): #Bandaid
        (specID, specName) = output[i]
        contractSpecialties[i + 1] = (specName, specID)

    return contractSpecialties

#V0
def getSupplierSpecialties(cur) -> dict:
    '''
    returns {command, (specName, specID)}
    '''
    contractSpecialties = {}
    SQL = f''' 
            SELECT specialtyID, specName FROM Specialty;
           '''
    cur.execute(SQL)
    output = cur.fetchall()

    for i in range(22, len(output)): #Bandaid
        (specID, specName) = output[i]
        contractSpecialties[i - 21] = (specName, specID)

    return contractSpecialties

