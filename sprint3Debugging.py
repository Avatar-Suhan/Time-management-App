from encrypt import *
from homePage import *
from login import *
from TimeManagement import *
from tkinter import *
from sqlite3 import *

def code1():
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor()
    # Connection and cursor established /\
       
    cursor.execute("""PRAGMA table_info(reminders)""")
    # This particular SQL query is unique to the library I am using, sqlite3()
   
    print(cursor.fetchall())
    # This print statement gives an output to the console
    connect.commit()
    connect.close()
    
code1()