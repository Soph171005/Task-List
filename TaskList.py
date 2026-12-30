from tkinter import *

#Main Window
root = Tk()
root.title("Smart To-Do List")
root.geometry("500x550")
root.config(bg="lightblue")

tasks = []

#Functions
def add_task():
    task = entry.get()

    if task != "":
        tasks.append({"task": task, "status": "Pending"})
        entry.delete(0,END)
        display_tasks()

def display_tasks():
    listbox.delete(0,END)

    for i in range(len(tasks)):
        status = tasks[i]["status"]
        task = tasks[i]["task"]

        listbox.insert(END, task + " - " + status)

    pending = 0
    completed = 0

    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        else:
            completed += 1
    
    count_label.config(
        text = "Pending" + str(pending) +
        " | Completed: " + str(completed)
    )

def complete_task():
    selected = listbox.curselection()

    if selected:
        index = selected[0]
        tasks[index]["status"] = "Completed"
        display_tasks()

def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks.pop(index)
        display_tasks()

def update_task():
    selected = listbox.curselection()

    if selected and entry.get() != "":
        index = selected[0]
        tasks[index]["task"] = entry.get()
        entry.delete(0,END)
        display_tasks()

def clear_tasks():
    tasks.clear()
    display_tasks()

#Heading
heading = Label(
    root,
    text = "SMART TO-DO LIST",
    font = ("Arial", 20, "bold"),
    bg = "lightblue"
)
heading.pack(pady=20)

#Task Input
entry = Entry(root, font=("Arial", 14), width = 30)
entry.pack(pady=10)

#Add Button 
Button(
    root,
    text = "Add Task",
    command = add_task,
    width=20
).pack(pady=5)

#Task List
listbox = Listbox(
    root,
    width=40,
    height = 12,
    font=("Arial",12)
)
listbox.pack(pady=15)

#Action Buttons
Button(
    root,
    text = "Mark Completed",
    command = complete_task,
    width=20
).pack(pady=5)

Button(
    root,
    text="Update Task",
    command=update_task,
    width=20
).pack(pady=5)

Button(
    root,
    text="Delete Task",
    command = delete_task,
    width = 20
).pack(pady=5)

Button(
    root,
    text = "Clear All Tasks",
    command = clear_tasks,
    width=20
).pack(pady=5)

#Task Counter
count_label = Label(
    root,
    text = "Pending: 0 | Completed: 0",
    font=("Arial", 12, "bold"),
    bg = "lightblue"
)
count_label.pack(pady=15)
root.mainloop()

