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
    window.config(background="light sky blue")
    
    # This calendar is a ready-made module 
    calendar = Calendar(window, font="Arial 16", selectMode = "day")
    calendar.place(anchor="n", relx=0.5, rely=0.15)
    calendar.config(background = "grey20",
                    headersbackground="light blue",headersforeground='white',
                    foreground='white', bordercolor="black")
    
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
    
    def viewDate():
        
        # Table is first cleared below
        for item in tree.get_children():
            tree.delete(item)
        
        # calendar.get_date take selected date
        data = getReminders(calendar.get_date(), userNumber=usernumber)
        
    
        for item in data:
            tree.insert("", "end", values=item)
      
    def addReminderParameterInput():
        addReminder(usernumber)

    def removeReminderParameterInput():
        removeReminder(usernumber)    
            
    # This button helps import reminders from each date
    viewDateButton = Button(window, text="View reminders for day", relief="solid", command=viewDate, width=25)
    viewDateButton.place(relx = 0.5, rely=0.56, anchor = "n")
    
    addReminderButton = Button(window, text = "Add a reminder", font = "Arial 20", relief="solid", command = addReminderParameterInput)
    addReminderButton.place(relx=0.15,rely=0.3,anchor = "center")
    
    deleteReminderButton = Button(window, text = "Delete a reminder", font = "Arial 20", relief="solid", command = removeReminderParameterInput)
    deleteReminderButton.place(relx=0.85,rely=0.3,anchor = "center")
        
    def clockTeam():
        """This function creates a clock label in the top right
        and will be copied into relevant files"""
        clockLabel = Label(window, text=f"Time : {currentTime()}", font="Arial 30")
        clockLabel.place(relx=1,rely=0,anchor=NE)
        clockLabel.after(1000,clockTeam)
        
        # the ".after" makes the clock reset itself every 1000 frames
        print(f"Clock made : {currentTime()}")
            
    clockTeam()
        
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

def getReminders(date, userNumber):
    print(date)
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor()   
    cursor.execute(f"SELECT time,reminder FROM reminders WHERE userName = {userNumber} and date='{date}'")# WHERE date={date} and userName={userNumber}")
    data = cursor.fetchall()

    print(f"Data : {data}\n{date} | {userNumber}")
    
    connect.commit()
    connect.close()
    if data:
        return data
    else :
        return [("----","--------No reminders for this day--------")]
    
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

def addReminder(userNumber):
    """This function creates a dialogue box that taks user input and then adds the reminder."""
    
    # The lines below create the GUI
    
    addReminderInput = Tk()
    addReminderInput.geometry("380x200")
    addReminderInput.title("Add a Reminder")
    addReminderInput.config(background="light blue")
    
    reminderTimeLabel = Label(addReminderInput, text=f"Enter Time as (HH:MM) in 24 hour format eg. 15:00 :", font=('Arial', 10))
    reminderTimeLabel.place(relx=0.5,rely=0, anchor = "n")
    reminderTime = Entry(addReminderInput)
    reminderTime.place(relx=0.5,rely=0.14,anchor = "n")
    
    reminderLabel = Label(addReminderInput, text=f"Enter reminder eg. Meeting with council :", font=('Arial', 10))
    reminderLabel.place(relx=0.5,rely=0.28, anchor = "n")
    reminder = Entry(addReminderInput)
    reminder.place(relx=0.5,rely=0.42,anchor = "n")
    
    reminderDateLabel = Label(addReminderInput, text=f"Enter Date as (MM/DD/YY) eg. 10 November 2024 is 11/10/24 :", font=('Arial', 10))
    reminderDateLabel.place(relx=0.5,rely=0.56, anchor = "n")
    reminderDate = Entry(addReminderInput)
    reminderDate.place(relx=0.5,rely=0.70,anchor = "n")
    
    # This imbedded function processes when a rmeinder has been added.
    # It is inside the fucntion as it needs to access local variables
    # Like the current tkinter window
    def addReminderButton():
        connect=sqlite3.connect('dataBase.db')
        cursor=connect.cursor()
        #Connection with database estblished
        
        reminderTimeData = reminderTime.get()
        reminderDateData = reminderDate.get()
        reminderData = reminder.get()
        cursor.execute(f"INSERT INTO reminders VALUES({userNumber},'{reminderTimeData}','{reminderDateData}','{reminderData}')")
        connect.commit()
        connect.close()
        msg = messagebox.showinfo("Success!",f"Your reminder has been created!\nDate:{reminderDateData}\nTime:{reminderTimeData}\nReminder:{reminderData}")
        addReminderInput.destroy()

    enterButton = Button(addReminderInput,text="Create Reminder", command=addReminderButton)
    enterButton.place(relx=0.5,rely=0.84,anchor= "n")
    
    addReminderInput.mainloop()
    
def removeReminder(userNumber):
    """This function removes a reminder by only taking the time and as inputs."""
    
    # The GUI is created
    
    removeReminderInput = Tk()
    removeReminderInput.geometry("450x150")
    removeReminderInput.title("Remove a Reminder")
    removeReminderInput.config(background="light blue")
    
    reminderTimeLabel = Label(removeReminderInput, text=f"Enter Time of reminder as (HH:MM) in 24 hour format eg. 15:00 :", font=('Arial', 10))
    reminderTimeLabel.place(relx=0.5,rely=0.1, anchor = "n")
    reminderTime = Entry(removeReminderInput)
    reminderTime.place(relx=0.5,rely=0.26,anchor = "n")
    
    reminderDateLabel = Label(removeReminderInput, text=f"Enter Date of reminder as (MM/DD/YY) eg. 10 November 2024 is 11/10/24 :", font=('Arial', 10))
    reminderDateLabel.place(relx=0.5,rely=0.42, anchor = "n")
    reminderDate = Entry(removeReminderInput)
    reminderDate.place(relx=0.5,rely=0.58,anchor = "n")
    
    # This imbedded function processes when a rmeinder has been added.
    # It is inside the fucntion as it needs to access local variables
    # Like the current tkinter window
    
    def removeReminderButton():
        connect=sqlite3.connect('dataBase.db')
        cursor=connect.cursor()
        reminderTimeData = reminderTime.get()
        reminderDateData = reminderDate.get()
        cursor.execute(f"DELETE FROM reminders WHERE date='{reminderDateData}' and time='{reminderTimeData}' and userName='{userNumber}'")
        connect.commit()
        connect.close()
        msg = messagebox.showinfo("Success!",f"Your reminder has been deleted!\nDate:{reminderDateData}\nTime:{reminderTimeData}")
        removeReminderInput.destroy()

    enterButton = Button(removeReminderInput,text="Delete Reminder", command=removeReminderButton)
    enterButton.place(relx=0.5,rely=0.74,anchor= "n")
    
    removeReminderInput.mainloop()

#runTimeManagement(12) # I used this comment when debugging this file individually

def triggerTime(userNumber):
    connect=sqlite3.connect('dataBase.db')
    cursor=connect.cursor()
    cursor.execute(f"SELECT time FROM reminders WHERE userName={userNumber}")
    for i in cursor.fetchall():
        if currentTime == i:
            pass
        else:
            pass
    connect.commit()
    connect.close()

