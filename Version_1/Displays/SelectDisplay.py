import Displays.Display         as Display
import Queries.ObjectSearch     as ObjectSearch
import Displays.ObjectDisplay   as ObjectDisplay

def selectPerson(cur, people: list[tuple]) -> int:
    while(True):
        #Select Person
        Display.clearDisplay()
        print("Select Person")
        print("-" * 30)
        for index, data in enumerate(people, start=1):
            print(f'{str(index) + ": ":3}{data[1]}')
        print("-" * 30)
        print('c: Cancel')
        print()
        command = input("Enter Command => ")
        if command == 'c': return None
        if(not command.isdigit()): continue
        else: command = int(command)
        if command <= 0 or command > len(people): continue
        index = command - 1
        
        while(True):
            #Confirm Selection
            Display.clearDisplay()
            personID = people[index][0]
            person = ObjectSearch.getPerson_byID(cur, personID)
            ObjectDisplay.displayPerson(cur, person)
            print("s: Select")
            print("c: Close")
            print()
            command = input("Enter command => ")
            if command == 's': return personID
            if command == 'c': break


