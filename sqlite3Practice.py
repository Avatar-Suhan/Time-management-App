import sqlite3
import encrypt
connect=sqlite3.connect("dataBase.db")

cursor=connect.cursor()

#cursor.execute("""
#               CREATE TABLE credentials(
#                   userName text,
#                   password text
#               )
#               """)
"""
The text above was used to create the table in the loginDatabase, 
it uses a doc statement which is why I am using the # instead of
multiline comments
"""
name= "suhanWasim" #Note : only password encoded to allow querying 
password=encrypt.encode("password123")

#cursor.execute(f"INSERT INTO credentials VALUES ('{name}','{password}')")
# WHERE userName = '{name}'
cursor.execute(f"SELECT * FROM credentials")

print(cursor.fetchall())

connect.commit()

connect.close()