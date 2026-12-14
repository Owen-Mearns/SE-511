from tkinter import *
from tkinter.ttk import Combobox
from tkinter import messagebox
from datetime import datetime, date

from database import (
    database_save_assignment,
    database_load_assignments,
    database_delete_assignment,
    database_save_session,
    database_load_sessions,
    database_delete_session
)

# Variables
status = ["Incomplete", "In Progress", "Complete"]
priority = ["Low", "Medium", "High"]
assignments = database_load_assignments()
sessions = database_load_sessions()


# Functions
def assignment_date(item):
    try:
        return datetime.strptime(item["due_date"], "%m-%d-%Y")
    except ValueError:
        return datetime.max

def status_color(status):
    if status == "Incomplete":
        return "red"
    elif status == "In Progress":
        return "gold"
    elif status == "Complete":
        return "green"
    return "black"

def session_date(item):
    try:
        return datetime.strptime(item["date"], "%m-%d-%Y")
    except ValueError:
        return datetime.max

def overdue_assignment(item):
    try:
        due_date = datetime.strptime(item["due_date"], "%m-%d-%Y").date()
        return due_date < date.today() and item["status"] != "Complete"
    except ValueError:
        return False

def refresh_dashboard():
    for frame in (assignments_content_frame, sessions_content_frame):
        for widget in frame.winfo_children():
            widget.destroy()

    assignments.sort(key=assignment_date)
    sessions.sort(key=session_date)
    

    for item in assignments:
        if not item["subject"] and not item["due_date"] and not item["priority"]:
            assignment_text = item["title"] + " — " + item["status"]
        else:
            assignment_text = (
                item["title"]
                + " — Subject: " + (item["subject"] or "None")
                + " — Due: " + (item["due_date"] or "No due date")
                + " — Priority: " + (item["priority"] or "None")
                + " — " + item["status"]
            )  

        row_frame = Frame(assignments_content_frame)
        row_frame.pack(anchor="w")

        info_text = assignment_text.rsplit(" — ", 1)[0] + " — "
        if overdue_assignment(item):
            info_text += "OVERDUE — "
            
        info_label = Label(row_frame, text=info_text)
        info_label.pack(side="left")

        status_label = Label(
            row_frame,
            text=item["status"],
            fg=status_color(item["status"])
        )
        status_label.pack(side="left")

        button_frame = Frame(assignments_content_frame)
        button_frame.pack()

        edit_button = Button(button_frame, text="Edit", command=lambda selected_item=item: edit_assignment(selected_item))
        edit_button.pack(side="left", padx=5)

        delete_button = Button(button_frame, text="Delete", command=lambda selected_item=item: delete_assignment(selected_item))
        delete_button.pack(side="left", padx=5)

    for item in sessions:
        if not item["date"] and item["completed_time"] == 0:
            session_text = (
                item["title"]
                + " — " + str(item["planned_time"])
                + " minutes — " + item["status"]
            )
        else:
            session_text = (
                item["title"]
                + " — Date: " + (item["date"] or "No date")
                + " — Planned: " + str(item["planned_time"]) + " minutes"
                + " — Completed: " + str(item["completed_time"]) + " minutes"
                + " — " + item["status"]
            )


        row_frame = Frame(sessions_content_frame)
        row_frame.pack(anchor="w")

        info_text = session_text.rsplit(" — ", 1)[0] + " — "
        info_label = Label(row_frame, text=info_text)
        info_label.pack(side="left")

        status_label = Label(
            row_frame,
            text=item["status"],
            fg=status_color(item["status"])
        )
        status_label.pack(side="left")

        button_frame = Frame(sessions_content_frame)
        button_frame.pack()

        edit_button = Button(button_frame, text="Edit", command=lambda selected_item=item: edit_session(selected_item))
        edit_button.pack(side="left", padx=5)

        delete_button = Button(button_frame, text="Delete", command=lambda selected_item=item: delete_session(selected_item))
        delete_button.pack(side="left", padx=5)

