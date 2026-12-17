from Contact import Contact
import Display

def testCopyConstructor(contactA: Contact) -> None:
    #Copy Constructor
    contactB = Contact(contactA)
    contactB.setFirstName("Madre")
    contactB.setEmail("mm@email.com")
    contactB.setOrganization("Ho-Landia")

    contactA.addPhoneNumber("123456789", "work")
    contactA.addPhoneNumber("567891234", "personal")
    contactB.addPhoneNumber("987654321", "office")

    contactA.print()
    contactB.print()
def testPrintOptions(contactA: Contact) -> None:
    print("Print Overload => Print with tuples")

    # #Hide Full Name
    # printOptions = ("NoName Section")
    # contactA.print(printOptions)

    # #Show First Name: Hide Last Name
    # printOptions = ("firstName")
    # contactA.print(printOptions)

    # #Hide First Name: Show Last Name
    # printOptions = ("lastName")
    # contactA.print(printOptions)

    # #Show First Name: Show Last Name (using printOptions)
    # printOptions = ("firstName", "lastName")
    # contactA.print(printOptions)

    # #Hide All (using printOptions)
    # printOptions = ("Nothing")
    # contactA.print(printOptions)

    # #Show All (using printOptions)
    printOptions = ("contact", "contactType", "phone", "email", "location", "organization")
    contactA.print(printOptions)
    
    return

contactA = Contact() #Initializing
contactA.setFirstName("Hunter")
contactA.setLastName("Manee")
contactA.addContactType("type1")
contactA.addContactType("type2")
contactA.setEmail("hm@email.com")
contactA.setStreet("11 street Dr.")
contactA.setCity("Ithaca")
contactA.setState("New York")
contactA.setZipCode("14850")
contactA.setOrganization("Yo Mama House")

# testCopyConstructor(contactA)
testPrintOptions(contactA)




