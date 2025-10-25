from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, messagebox

# data storage for student info
record_list = [[], [], [], [], []]  # [id, name, course, gwa, subjects]
_edit_index = None  # edit state tracking


# -------------------------------
# 1 add record
def add_record():
    sid = entry_6.get().strip()
    name = entry_4.get().strip()
    course = entry_2.get().strip()
    gwa = entry_5.get().strip()
    subjects = entry_3.get().strip()

    if not (sid and name and course and gwa and subjects):
        messagebox.showerror("Error", "Please fill out every field.")
        return
    try:
        float(gwa)
    except ValueError:
        messagebox.showerror("Error", "GWA must be a number.")
        return
    if not subjects.isdigit():
        messagebox.showerror("Error", "Number of Subjects must be an integer.")
        return
    if sid in record_list[0]:
        messagebox.showerror("Error", "Duplicate Student ID not allowed.")
        return

    record_list[0].append(sid)
    record_list[1].append(name)
    record_list[2].append(course)
    record_list[3].append(gwa)
    record_list[4].append(subjects)

    terminal_log(f" Added: {name} ({sid}) | {course}, {subjects} subjects, GWA {gwa}")
    clear_fields()  

# -------------------------------
# 2 display all the records
def display_all():
    entry_7.config(state="normal")
    entry_7.delete("1.0", "end")
    entry_7.config(state="disabled")

    if not record_list[0]:
        terminal_log("No records found.")
        messagebox.showerror("Error", "No existing records.")
        return

    for i in range(len(record_list[0])):
        terminal_log(f"=== Record {i+1} ===")
        terminal_log(f"Student ID : {record_list[0][i]}")
        terminal_log(f"Name       : {record_list[1][i]}")
        terminal_log(f"Course/Yr/Sec: {record_list[2][i]}")
        terminal_log(f"GWA        : {record_list[3][i]}")
        terminal_log(f"Subjects   : {record_list[4][i]}")
        terminal_log("")

# -------------------------------
# 3 edit record
def edit_record():
    global _edit_index
    sid = entry_6.get().strip()

    if _edit_index is None:
        if not sid:
            messagebox.showerror("Error", "Enter the Student ID to edit.")
            return
        if sid not in record_list[0]:
            messagebox.showerror("Error", "Record not found.")
            return

        idx = record_list[0].index(sid)
        _edit_index = idx

        entry_6.delete(0, "end")
        entry_6.insert(0, record_list[0][idx])
        entry_6.config(state="disabled")
        entry_4.delete(0, "end")
        entry_4.insert(0, record_list[1][idx])
        entry_2.delete(0, "end")
        entry_2.insert(0, record_list[2][idx])
        entry_5.delete(0, "end")
        entry_5.insert(0, record_list[3][idx])
        entry_3.delete(0, "end")
        entry_3.insert(0, record_list[4][idx])

        terminal_log(f"Loaded record {sid} for editing. Change fields, then click 'Edit Record' again to save.")
        return

    # save changes
    name = entry_4.get().strip()
    course = entry_2.get().strip()
    gwa = entry_5.get().strip()
    subjects = entry_3.get().strip()

    if not (name and course and gwa and subjects):
        messagebox.showerror("Error", "Please fill out every field.")
        return
    try:
        float(gwa)
    except ValueError:
        messagebox.showerror("Error", "GWA must be a number.")
        return
    if not subjects.isdigit():
        messagebox.showerror("Error", "Number of Subjects must be an integer.")
        return

    record_list[1][_edit_index] = name
    record_list[2][_edit_index] = course
    record_list[3][_edit_index] = gwa
    record_list[4][_edit_index] = subjects

    terminal_log(f" Updated record {_edit_index+1}: {name} ({record_list[0][_edit_index]})")
    _edit_index = None
    entry_6.config(state="normal")
    clear_fields()

# -------------------------------
# 4 delete record
def delete_record():
    sid = entry_6.get().strip()
    if not sid:
        messagebox.showerror("Error", "Enter Student ID to delete.")
        return
    if sid not in record_list[0]:
        messagebox.showerror("Error", "Record not found.")
        return
    idx = record_list[0].index(sid)
    confirm = messagebox.askyesno("Confirm", f"Delete record for {record_list[1][idx]} ({sid})?")
    if not confirm:
        return
    for lst in record_list:
        del lst[idx]
    terminal_log(f" Deleted record for {sid}")
    clear_fields()