def edit_assignment(item):
    edit_window = Toplevel()
    edit_window.title("Edit Assignment")

    label1 = Label(edit_window, text="Title:")
    label1.pack()
    entry1 = Entry(edit_window)
    entry1.pack()
    entry1.insert(0, item["title"])

    label2 = Label(edit_window, text="Subject:")
    label2.pack()
    entry2 = Entry(edit_window)
    entry2.pack()
    entry2.insert(0, item["subject"])

    label3 = Label(edit_window, text="Due date (MM-DD-YYYY):")
    label3.pack()
    entry3 = Entry(edit_window)
    entry3.pack()
    entry3.insert(0, item["due_date"])

    label4 = Label(edit_window, text="Priority:")
    label4.pack()
    entry4 = Combobox(edit_window, values=priority, state="readonly")
    entry4.pack()
    entry4.set(item["priority"])

    label5 = Label(edit_window, text="Status:")
    label5.pack()
    entry5 = Combobox(edit_window, values=status, state="readonly")
    entry5.pack()
    entry5.set(item["status"])

    def save_assignment():

        assignment = {
        "title": entry1.get(),
        "subject": entry2.get(),
        "due_date": entry3.get(),
        "priority": entry4.get(),
        "status": entry5.get()
        }

        database_save_assignment(assignment)
        assignments.append(assignment)
        item["title"] = entry1.get()
        item["subject"] = entry2.get()
        item["due_date"] = entry3.get()
        item["priority"] = entry4.get()
        item["status"] = entry5.get()

        refresh_dashboard()
        edit_window.destroy()

    button1 = Button(edit_window, text="Save", command=save_assignment)
    button1.pack()
    

    edit_window.update_idletasks()
    x = (edit_window.winfo_screenwidth() - edit_window.winfo_width()) // 2
    y = (edit_window.winfo_screenheight() - edit_window.winfo_height()) // 2
    edit_window.geometry(f"+{x}+{y}")

def delete_assignment(item):
    assignments.remove(item)
    refresh_dashboard()

def add_assignment():
    add_window = Toplevel()
    add_window.title("Add Assignment")

    label1 = Label(add_window, text="Title:")
    label1.pack()
    entry1 = Entry(add_window)
    entry1.pack()

    label2 = Label(add_window, text="Subject:")
    label2.pack()
    entry2 = Entry(add_window)
    entry2.pack()

    label3 = Label(add_window, text="Due date (MM-DD-YYYY):")
    label3.pack()
    entry3 = Entry(add_window)
    entry3.pack()

    label4 = Label(add_window, text="Priority:")
    label4.pack()
    entry4 = Combobox(add_window, values=priority, state="readonly")
    entry4.pack()
    entry4.set("Medium")

    label5 = Label(add_window, text="Status:")
    label5.pack()
    entry5 = Combobox(add_window, values=status, state="readonly")
    entry5.pack()
    entry5.set("Incomplete")

    def save_assignment():
        assignment = {
            "title": entry1.get(),
            "subject": entry2.get(),
            "due_date": entry3.get(),
            "priority": entry4.get(),
            "status": entry5.get()
            }

        database_save_assignment(assignment)
        assignments.append(assignment)

        refresh_dashboard()
        add_window.destroy()

    button1 = Button(add_window, text="Add", command=save_assignment)
    button1.pack()

    add_window.update_idletasks()
    x = (add_window.winfo_screenwidth() - add_window.winfo_width()) // 2
    y = (add_window.winfo_screenheight() - add_window.winfo_height()) // 2
    add_window.geometry(f"+{x}+{y}")


def edit_session(item):
    edit_window = Toplevel()
    edit_window.title("Edit Study Session")

    label1 = Label(edit_window, text="Title:")
    label1.pack()
    entry1 = Entry(edit_window)
    entry1.pack()
    entry1.insert(0, item["title"])

    label2 = Label(edit_window, text="Date (MM-DD-YYYY):")
    label2.pack()
    entry2 = Entry(edit_window)
    entry2.pack()
    entry2.insert(0, item["date"])

    label3 = Label(edit_window, text="Planned time (minutes):")
    label3.pack()
    entry3 = Entry(edit_window)
    entry3.pack()
    entry3.insert(0, str(item["planned_time"]))

    label4 = Label(edit_window, text="Completed time (minutes):")
    label4.pack()
    entry4 = Entry(edit_window)
    entry4.pack()
    entry4.insert(0, str(item["completed_time"]))

    label5 = Label(edit_window, text="Status:")
    label5.pack()
    entry5 = Combobox(edit_window, values=status, state="readonly")
    entry5.pack()
    entry5.set(item["status"])

    def save_session():
        try:
            planned_time = int(entry3.get() or 0)
            completed_time = int(entry4.get() or 0)
        except ValueError:
            messagebox.showerror(
            "Invalid Time",
            "Planned Time and Completed Time must be whole numbers."
            )
            return
        item["title"] = entry1.get()
        item["date"] = entry2.get()
        item["planned_time"] = int(entry3.get() or 0)
        item["completed_time"] = int(entry4.get() or 0)
        item["status"] = entry5.get()

        try:
            database_save_session(session)

        except ValueError:
            messagebox.showerror(
            "Invalid Date",
            "Please enter the date in MM-DD-YYYY format."
        )

        refresh_dashboard()
        edit_window.destroy()

    button1 = Button(edit_window, text="Save", command=save_session)
    button1.pack()

    edit_window.update_idletasks()
    x = (edit_window.winfo_screenwidth() - edit_window.winfo_width()) // 2
    y = (edit_window.winfo_screenheight() - edit_window.winfo_height()) // 2
    edit_window.geometry(f"+{x}+{y}")

