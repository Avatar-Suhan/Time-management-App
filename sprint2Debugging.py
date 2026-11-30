from encrypt import *
from homePage import *
from tkinter import *
from sqlite3 import *


def code1():
    runMainProgram(12,"SuhanWasim")

def code2():
    print(currentTime())
    
def code3():
    global userNumberG
    userNumberG = 12
    openTeamManagement()

def code4():
    openTimeManagement()
    
def code5():
    print("link Established")
    
    userNumber = 12
    userName = "SuhanWasim"
    
    window=Tk()
    window.geometry("1200x900")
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
    

    # The 3 lists below have been temporarily altered    
    remindersToday = ["Meeting with NASA - 15:00", "Summary discussion with secretary - 17:30"]
    remindersThisWeek = ["Astronauts Recruitment Team Panel - Wednesday", "SpaceX Ambassador meeting - Friday"]
    remindersLater = ["Project Sundial trial session - 20th January 2025", "United Nations office of Space Affairs meeting - 27th March 2025"]
    
    remindersTodayTk = Variable(value=remindersToday)
    remindersThisWeekTk = Variable(value=remindersThisWeek)
    remindersLaterTk = Variable(value=remindersLater)
    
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
    
    resetCredentialsButton = Button(window, relief="solid", text = "\n\nReset User Credentials", height = 5, width = 40, anchor = "n", command=resetCredentials)
    resetCredentialsButton.place(relx=0.7, rely=0.68)
    
    importChartsButton = Button(window, relief="solid", text = "\n\nImport a chart", height=5, width=40, anchor="n", command=importCharts)
    importChartsButton.place(relx=0.7, rely=0.85)
    
    clock()
    
    window.mainloop()


    
code5()