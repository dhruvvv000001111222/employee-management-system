import tkinter as tk
from tkinter import ttk, messagebox
from database import db


class EmployeePage:

    def __init__(self, root):

        self.root = tk.Toplevel(root)
        self.root.title("Add Employee")
        self.root.geometry("900x650")
        self.root.configure(bg="#F5F7FA")
        self.root.resizable(False, False)

        # ================= TITLE =================

        tk.Label(
            self.root,
            text="ADD EMPLOYEE",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7FA",
            fg="#0D6EFD"
        ).pack(pady=20)

        # ================= FORM =================

        form = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )

        form.pack(
            padx=30,
            pady=10,
            fill="both",
            expand=True
        )

        # ================= VARIABLES =================

        self.name = tk.StringVar()
        self.mobile = tk.StringVar()
        self.email = tk.StringVar()
        self.department = tk.StringVar()
        self.designation = tk.StringVar()
        self.salary = tk.StringVar()

        # ================= LEFT =================

        left = tk.Frame(
            form,
            bg="white"
        )

        left.pack(
            side="left",
            padx=30,
            pady=20
        )

        def field(text, row):

            tk.Label(
                left,
                text=text,
                bg="white",
                font=("Segoe UI", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                pady=12
            )

        field("Full Name", 0)

        tk.Entry(
            left,
            textvariable=self.name,
            width=30
        ).grid(row=0, column=1)

        field("Mobile", 1)

        tk.Entry(
            left,
            textvariable=self.mobile,
            width=30
        ).grid(row=1, column=1)

        field("Email", 2)

        tk.Entry(
            left,
            textvariable=self.email,
            width=30
        ).grid(row=2, column=1)

        # ================= RIGHT =================

        right = tk.Frame(
            form,
            bg="white"
        )

        right.pack(
            side="right",
            padx=30,
            pady=20
        )

        def field2(text, row):

            tk.Label(
                right,
                text=text,
                bg="white",
                font=("Segoe UI", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                pady=12
            )

        field2("Department", 0)

        ttk.Combobox(
            right,
            textvariable=self.department,
            values=[
                "HR",
                "IT",
                "Sales",
                "Accounts",
                "Marketing"
            ],
            width=27,
            state="readonly"
        ).grid(row=0, column=1)

        field2("Designation", 1)

        tk.Entry(
            right,
            textvariable=self.designation,
            width=30
        ).grid(row=1, column=1)

        field2("Salary", 2)

        tk.Entry(
            right,
            textvariable=self.salary,
            width=30
        ).grid(row=2, column=1)

        field2("Address", 3)

        self.address = tk.Text(
            right,
            width=23,
            height=5
        )

        self.address.grid(
            row=3,
            column=1
        )

        # ================= BUTTONS =================

        btn_frame = tk.Frame(
            self.root,
            bg="#F5F7FA"
        )

        btn_frame.pack(pady=20)

        # SAVE
        tk.Button(
            btn_frame,
            text="SAVE",
            width=15,
            bg="#198754",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.save_employee
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        # RESET
        tk.Button(
            btn_frame,
            text="RESET",
            width=15,
            bg="#FFC107",
            fg="black",
            font=("Segoe UI", 11, "bold"),
            command=self.reset
        ).grid(
            row=0,
            column=1,
            padx=10
        )

        # CLOSE
        tk.Button(
            btn_frame,
            text="CLOSE",
            width=15,
            bg="#DC3545",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.root.destroy
        ).grid(
            row=0,
            column=2,
            padx=10
        )

    # ==================================================
    # SAVE EMPLOYEE
    # ==================================================

    def save_employee(self):

        name = self.name.get().strip()
        mobile = self.mobile.get().strip()
        email = self.email.get().strip()
        department = self.department.get().strip()
        designation = self.designation.get().strip()
        salary = self.salary.get().strip()
        address = self.address.get("1.0", "end").strip()

        # Validation

        if not name:
            messagebox.showwarning(
                "Required",
                "Please enter employee name."
            )
            return

        if not mobile:
            messagebox.showwarning(
                "Required",
                "Please enter mobile number."
            )
            return

        if not email:
            messagebox.showwarning(
                "Required",
                "Please enter email."
            )
            return

        if not department:
            messagebox.showwarning(
                "Required",
                "Please select department."
            )
            return

        if not designation:
            messagebox.showwarning(
                "Required",
                "Please enter designation."
            )
            return

        if not salary:
            messagebox.showwarning(
                "Required",
                "Please enter salary."
            )
            return

        # Salary validation

        try:
            salary = float(salary)

        except ValueError:
            messagebox.showerror(
                "Invalid Salary",
                "Salary must be a number."
            )
            return

        # Save to database

        try:

            db.add_employee(
                name,
                mobile,
                email,
                department,
                designation,
                salary,
                address
            )

            messagebox.showinfo(
                "Success",
                "Employee added successfully!"
            )

            self.reset()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.name.set("")
        self.mobile.set("")
        self.email.set("")
        self.department.set("")
        self.designation.set("")
        self.salary.set("")

        self.address.delete(
            "1.0",
            "end"
        )


# ==================================================
# OPEN EMPLOYEE PAGE
# ==================================================

def open_employee(root):

    EmployeePage(root)