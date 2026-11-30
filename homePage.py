import time
from tkinter import *
import tkinter.font as font
from TimeManagement import *
from TeamManagement import *
from tkinter import messagebox
from tkinter import ttk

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
    
def runMainProgram(userNumber,userName):
    print("link Established")
    
    window=Tk()
    window.geometry("1200x900")
    window.config(background="light sky blue")
    # Above code creates tkinter window
    global userNumberG
    userNumberG = userNumber  
    
    timeManagementIconOriginal = PhotoImage(file="timeMIcon.png")
    timeManagementIcon = timeManagementIconOriginal.subsample(4,4)
    teamManagementIconOriginal = PhotoImage(file="teamMicon.png")
    teamManagementIcon = teamManagementIconOriginal.subsample(2,2)
    # Here the images of the icons of the 2 large buttons on my GUI are converted to a tkinter image
    # .subSample then converts the original images to smaller images
    
    iconFont = font.Font(size=20)
    heading = font.Font(size=30)
    remindersFont = font.Font(size=10)
    # This command sets all the custom fonts
    
    timeManagementButton = Button(window, text="Time Management", image=timeManagementIcon ,compound=BOTTOM, relief="solid", command=openTimeManagement, background="white")
    timeManagementButton['font'] = iconFont #Font set here
    timeManagementButton.place(relx=0.35,rely=0.35,width=350,height=350, anchor="center")
    # The time management button is created and placed
    
    teamManagementButton = Button(window, text="Team Management", image=teamManagementIcon, compound=BOTTOM, relief="solid", command = openTeamManagement, background="white")
    teamManagementButton['font'] = iconFont #Font set here
    teamManagementButton.place(relx=0.65,rely=0.35,width=350,height=350, anchor="center")
    # The team management button is created and placed
    
    welcomeLabel = Label(window,text=f"Welcome {userName}", font=heading)
    welcomeLabel.place(x=0,y=0)
    # Welcome UserName is displayed using this label
    
    
    remindersToday = []
    remindersThisWeek = []
    remindersLater = []
    
    # These lists hold all the reminders, will later be linked to a function
    remindersTodayTk = Variable(value=remindersToday)
    remindersThisWeekTk = Variable(value=remindersThisWeek)
    remindersLaterTk = Variable(value=remindersLater)
    # The lists are converted to Tk variables
    
    remindersTodayLabel = Label(window, text="To-Do today",font=remindersFont)
    remindersTodayLabel.place(relx=0, rely=0.61)
    
    remindersTodayListBox = Listbox(listvariable = remindersTodayTk, height=3,width=120)
    remindersTodayListBox.place(relx=0, rely=0.65)
    
    remindersNextWeekLabel = Label(window, text="To-Do this week",font=remindersFont)
    remindersNextWeekLabel.place(relx=0, rely=0.74)
    
    remindersThisWeekListBox = Listbox(listvariable = remindersThisWeekTk, height=3,width=120)
    remindersThisWeekListBox.place(relx=0, rely=0.78)
    
    remindersTodayLabel = Label(window, text="To-Do later",font=remindersFont)
    remindersTodayLabel.place(relx=0, rely=0.87)
    
    remindersLaterListBox = Listbox(listvariable = remindersLaterTk, height=3,width=120)
    remindersLaterListBox.place(relx=0, rely=0.91)
    """
    In the 12 lines above 3 list boxes are made with 3 labels above them
    """
    
    resetCredentialsButton = Button(window, background="white", relief="solid", text = "\n\nReset User Credentials", height = 5, width = 40, anchor = "n", command=resetCredentials)
    resetCredentialsButton.place(relx=0.7, rely=0.68)
    
    importChartsButton = Button(window, relief="solid", text = "\n\nImport a chart", height=5, width=40, anchor="n", command=importCharts)
    importChartsButton.place(relx=0.7, rely=0.85)
    
    # The 2 buttons above link to features that may be implemented in the future.
    # For now an information box pops up, tells them the project is a work in
    # progress and gives them my email
    
    clock()
    
    window.mainloop()
    
def openTeamManagement():
    """This procedure is currently empty and will be filled in the future"""
    warning = messagebox.showinfo("Work in Progress!","Sorry, we are still working on this feature. For more information, contact :\n"
                                  "swasim18@greycourt.org.uk")
    runTeamManagement(userNumberG)

def openTimeManagement():
    runTimeManagement(userNumberG)

def resetCredentials():
    """This procedure is currently empty and will be filled in the future"""
    warning = messagebox.showinfo("Work in Progress!","Sorry, we are still working on this feature. For more information, contact :\n"
                                  "swasim18@greycourt.org.uk")

def importCharts():
    """This feature is not done yet, this function would open a dialogue to import charts"""
    warning = messagebox.showinfo("Work in Progress!","Sorry, we are still working on this feature. For more information, contact :\n"
                                  "swasim18@greycourt.org.uk")
    
#runMainProgram(12, "SuhanWasim") # I used this comment when debugging this file individually