def delete_session(item):
    sessions.remove(item)
    refresh_dashboard()

def add_session():
    add_window = Toplevel()
    add_window.title("Add Study Session")

    label1 = Label(add_window, text="Title:")
    label1.pack()
    entry1 = Entry(add_window)
    entry1.pack()

    label2 = Label(add_window, text="Date (MM-DD-YYYY):")
    label2.pack()
    entry2 = Entry(add_window)
    entry2.pack()

    label3 = Label(add_window, text="Planned time (minutes):")
    label3.pack()
    entry3 = Entry(add_window)
    entry3.pack()

    label4 = Label(add_window, text="Completed time (minutes):")
    label4.pack()
    entry4 = Entry(add_window)
    entry4.pack()

    label5 = Label(add_window, text="Status:")
    label5.pack()
    entry5 = Combobox(add_window, values=status, state="readonly")
    entry5.pack()
    entry5.set("Incomplete")

    def save_session():
        try:
            planned_time = int(entry3.get() or 0)
            completed_time = int(entry4.get() or 0)
        except ValueError:
            messagebox.showerror(
            "Invalid Time",
            "Planned Time and Completed Time must be whole numbers."
            )
            return
        
        session = {
            "title": entry1.get(),
            "date": entry2.get(),
            "planned_time": int(entry3.get()or 0),
            "completed_time": int(entry4.get()or 0),
            "status": entry5.get()
        }

        try:
            database_save_session(session)
        except ValueError:
            messagebox.showerror(
            "Invalid Date",
            "Please enter the date in MM-DD-YYYY format."
        )
            return
    
        sessions.append(session)
        refresh_dashboard()
        add_window.destroy()

    button1 = Button(add_window, text="Add", command=save_session)
    button1.pack()

    add_window.update_idletasks()
    x = (add_window.winfo_screenwidth() - add_window.winfo_width()) // 2
    y = (add_window.winfo_screenheight() - add_window.winfo_height()) // 2
    add_window.geometry(f"+{x}+{y}")

# Main Window
window = Tk()
window.title("Study Planner")
window.geometry("1000x1200")
window.configure(background="white")
window.option_add("*Background", "white")
window.option_add("*Foreground", "black")

# Frames
assignments_frame = Frame(window)
sessions_frame = Frame(window)
assignments_button_frame = Frame(assignments_frame)
sessions_button_frame = Frame(sessions_frame)
assignments_content_frame = LabelFrame(
    assignments_frame,
    text="Assignments",
    padx=10,
    pady=10,
    bd=5,
    relief="solid"
)
sessions_content_frame = LabelFrame(
    sessions_frame,
    text="Study Sessions",
    padx=10,
    pady=10,
    bd=5,
    relief="solid"
)

# Frame Labels
assignments_label = Label(assignments_frame, text="Assignments", font=("", 16))
sessions_label = Label(sessions_frame, text="Study Sessions", font=("", 16))

# Assignment Add Button
button_add_assignment = Button(
    assignments_button_frame,
    text="Add Assignment",
    command=add_assignment
)

# Session Add Button
button_add_session = Button(
    sessions_button_frame,
    text="Add Study Session",
    command=add_session
)

# Pack frames into window
assignments_frame.pack(side=TOP)
sessions_frame.pack(side=TOP)

# Pack widgets into frames
assignments_label.pack()
assignments_button_frame.pack()
button_add_assignment.pack()
assignments_content_frame.pack()

sessions_label.pack()
sessions_button_frame.pack()
button_add_session.pack()
sessions_content_frame.pack()


# Placeholder data (for backend)
assignments.append({
    "title": "Read pp. 60 - 120",
    "subject": "Biology",
    "due_date": "12-12-2026",
    "priority": "Medium",
    "status": "Incomplete"
})

assignments.append({
    "title": "Finish lab",
    "subject": "Biology",
    "due_date": "12-12-2026",
    "priority": "High",
    "status": "In Progress"
})

sessions.append({
    "title": "Calc review",
    "date": "12-12-2026",
    "planned_time": 30,
    "completed_time": 0,
    "status": "Incomplete"
})

refresh_dashboard()

# Start loop
window.mainloop()