# -------------------------------
# 5 search record by id or name
def search_record():
    sid = entry_6.get().strip()
    name_query = entry_4.get().strip().lower()

    entry_7.config(state="normal")
    entry_7.delete("1.0", "end")
    entry_7.config(state="disabled")

    found = False

    if sid:
        if sid in record_list[0]:
            i = record_list[0].index(sid)
            terminal_log(f"=== Record Found (ID: {sid}) ===")
            terminal_log(f"Name       : {record_list[1][i]}")
            terminal_log(f"Course/Yr/Sec: {record_list[2][i]}")
            terminal_log(f"GWA        : {record_list[3][i]}")
            terminal_log(f"Subjects   : {record_list[4][i]}")
            found = True
        else:
            terminal_log("No record found with that Student ID.")
        return

    if name_query:
        for i, nm in enumerate(record_list[1]):
            if name_query in nm.lower():
                terminal_log(f"=== Record {i+1} (match) ===")
                terminal_log(f"Student ID : {record_list[0][i]}")
                terminal_log(f"Name       : {record_list[1][i]}")
                terminal_log(f"Course/Yr/Sec: {record_list[2][i]}")
                terminal_log(f"GWA        : {record_list[3][i]}")
                terminal_log(f"Subjects   : {record_list[4][i]}")
                terminal_log("")
                found = True
        if not found:
            terminal_log("No matching records found.")
        return

    messagebox.showinfo("Search", "Enter Student ID or Name to search.")

def terminal_log(msg):
    entry_7.config(state="normal")
    entry_7.insert("end", msg + "\n")
    entry_7.see("end")
    entry_7.config(state="disabled")


def clear_fields():
    entry_6.config(state="normal")
    for e in (entry_6, entry_4, entry_2, entry_5, entry_3):
        e.delete(0, "end")

# -------------------------------
#gui for the system

OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"C:\CC104-103\SRMS BTECH\build\assets\frame0")

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

window = Tk()
window.geometry("600x400")
window.configure(bg = "#031647")
window.title("Student Record Management System")

canvas = Canvas(
    window,
    bg = "#031647",
    height = 400,
    width = 600,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)

canvas.place(
    x = 0, 
    y = 0)

canvas.create_rectangle(
    263.0,
    198.0,
    583.0,
    367.0,
    fill="#031647",
    outline="")

canvas.create_rectangle(
    0.0,
    0.0,
    600.0,
    56.0,
    fill="#075A19",
    outline="")

canvas.create_text(
    57.0,
    16.0,
    anchor="nw",
    text="BALIWAG POLYTECHNIC COLLEGE\nSTUDENT INFORMATION SYSTEM",
    fill="#FFFFFF",
    font=("Alexandria ExtraBold", 12 * -1)
    )

image_image_1 = PhotoImage(file=relative_to_assets("image_1.png"))
image_1 = canvas.create_image(28.0,28.0,image=image_image_1)

canvas.create_text(
    18.0,
    72.0,
    anchor="nw",
    text="Student ID:",
    fill="#FFFFFF",
    font=("Alexandria Medium", 12 * -1)
    )

entry_image_6 = PhotoImage(file=relative_to_assets("entry_6.png"))
entry_bg_6 = canvas.create_image(123.5,99.0,image=entry_image_6)
entry_6 = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_6.place(x=23.0,y=90.0,width=201.0,height=16.0)

canvas.create_text(
    18.0,
    123.0,
    anchor="nw",
    text="Name:",
    fill="#FFFFFF",
    font=("Alexandria Medium", 12 * -1)
    )

entry_image_4 = PhotoImage(file=relative_to_assets("entry_4.png"))
entry_bg_4 = canvas.create_image(123.5,149.5,image=entry_image_4)
entry_4 = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_4.place(x=23.0,y=140.0,width=201.0,height=17.0)

canvas.create_text(
    18.0,
    173.0,
    anchor="nw",
    text="Course, Year, & Section:",
    fill="#FFFFFF",
    font=("Alexandria Medium", 12 * -1)
    )

entry_image_2 = PhotoImage(file=relative_to_assets("entry_2.png"))
entry_bg_2 = canvas.create_image(123.5,200.5,image=entry_image_2)
entry_2 = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_2.place(x=23.0,y=191.0,width=201.0,height=17.0)

canvas.create_text(
    18.0,
    224.0,
    anchor="nw",
    text="GWA:",
    fill="#FFFFFF",
    font=("Alexandria Medium", 12 * -1)
    )
    
entry_image_5 = PhotoImage(file=relative_to_assets("entry_5.png"))
entry_bg_5 = canvas.create_image(123.5,251.0,image=entry_image_5)
entry_5 = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_5.place(x=23.0,y=242.0,width=201.0,height=16.0)

