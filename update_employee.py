import tkinter as tk
from tkinter import ttk, messagebox
from database import db


class UpdateEmployee:

    def __init__(self, root):

        self.root = tk.Toplevel(root)
        self.root.title("Update Employee")
        self.root.geometry("900x650")
        self.root.configure(bg="#F5F7FA")
        self.root.resizable(False, False)

        # ================= TITLE =================

        tk.Label(
            self.root,
            text="UPDATE EMPLOYEE",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7FA",
            fg="#0D6EFD"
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
        ).pack(side="left", padx=15, pady=15)

        self.id_var = tk.StringVar()

        tk.Entry(
            search_frame,
            textvariable=self.id_var,
            width=15,
            font=("Segoe UI", 11)
        ).pack(side="left", padx=10)

        tk.Button(
            search_frame,
            text="LOAD",
            width=12,
            bg="#0D6EFD",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.load_employee
        ).pack(side="left", padx=10)

        # ================= FORM =================

        form = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )
        form.pack(
            padx=30,
            pady=15,
            fill="both",
            expand=True
        )

        self.name = tk.StringVar()
        self.mobile = tk.StringVar()
        self.email = tk.StringVar()
        self.department = tk.StringVar()
        self.designation = tk.StringVar()
        self.salary = tk.StringVar()

        # ================= LEFT =================

        left = tk.Frame(form, bg="white")
        left.pack(side="left", padx=30, pady=20)

        def label(text, row):

            tk.Label(
                left,
                text=text,
                bg="white",
                font=("Segoe UI", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                pady=10
            )

        label("Full Name", 0)
        tk.Entry(
            left,
            textvariable=self.name,
            width=30
        ).grid(row=0, column=1)

        label("Mobile", 1)
        tk.Entry(
            left,
            textvariable=self.mobile,
            width=30
        ).grid(row=1, column=1)

        label("Email", 2)
        tk.Entry(
            left,
            textvariable=self.email,
            width=30
        ).grid(row=2, column=1)

        # ================= RIGHT =================

        right = tk.Frame(form, bg="white")
        right.pack(side="right", padx=30, pady=20)

        def label2(text, row):

            tk.Label(
                right,
                text=text,
                bg="white",
                font=("Segoe UI", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                pady=10
            )

        label2("Department", 0)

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

        label2("Designation", 1)

        tk.Entry(
            right,
            textvariable=self.designation,
            width=30
        ).grid(row=1, column=1)

        label2("Salary", 2)

        tk.Entry(
            right,
            textvariable=self.salary,
            width=30
        ).grid(row=2, column=1)

        label2("Address", 3)

        self.address = tk.Text(
            right,
            width=23,
            height=5
        )
        self.address.grid(row=3, column=1)

        # ================= BUTTONS =================

        button_frame = tk.Frame(
            self.root,
            bg="#F5F7FA"
        )
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="UPDATE",
            width=15,
            bg="#198754",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.update
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="RESET",
            width=15,
            bg="#FFC107",
            fg="black",
            font=("Segoe UI", 11, "bold"),
            command=self.reset
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            button_frame,
            text="CLOSE",
            width=15,
            bg="#DC3545",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.root.destroy
        ).grid(row=0, column=2, padx=10)

    # ==================================================
    # LOAD EMPLOYEE
    # ==================================================

    def load_employee(self):

        emp_id = self.id_var.get().strip()

        if not emp_id:
            messagebox.showwarning(
                "Required",
                "Please enter Employee ID."
            )
            return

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

            self.name.set(employee[1])
            self.mobile.set(employee[2])
            self.email.set(employee[3])
            self.department.set(employee[4])
            self.designation.set(employee[5])
            self.salary.set(employee[6])

            self.address.delete("1.0", "end")
            self.address.insert("1.0", employee[7])

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ==================================================
    # UPDATE
    # ==================================================

    def update(self):

        emp_id = self.id_var.get().strip()

        if not emp_id:
            messagebox.showwarning(
                "Required",
                "Please enter Employee ID."
            )
            return

        try:

            salary = float(self.salary.get())

        except ValueError:

            messagebox.showerror(
                "Invalid Salary",
                "Salary must be a number."
            )
            return

        address = self.address.get(
            "1.0",
            "end"
        ).strip()

        try:

            db.update_employee(
                emp_id,
                self.name.get().strip(),
                self.mobile.get().strip(),
                self.email.get().strip(),
                self.department.get().strip(),
                self.designation.get().strip(),
                salary,
                address
            )

            messagebox.showinfo(
                "Success",
                "Employee updated successfully!"
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.id_var.set("")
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


def open_update(root):

    UpdateEmployee(root)