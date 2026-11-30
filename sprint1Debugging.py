from encrypt import *
from homePage import *
from login import *
from tkinter import *
from sqlite3 import *

def code1():
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() 
    # Connection and cursor established /\
        
    cursor.execute("""PRAGMA table_info(credentials)""")
    # This particular SQL query is unique to the library I am using, sqlite3()
    
    print(cursor.fetchall())
    # This print statement gives an output to the console
    connect.commit()
    connect.close()

def code2():
    print(decode(encode("")))

def code3():
    #Two users are created, the True one having the identity of the debugging user
    falseUser = User(userName="FalseUserName", password="password", userNumber=10)
    trueUser = User(userNumber=12, userName="SuhanWasim", password="password@123*")
    
    #Here the falseUser is checked
    if falseUser.checkUser():
        print("Error : False user was passed.")
    else:
        print("Success, False user was failed.")
        
    if trueUser.checkUser():
        print("Success : True user was passed.")
    else:
        print("Error : True user was failed.")
        
def code4():
    debuggingUser = User(userName="newUser", password="password", userNumber=10)
    debuggingUser.store()
    # Another debugging user is created if successful
    
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() 
    # Connection and cursor established /\
    
    cursor.execute("""
                   SELECT *
                   FROM credentials
                   WHERE userNumber
                   """)
    connect.commit()
    print(cursor.fetchone())

def code5():
    if bootUpSafe():
        print("Error : Program incorrectly labelled as secure")
    else:
        print("Success : Program identified lack of safety")
        
def code6():
    if bootUpSafe():
        print("Success : Program labelled as secure")
    else:
        print("Error : Program incorrectly identified lack of safety")
        
def debuggingTest3():
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() 
    userNumber = "12"
    userName = "SuhanWasim"
    password = "password@123*"
            
    cursor.execute(f"SELECT * FROM credentials WHERE userNumber = {userNumber}")

    credentialsList = cursor.fetchone()
    
    print(f"{credentialsList}\n{decode(credentialsList[2])}")

    if decode(credentialsList[2]) == password and credentialsList[1] == userName:
        print("True")
    else :
        print("False")

code2()