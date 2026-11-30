"""# Import Required Library
from tkinter import *
from tkcalendar import Calendar

# Create Object
root = Tk()

# Set geometry
root.geometry("400x400")

# Add Calendar
cal = Calendar(root, selectmode = 'none',)

cal.pack(pady = 20)

def grad_date():
    date.config(text = "Selected Date is: " + cal.get_date())
    print(cal.get_date())
    
# Add Button and Label
Button(root, text = "Get Date",
	command = grad_date).pack(pady = 20)

date = Label(root, text = "")
date.pack(pady = 20)

# Execute Tkinter
root.mainloop()"""


"""import tkinter as tk
from tkinter import ttk

# Create the main window
root = tk.Tk()
root.title("Tkinter Table Example")
root.geometry("600x400")

# Create a frame for the Treeview
frame = tk.Frame(root)
frame.pack(pady=20)

# Create a Treeview widget
tree = ttk.Treeview(frame, columns=("ID", "Name", "Age"), show='headings')
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")

# Define column widths
tree.column("ID", width=50, anchor=tk.CENTER)
tree.column("Name", width=150, anchor=tk.W)
tree.column("Age", width=50, anchor=tk.CENTER)

# Insert some sample data
data = [
    (1, "Alice", 30),
    (2, "Bob", 25),
    (3, "Charlie", 35)
]

for item in data:
    tree.insert("", "end", values=item)

# Pack the Treeview widget
tree.pack()

# Run the application
root.mainloop()"""


"""import time

if time.strftime('%H:%M') < '16:00':
    print('before 4pm')
else:
    print('after 4pm')"""
    
import tkinter as tk

def display_message():
    name = entry.get()
    message_label.config(text=f"Welcome, {name}!")

# Create the main window
window = tk.Tk()
window.title("Information Box")

# Create an Entry widget
entry = tk.Entry(window, width=30)
entry.pack(pady=10)

# Create a button to display the welcome message
button = tk.Button(window, text="Submit", command=display_message)
button.pack(pady=5)

# Create a label to display the welcome message
message_label = tk.Label(window, text="")
message_label.pack(pady=10)

# Start the main event loop
window.mainloop()
