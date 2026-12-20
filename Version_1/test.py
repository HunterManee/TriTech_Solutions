from mysql.connector import connect, Error
import env
import Queries.SecondarySearch as Type
import Queries.ObjectSearch as Object

def get_connection():
    """Return a connection to the ClassicModels database."""

    return connect(
        user     = env.USERNAME,
        password = env.PASSWORD,
        host     = "localhost",
    )


try:
    con = get_connection()          # Connect to the database
    cur = con.cursor()    
    cur.execute("USE `southworks`;")



    result = Object.getPerson_byName(cur)
    print(result)


except Error as e:
        print(f"MySQL Error: {e}")
