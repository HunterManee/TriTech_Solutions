import Displays.SearchDisplay   as Display

def clearDisplay() -> None:
    print("\033[2J\033[H", end="")
    return

def displayHome(cur) -> bool:
    running = True
    while(running):
        clearDisplay()
        print("Welcome Home")
        print('=' * 60)
        print(f'{"1:":3}{"Search Records":20}')
        print(f'{"2:":3}{"Add Record":20}')
        print('=' * 60)
        print(f'{"c:":3}{"Close Application":20}')
        print()
        command = input("Enter Command => ")
        if command not in display: continue
        running = display[command](cur)
        

def closeApplication(cur) -> bool:
    respone = input("Would you like to drop database (y/n)? ")
    if(respone == 'y'): cur.execute("Drop Database `southworks`;")
    return False

display = {
    '1' : Display.searchRecords,
    'c' : closeApplication
}