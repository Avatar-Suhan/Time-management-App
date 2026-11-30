from tkinter import *
from tkcalendar import *
import sqlite3
import tkinter.font as font
from tkinter import ttk as ttk
import time
from tkinter import messagebox

def runTimeManagement(usernumber):
    print(f"Time Management Opened, User Number {usernumber}")
    window = Tk()
    window.geometry("1200x900")
    
    # This calendar is a ready-made module 
    calendar = Calendar(window, font="Arial 16", selectMode = "day")
    calendar.place(anchor="n", relx=0.5, rely=0.15)
    
    # Welcome UserName is displayed using this label    
    welcomeLabel = Label(window, text=f"Hello {userName(usernumber)}", font="Arial 30")
    welcomeLabel.place(relx=0,rely=0)
    
    instructionLabel = Label(window, text="Click on a day below to view tasks", font = "Arial 20")
    instructionLabel.place(relx=0.5, rely=0.08, anchor = "n")
       
    style = ttk.Style()
    style.configure("mystyle.Treeview", font=('Calibri', 12))  # Body font
    style.configure("mystyle.Treeview.Heading", font=('Calibri', 20))  # Heading font
    
    # Create a Treeview widget
    tree = ttk.Treeview(window, columns=("Time", "Reminder"), show='headings', style="mystyle.Treeview")
    tree.heading("Time", text="Time")
    tree.heading("Reminder", text="Reminders")

    # Define column widths
    tree.column("Time", width=150, anchor=CENTER)
    tree.column("Reminder", width=500, anchor=W)
    
    tree.place(relx=0.5, rely=0.61, anchor="n")
    
    data = []  
         
            
    # This button helps import reminders from each date
    viewDateButton = Button(window, text="View reminders for day", relief="solid", command=None, width=25)
    viewDateButton.place(relx = 0.5, rely=0.56, anchor = "n")
    
    addReminderButton = Button(window, text = "Add a reminder", font = "Arial 20", relief="solid", command = None)
    addReminderButton.place(relx=0.15,rely=0.3,anchor = "center")
    
    deleteReminderButton = Button(window, text = "Delete a reminder", font = "Arial 20", relief="solid", command = None)
    deleteReminderButton.place(relx=0.85,rely=0.3,anchor = "center")
        
    clock()
        
    window.mainloop()
    
def userName(userNumber):
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() 
    # Connection and cursor established /\ 
         
    cursor.execute(f"SELECT userName FROM credentials WHERE userNumber = {userNumber}")
        #Above SQL inserts in the user class' data into the database
    
    data = cursor.fetchone()
    
    connect.commit()
    connect.close()     
    # changes committed and connection terminated
    
    return data[0]
    
def createRemindersTable():
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor() 
    # Connection and cursor established /\ 
    cursor.execute("""
                   CREATE TABLE reminders(
                       userName int,
                       time text,
                       date text,
                       reminder text
                   )
                   """)
    #The above query creates a table with the attributes :
    #UserNumber(int),userName(string) and password(string)
    connect.commit()
    connect.close()

def currentTime():
    """This function outputs the time in the format HH:MM """
    return time.strftime("%H:%M", time.localtime())

def clock():
    """This function creates a clock label in the top right
    and will be copied into relevant files"""
    heading = font.Font(size=30)
    clockLabel = Label(text=f"Time : {currentTime()}", font=heading)
    clockLabel.place(relx=1,rely=0,anchor=NE)
    clockLabel.after(1000,clock)
    # the ".after" makes the clock reset itself every 1000 frames

runTimeManagement(12)
# createRemindersTable()