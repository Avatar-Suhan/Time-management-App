from encrypt import *       # Encryption algorithm imported
from tkinter import *       # GUI will be made using tkinter
from tkinter import messagebox 
import tkinter.font as font
from time import *          # Time module helps create delays
import sqlite3              # Helps deal with databases
from homePage import runMainProgram,currentTime   # Allows link to main program
import random # Used to choose a random quote


def createCredentialTable():
    """Creates the Credentials table. 
    This procedure is to only be used once."""
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() #connection and cursor established
    cursor.execute("""
                   CREATE TABLE credentials(
                       userNumber integer Primary Key,
                       userName text,
                       password text
                   )
                   """)
    #The above query creates a table with the attributes :
    #UserNumber(int),userName(string) and password(string)
    connect.commit()
    connect.close()
    
class User:
    """
    Stores all the data related to the user, along
    with the following functions :
    1)store -> Stores info into database
    """
    def __init__(self,userNumber,userName,password):
        self.userNumber = userNumber
        self.userName = userName   
        self.password=encode(password) #This line encodes the password
        # All variables can now be accessed everywhere
        
    def store(self):
        connect=sqlite3.connect('dataBase.db')
        cursor=connect.cursor() 
        # Connection and cursor established /\ 
         
        cursor.execute(f"INSERT INTO credentials VALUES('{self.userNumber}','{self.userName}','{self.password}')")
        #Above SQL inserts in the user class' data into the database
        
        connect.commit()
        connect.close()     
        # changes committed and connection terminated
        
    def checkUser(self):
        connect=sqlite3.connect('dataBase.db')
        cursor=connect.cursor() 
        # Connection and cursor established /\
            
        # This try...except loop was added during testing
        try:
            cursor.execute(f"SELECT * FROM credentials WHERE userNumber = {self.userNumber}")
            # Username is searched and the record is brought up.
        except:
            return False
        
        # It appears that adding this line and editing the code according fixed all the problems
        # This line was added throughout testing
        credentialsList = cursor.fetchone()
        

        try:
            # A decode() was removed from the username section below and one was added to the password: 
            if decode(credentialsList[2]) == decode(self.password) and credentialsList[1] == self.userName:
                return True # here the password and userName are verified
            else :
                return False
        except :
            return False

def panic():
    global attempts #ensures attempt count is uniform throughout
    if attempts>0: 
        with open("allSafe.txt","w") as file:
            file.write("Safe")
            
        # allSafe.txt acts as a status monitering, 
        # ensuring that if soemone closes the window
        # after attempting to enter a password, the
        # security system locks the program
    window.destroy()          

def inputCredentials():
    global attempts
    if attempts<3:
        
        connect=sqlite3.connect('dataBase.db')
        cursor=connect.cursor() 
        # Connection and cursor established /\
            
        password = password1EntryBox.get()
        userName = userNameEntryBox.get()
        
        # This code ensures that userName and password have data, added during debugging
        if userName == "" or password == "":
            msg = messagebox.showwarning("Missing data","You have not entered one or more required fields")
            return
        
        # Data from entry boxes is extracted
        try:
            cursor.execute(f"SELECT UserNumber FROM credentials WHERE userName = '{userName}'")
            userNumber = cursor.fetchone()[0]
            # User number is fetched from database
        except :
            msg = messagebox.showwarning(f"Incorrect Username",f"{3 - attempts} attempt(s) left")
            attempts+=1
            return
            # An error box is displayed, letting user that userName is invalid
        
        
        Main = User(userNumber=userNumber,userName=userName,password=password)
        # This User will consistently be used to represent the current user signed in 
        
        if Main.checkUser():
            window.destroy()
            runMainProgram(Main.userNumber,Main.userName)
        else:
            attempts+=1
            msg = messagebox.showwarning(f"Incorrect Details",f"{3 - attempts} attempt(s) left")
            # An error box is displayed, letting user know of any errors
    else:
        msg = messagebox.showwarning(f"APP CLOSED",f"All the attempts have been used up ! App shutting down")
        sleep(2)
        window.destroy()
        panic()

def bootUpSafe():
    file = open("allSafe.txt","r")
    # The allSafe.txt is opened
    
    if decode(file.readline()) == "SAFE":
        return True # Text is checked here
    else:
        return False
    
def createDebuggingUser():
    """This procedure creates a random user to help debug the program"""
    generic = User(userNumber=12, userName="SuhanWasim", password="password@123*")
    generic.store()
    
def clock():
    """This function creates a clock label in the top right
    and will be copied into relevant files"""
    heading = font.Font(size=20)
    clockLabel = Label(text=f"Time : {currentTime()}", font=heading)
    clockLabel.place(relx=1,rely=0,anchor=NE)
    clockLabel.after(1000,clock)

if __name__=="__main__" and bootUpSafe():
    # Using the if statement above ensures that 
    # the classes and functions above can be 
    # easly imported, whilst ensuring the file
    # is safe to open

    window=Tk()
    login = Frame(window)
    login.pack()
    login.config(bg="light blue")
    window.geometry("1000x1000")
    # Above code creates tkinter window
    
    global attempts
    attempts = 0 # establishes the attempts variable
    
    # Here a random quote is chosen :
    quotes = ["\"An obstacle is often a stepping stone\"\nWilliam Prescott",
              "\"There is nothing impossible to they who will try\"\nAlexander The Great",
              "\"Whether you think you can or think you can\'t, you\'re right.\"\nHenry Ford",
              "\"The journey of a thousand miles begins with one step.\"\nLao Tzu",
              "\"May your choices reflect your hopes, not your fears.\"\nNelson Mandela",
              "\"Don’t wait, the time will never be just right.\"\nNapolean Hill",
              "\"Eighty percent of success is showing up.\"\nWoody Allen",
              "\"Never regret anything that made you smile.\"\nMark Twain"]
    quoteNow = quotes[random.randint(0,7)]    
    # Here the Heading and Subtitle are created
    title = Label(login, text="Reminders and Leadership", font=('Times New Roman', 40))
    title.pack()
    subTitle = Label(login, text=f"\n\n{quoteNow}\n\n", font=('Times New Roman', 20))
    subTitle.pack()
    
    userNameLabel = Label(login, text=f"Enter Username :", font=('Times New Roman', 20))
    userNameLabel.pack(pady=40)
    userNameEntryBox = Entry(login)
    userNameEntryBox.pack()

    password1Label = Label(login, text="Enter Password :", font=('Times New Roman', 20))
    password1Label.pack(pady=40)
    password1EntryBox = Entry(login, show="*")
    password1EntryBox.pack()

    # In the 8 lines of code above, the 2 entryboxes and their labels are initialised

    enter = Button(login, text="Enter credentials", command=inputCredentials, font=18, bd=3, relief="groove")
    enter.pack(pady=20)
    # Entry box links to the inputCredentials command

    window.protocol("WM_DELETE_WINDOW", panic) 
    # If the user suddenly turns off the app, this ensures that any attempt to access the program
    # will lead to the program locking, unless the use enters in the correct credentials

    clock()

    window.mainloop()