import tkinter as tk
from tkinter import ttk, messagebox
from database import db


class DeleteEmployee:

    def __init__(self, root):

        self.root = tk.Toplevel(root)
        self.root.title("Delete Employee")
        self.root.geometry("1100x600")
        self.root.configure(bg="#F5F7FA")

        # ================= TITLE =================

        tk.Label(
            self.root,
            text="DELETE EMPLOYEE",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7FA",
            fg="#DC3545"
        ).pack(pady=20)

        # ================= SEARCH =================

        search_frame = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )

        search_frame.pack(
            padx=30,
            pady=10,
            fill="x"
        )

        tk.Label(
            search_frame,
            text="Employee ID:",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack(
            side="left",
            padx=15,
            pady=15
        )

        self.id_var = tk.StringVar()

        tk.Entry(
            search_frame,
            textvariable=self.id_var,
            width=15,
            font=("Segoe UI", 11)
        ).pack(
            side="left",
            padx=10
        )

        tk.Button(
            search_frame,
            text="DELETE",
            width=12,
            bg="#DC3545",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.delete
        ).pack(
            side="left",
            padx=10
        )

        tk.Button(
            search_frame,
            text="SHOW ALL",
            width=12,
            bg="#198754",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.load_data
        ).pack(
            side="left",
            padx=10
        )

        # ================= TABLE =================

        table_frame = tk.Frame(
            self.root,
            bg="#F5F7FA"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        scroll_y = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        scroll_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        headings = (
            "ID",
            "Name",
            "Mobile",
            "Email",
            "Department",
            "Designation",
            "Salary",
            "Address"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=headings,
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        scroll_y.config(
            command=self.table.yview
        )

        scroll_x.config(
            command=self.table.xview
        )

        scroll_y.pack(
            side="right",
            fill="y"
        )

        scroll_x.pack(
            side="bottom",
            fill="x"
        )

        self.table.pack(
            fill="both",
            expand=True
        )

        # ================= HEADINGS =================

        for heading in headings:

            self.table.heading(
                heading,
                text=heading
            )

        self.table.column("ID", width=60)
        self.table.column("Name", width=160)
        self.table.column("Mobile", width=140)
        self.table.column("Email", width=220)
        self.table.column("Department", width=130)
        self.table.column("Designation", width=140)
        self.table.column("Salary", width=110)
        self.table.column("Address", width=220)

        # ================= STYLE =================

        style = ttk.Style()

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=35
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold")
        )

        # Load employees
        self.load_data()

    # ==================================================
    # LOAD DATA
    # ==================================================

    def load_data(self):

        try:

            employees = db.get_all_employees()

            for item in self.table.get_children():
                self.table.delete(item)

            for employee in employees:

                self.table.insert(
                    "",
                    "end",
                    values=employee
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ==================================================
    # DELETE
    # ==================================================

    def delete(self):

        emp_id = self.id_var.get().strip()

        if not emp_id:

            messagebox.showwarning(
                "Required",
                "Please enter Employee ID."
            )

            return

        # Check employee exists
        try:

            db.cursor.execute(
                "SELECT * FROM employees WHERE id=?",
                (emp_id,)
            )

            employee = db.cursor.fetchone()

            if employee is None:

                messagebox.showerror(
                    "Not Found",
                    "Employee not found."
                )

                return

            # Confirmation
            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete\n"
                f"Employee: {employee[1]}?"
            )

            if not confirm:
                return

            # Delete
            db.delete_employee(emp_id)

            messagebox.showinfo(
                "Success",
                "Employee deleted successfully!"
            )

            self.id_var.set("")

            self.load_data()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


# ==================================================
# OPEN DELETE WINDOW
# ==================================================

def open_delete(root):

    DeleteEmployee(root)