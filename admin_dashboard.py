import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_URL = "http://127.0.0.1:8000/api/employees/"

class AdminDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Admin Dashboard - Employee Management System")
        self.root.geometry("780x500")
        self.root.configure(bg="#EAF4F4")
        self.selected_id = None

        header = tk.Label(root, text="EMPLOYEE ADMIN DASHBOARD (API CONNECTED)", font=("Arial", 16, "bold"), bg="#176B87", fg="white", pady=12)
        header.pack(fill="x")

        form_frame = tk.Frame(root, bg="#EAF4F4", pady=10)
        form_frame.pack(fill="x", padx=20)

        tk.Label(form_frame, text="Name:", bg="#EAF4F4", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.name_entry = tk.Entry(form_frame, width=25)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Position:", bg="#EAF4F4", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.pos_entry = tk.Entry(form_frame, width=25)
        self.pos_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Department:", bg="#EAF4F4", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.dept_entry = tk.Entry(form_frame, width=25)
        self.dept_entry.grid(row=1, column=1, padx=5, pady=5)

        self.active_var = tk.BooleanVar(value=True)
        tk.Checkbutton(form_frame, text="Active Status", variable=self.active_var, bg="#EAF4F4", font=("Arial", 10, "bold")).grid(row=1, column=2, columnspan=2, sticky="w", padx=5)

        btn_frame = tk.Frame(root, bg="#EAF4F4", pady=5)
        btn_frame.pack()

        tk.Button(btn_frame, text="ADD EMPLOYEE", command=self.add_employee, bg="#2E8B57", fg="white", font=("Arial", 10, "bold"), width=16).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="UPDATE SELECTED", command=self.update_employee, bg="#176B87", fg="white", font=("Arial", 10, "bold"), width=16).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="DELETE SELECTED", command=self.delete_employee, bg="#D9534F", fg="white", font=("Arial", 10, "bold"), width=16).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="REFRESH DATA", command=self.load_employees, bg="#555555", fg="white", font=("Arial", 10, "bold"), width=15).grid(row=0, column=3, padx=5)

        tree_frame = tk.Frame(root, padx=20, pady=10, bg="#EAF4F4")
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Name", "Position", "Department", "Status")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        self.load_employees()

    def load_employees(self):
        try:
            res = requests.get(API_URL, timeout=3)
            if res.status_code == 200:
                for row in self.tree.get_children():
                    self.tree.delete(row)
                for emp in res.json().get("employees", []):
                    status = "Active" if emp["is_active"] else "Inactive"
                    self.tree.insert("", "end", values=(emp["id"], emp["name"], emp["position"], emp["department"], status))
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Connection Error", "Cannot connect to Django Server! Make sure 'python manage.py runserver' is running.")

    def add_employee(self):
        payload = {
            "name": self.name_entry.get().strip(),
            "position": self.pos_entry.get().strip(),
            "department": self.dept_entry.get().strip() or "Operations",
            "is_active": self.active_var.get()
        }
        if not payload["name"] or not payload["position"]:
            messagebox.showwarning("Input Error", "Name and Position are required.")
            return
        res = requests.post(API_URL, json=payload)
        if res.status_code == 201:
            messagebox.showinfo("Success", "Employee added via API!")
            self.clear_form()
            self.load_employees()

    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.selected_id = values[0]
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.pos_entry.delete(0, tk.END)
            self.pos_entry.insert(0, values[2])
            self.dept_entry.delete(0, tk.END)
            self.dept_entry.insert(0, values[3])
            self.active_var.set(values[4] == "Active")

    def update_employee(self):
        if not self.selected_id:
            messagebox.showwarning("Selection Error", "Select an employee from the table first.")
            return
        payload = {
            "name": self.name_entry.get().strip(),
            "position": self.pos_entry.get().strip(),
            "department": self.dept_entry.get().strip(),
            "is_active": self.active_var.get()
        }
        res = requests.put(f"{API_URL}{self.selected_id}/", json=payload)
        if res.status_code == 200:
            messagebox.showinfo("Updated", "Employee updated via API!")
            self.clear_form()
            self.load_employees()

    def delete_employee(self):
        if not self.selected_id:
            messagebox.showwarning("Selection Error", "Select an employee to delete.")
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?"):
            res = requests.delete(f"{API_URL}{self.selected_id}/")
            if res.status_code == 200:
                messagebox.showinfo("Deleted", "Employee removed from database.")
                self.clear_form()
                self.load_employees()

    def clear_form(self):
        self.selected_id = None
        self.name_entry.delete(0, tk.END)
        self.pos_entry.delete(0, tk.END)
        self.dept_entry.delete(0, tk.END)
        self.active_var.set(True)

if __name__ == "__main__":
    root = tk.Tk()
    app = AdminDashboard(root)
    root.mainloop()