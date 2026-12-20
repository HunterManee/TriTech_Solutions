
from mysql.connector import connect, Error
import env
import Source.Schema        as Schema
import Source.SmallDataSet_Claude   as ClaudeTest
import Source.SmallDataSet_Chat     as ChatTest
import Displays.Display     as Display

def get_connection():
    """Return a connection to the ClassicModels database."""

    return connect(
        user     = env.USERNAME,
        password = env.PASSWORD,
        host     = "localhost",
    )

def execute_installation(cur) -> bool:
    Display.clearDisplay()

    #Determine if database exist
    cur.execute("SHOW DATABASES LIKE 'southworks'")

    if cur.fetchone() is not None:
        sql = "use southworks;"
        cur.execute(sql)
        return True

    print("southworks database doesn't exist\n")
    answer = input("Would you like to create database (y/n): ")
    if(answer != "y"): return False

    #Create Database using schema
    for command in list(Schema.commands.values()):
        sql = command()
        cur.execute(sql)
    print("done")
    #Options for installation of data set
    while(True):
        Display.clearDisplay()
        print("Data Selection")
        print('-' * 30)
        print(f'{"1:":3}{"Empty Set":20}')
        print(f'{"2:":3}{"Small Chat Test":20}')
        print(f'{"3:":3}{"Small Claude Test":20}')
        print()
        print(f'{"c:":3}{"Cancel":20}')
        print()
        command = input("Enter Command => ")
        if(command not in DataSelection): continue
        return DataSelection[command](cur)

def installEmptySet(cur) -> bool:
    return True

def installChatTest(cur) -> bool:
    for command in list(ChatTest.commands.values()):
        sql = command()
        cur.execute(sql)
    return True    

def installClaudeTest(cur) -> bool:
    for command in list(ClaudeTest.commands.values()):
          sql = command()
          cur.execute(sql)
    return True

def cancelInstallation(cur) -> bool:
    cur.execute("Drop Database `southworks`;")
    return False

DataSelection = {
    '1' : installEmptySet,
    '2' : installChatTest,
    '3' : installClaudeTest,
    'c' : cancelInstallation
}

def main():
    run = True
    con = None
    cur = None
    while(run):
        # try to connect to the database
        try:
            if(con == None): #Run if connection has not been established
                con = get_connection()          # Connect to the database
                cur = con.cursor()              # ask the connection object for a cursor object
                run = execute_installation(cur) # Determine if database needs to be sourced or can use database
            if(run == False): break #Do not continue to display if the above functions were not successful

            run = Display.displayHome(cur)

        # if something bad happens, go here
        except Error as e:
                print(f"MySQL Error: {e}")
                run = False
    if(con != None):
         cur.close()
         con.close()

if __name__ == "__main__":
	main()