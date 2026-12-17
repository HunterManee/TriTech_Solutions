import Display
import SearchQueries

def contact(cur) -> None:
    command = None
    while(command != 0):
        Display.clearDisplay()
        print("Searching Contact")
        print('-' * 30)
        print(f'{"1:":3}{"Name":20}')
        print(f'{"2:":3}{"Organization":20}')
        print(f'{"3:":3}{"Type":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionContact): continue

        contact = optionContact[command](cur)
        if(contact is None): continue
        Display.clearDisplay()
        printOptions = ("contact", "contactType", "phone", "email", "organization")
        contact.print(printOptions)
        print()
        input("press Enter to continue...")
    return

optionContact = {
    1 : SearchQueries.contactName,
    2 : SearchQueries.contactOrganization,
    3 : SearchQueries.contactType
}

def organization(cur) -> None:
    command = None
    while(command != 0):
        Display.clearDisplay()
        print("Searching Organizations")
        print('-' * 30)
        print(f'{"1:":3}{"Name":20}')
        print(f'{"2:":3}{"Location":20}')
        print(f'{"3:":3}{"Specialty":20}')
        print(f'{"4:":3}{"Designation":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionOrganization): continue
        
        organization = optionOrganization[command](cur)
        if(organization is None): continue
        Display.clearDisplay()
        printOptions = ("orgName", "orgType", "phone", "designation", "location", "specialties")
        organization.print(printOptions)
        print()
        input("press Enter to continue...")
    return

optionOrganization = {
    1 : SearchQueries.organizationName,
    2 : SearchQueries.organizationLocation,
    3 : SearchQueries.organizationSpecialty,
    4 : SearchQueries.organizationDesignation
}

def building(cur) -> None:
    command = None
    while(command != 0):
        Display.clearDisplay()
        print("Searching Buildings")
        print('-' * 30)
        print(f'{"1:":3}{"Name":20}')
        print(f'{"2:":3}{"Size":20}')
        print(f'{"3:":3}{"Vacancies":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionBuilding): continue
        
        building = optionBuilding[command](cur)
        if(building is None): continue
        Display.clearDisplay()
        printOptions = ("building","units")
        building.print(printOptions)
        print()
        input("press Enter to continue...")
    return

optionBuilding = {
    1 : SearchQueries.buildingName,
    2 : SearchQueries.buildingSize,
    3 : SearchQueries.buildingVacancies,
}

def lease(cur) -> None:
    command = None
    while(command != 0):
        Display.clearDisplay()
        print("Searching Leases")
        print('-' * 30)
        print(f'{"1:":3}{"Name":20}')
        print(f'{"2:":3}{"Organization":20}')
        print(f'{"3:":3}{"Building":20}')
        print(f'{"0:":3}{"Back":20}')
        print()
        command = input("Enter Command Number => ")
        if(not command.isdigit()): continue
        else: command = int(command)
        if(command not in optionLease): continue

        lease = optionLease[command](cur)
        if(lease is None): continue
        Display.clearDisplay()
        printOptions = ("id", "lessee", "orgName", "dates", "rent", "units")
        lease.print(printOptions)
        print()
        input("press Enter to continue...")    
    return

optionLease = {
    1 : SearchQueries.leaseName,
    2 : SearchQueries.leaseOrganization,
    3 : SearchQueries.leaseBulding,
}

searchOptions = {
    1 : contact,
    2 : organization,
    3 : building,
    4 : lease
}




