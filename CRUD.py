import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("localhost:27017")
db = client.EmployeeData


# Insert
def insert():
    try:
        emp_id = entry_id.get()
        emp_name = entry_name.get()
        emp_age = entry_age.get()
        emp_country = entry_country.get()

        if emp_id and emp_name and emp_age and emp_country:
            db.Employees.insert_one({
                "id": emp_id,
                "name": emp_name,
                "age": emp_age,
                "country": emp_country
            })
            messagebox.showinfo("Success", "Data inserted successfully")
            clear_entries()
        else:
            messagebox.showwarning("Input Error", "All fields are required!")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Read
def read():
    try:
        records = db.Employees.find()
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, "📋 All Employee Records:\n\n")
        for emp in records:
            text_area.insert(tk.END, f"ID: {emp['id']} | Name: {emp['name']} | Age: {emp['age']} | Country: {emp['country']}\n")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Update
def update():
    try:
        emp_name = entry_name.get()
        new_age = entry_age.get()
        new_country = entry_country.get()

        if emp_name:
            result = db.Employees.update_one(
                {"name": emp_name},
                {"$set": {"age": new_age, "country": new_country}}
            )

            if result.modified_count > 0:
                messagebox.showinfo("Success", "Record updated successfully")
                clear_entries()
            else:
                messagebox.showwarning("Not Found", "No matching record found")
        else:
            messagebox.showwarning("Input Error", "Enter Name to update record")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Delete
def delete():
    try:
        emp_name = entry_name.get()
        if emp_name:
            result = db.Employees.delete_many({"name": emp_name})
            if result.deleted_count > 0:
                messagebox.showinfo("Success", "Record(s) deleted successfully")
                clear_entries()
            else:
                messagebox.showwarning("Not Found", "No matching record found")
        else:
            messagebox.showwarning("Input Error", "Enter Name to delete record")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Clear entry fields
def clear_entries():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_country.delete(0, tk.END)


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Employee Database (MongoDB CRUD)")
root.geometry("600x500")
root.resizable(False, False)

# Labels and Entry fields
tk.Label(root, text="Employee ID:").place(x=30, y=30)
entry_id = tk.Entry(root, width=30)
entry_id.place(x=150, y=30)

tk.Label(root, text="Name:").place(x=30, y=70)
entry_name = tk.Entry(root, width=30)
entry_name.place(x=150, y=70)

tk.Label(root, text="Age:").place(x=30, y=110)
entry_age = tk.Entry(root, width=30)
entry_age.place(x=150, y=110)

tk.Label(root, text="Country:").place(x=30, y=150)
entry_country = tk.Entry(root, width=30)
entry_country.place(x=150, y=150)

# Buttons
tk.Button(root, text="Insert", width=12, command=insert).place(x=420, y=30)
tk.Button(root, text="Read", width=12, command=read).place(x=420, y=70)
tk.Button(root, text="Update", width=12, command=update).place(x=420, y=110)
tk.Button(root, text="Delete", width=12, command=delete).place(x=420, y=150)

# Text Area for output
text_area = tk.Text(root, width=70, height=15)
text_area.place(x=30, y=200)

# Run GUI
root.mainloop()