canvas.create_text(
    18.0,
    275.0,
    anchor="nw",
    text="Number of Subjects:",
    fill="#FFFFFF",
    font=("Alexandria Medium", 12 * -1)
    )

entry_image_3 = PhotoImage(file=relative_to_assets("entry_3.png"))
entry_bg_3 = canvas.create_image(123.5,301.5,image=entry_image_3)
entry_3 = Entry(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_3.place(x=23.0,y=292.0,width=201.0,height=17.0)

canvas.create_text(
    269.0,
    183.0,
    anchor="nw",
    text="Terminal",
    fill="#FFFFFF",
    font=("Alexandria Regular", 12 * -1)
    )

entry_image_7 = PhotoImage(file=relative_to_assets("entry_7.png"))
entry_bg_7 = canvas.create_image(422.5,282.5,image=entry_image_7)
entry_7 = Text(bd=0,bg="#D9D9D9",fg="#000716",highlightthickness=0)
entry_7.place(x=278.0,y=198.0,width=289.0,height=167.0)
entry_7.config(state="disabled")

# hover effect for button 3
button_image_3 = PhotoImage(file=relative_to_assets("button_3.png"))
button_3 = Button(image=button_image_3,borderwidth=0,highlightthickness=0,command=add_record,relief="flat")
button_3.place(x=18.0,y=325.0,width=211.0,height=40.0)

button_image_hover_3 = PhotoImage(file=relative_to_assets("button_hover_3.png"))

def button_3_hover(e):
    button_3.config(image=button_image_hover_3)

def button_3_leave(e):
    button_3.config(image=button_image_3)

button_3.bind('<Enter>', button_3_hover)
button_3.bind('<Leave>', button_3_leave)

# # hover effect for button 5
button_image_5 = PhotoImage(file=relative_to_assets("button_5.png"))
button_5 = Button(image=button_image_5,borderwidth=0,highlightthickness=0,command=display_all,relief="flat")
button_5.place(x=269.0,y=72.0,width=151.0,height=43.0)

button_image_hover_5 = PhotoImage(file=relative_to_assets("button_hover_5.png"))

def button_5_hover(e):
    button_5.config(image=button_image_hover_5)

def button_5_leave(e):
    button_5.config(image=button_image_5)

button_5.bind('<Enter>', button_5_hover)
button_5.bind('<Leave>', button_5_leave)

# -------------------------------
# hover effect for button 1
button_image_1 = PhotoImage(file=relative_to_assets("button_1.png"))
button_1 = Button(image=button_image_1,borderwidth=0,highlightthickness=0,command=delete_record,relief="flat")
button_1.place(x=269.0,y=127.0,width=151.0,height=43.0)

button_image_hover_1 = PhotoImage(file=relative_to_assets("button_hover_1.png"))

def button_1_hover(e):
    button_1.config(image=button_image_hover_1)

def button_1_leave(e):
    button_1.config(image=button_image_1)

button_1.bind('<Enter>', button_1_hover)
button_1.bind('<Leave>', button_1_leave)

# -------------------------------
# hover effect for button 2
button_image_2 = PhotoImage(file=relative_to_assets("button_2.png"))
button_2 = Button(image=button_image_2,borderwidth=0,highlightthickness=0,command=edit_record,relief="flat")
button_2.place(x=437.0,y=72.0,width=151.0,height=43.0)

button_image_hover_2 = PhotoImage(file=relative_to_assets("button_hover_2.png"))

def button_2_hover(e):
    button_2.config(image=button_image_hover_2)

def button_2_leave(e):
    button_2.config(image=button_image_2)

button_2.bind('<Enter>', button_2_hover)
button_2.bind('<Leave>', button_2_leave)

# hover effect for button 3
button_image_4 = PhotoImage(file=relative_to_assets("button_4.png"))
button_4 = Button(image=button_image_4,borderwidth=0,highlightthickness=0,command=search_record,relief="flat")
button_4.place(x=437.0,y=127.0,width=151.0,height=43.0)

button_image_hover_4 = PhotoImage(file=relative_to_assets("button_hover_4.png"))

def button_4_hover(e):
    button_4.config(image=button_image_hover_4)

def button_4_leave(e):
    button_4.config(image=button_image_4)

button_4.bind('<Enter>', button_4_hover)
button_4.bind('<Leave>', button_4_leave)


canvas.create_text(
    380.0,
    383.0,
    anchor="nw",
    text="@2025 Baliwag Polytechnic College-BSIT 2B",
    fill="#FFFFFF",
    font=("Alexandria Thin", 10 * -1)
    )

window.resizable(False, False)
window.mainloop()