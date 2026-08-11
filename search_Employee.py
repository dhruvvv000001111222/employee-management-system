import tkinter as tk
from tkinter import ttk, messagebox
from database import db


class SearchEmployee:

    def __init__(self, root):

        self.root = tk.Toplevel(root)
        self.root.title("Search Employee")
        self.root.geometry("1100x650")
        self.root.configure(bg="#F5F7FA")

        # ================= TITLE =================

        tk.Label(
            self.root,
            text="SEARCH EMPLOYEE",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7FA",
            fg="#0D6EFD"
        ).pack(pady=20)

        # ================= SEARCH FRAME =================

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
            text="Search:",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack(side="left", padx=15, pady=15)

        self.search_var = tk.StringVar()

        tk.Entry(
            search_frame,
            textvariable=self.search_var,
            width=40,
            font=("Segoe UI", 11)
        ).pack(side="left", padx=10)

        tk.Button(
            search_frame,
            text="SEARCH",
            width=12,
            bg="#0D6EFD",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.search
        ).pack(side="left", padx=10)

        tk.Button(
            search_frame,
            text="SHOW ALL",
            width=12,
            bg="#198754",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.show_all
        ).pack(side="left", padx=10)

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

        scroll_y.config(command=self.table.yview)
        scroll_x.config(command=self.table.xview)

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")

        self.table.pack(
            fill="both",
            expand=True
        )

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

        self.show_all()

    # ================= SEARCH =================

    def search(self):

        keyword = self.search_var.get().strip()

        if not keyword:
            messagebox.showwarning(
                "Search",
                "Please enter name, mobile or email."
            )
            return

        try:

            employees = db.search_employee(keyword)

            self.display_data(employees)

            if not employees:
                messagebox.showinfo(
                    "Search",
                    "No employee found."
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ================= SHOW ALL =================

    def show_all(self):

        try:

            employees = db.get_all_employees()

            self.display_data(employees)

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ================= DISPLAY =================

    def display_data(self, employees):

        for item in self.table.get_children():
            self.table.delete(item)

        for employee in employees:

            self.table.insert(
                "",
                "end",
                values=employee
            )


def open_search(root):

    SearchEmployee(root)