import tkinter as tk
from tkinter import ttk, messagebox
from database import db


class ViewEmployee:

    def __init__(self, root):

        self.root = tk.Toplevel(root)
        self.root.title("View Employees")
        self.root.geometry("1250x650")
        self.root.configure(bg="#F5F7FA")

        # ================= TITLE =================

        tk.Label(
            self.root,
            text="ALL EMPLOYEES",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7FA",
            fg="#1F4E78"
        ).pack(pady=(25, 15))

        # ================= TABLE FRAME =================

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

        # ================= SCROLLBARS =================

        scroll_y = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        scroll_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        # ================= TABLE COLUMNS =================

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

        # ================= COLUMN WIDTH =================

        self.table.column(
            "ID",
            width=70,
            anchor="center"
        )

        self.table.column(
            "Name",
            width=180,
            anchor="center"
        )

        self.table.column(
            "Mobile",
            width=140,
            anchor="center"
        )

        self.table.column(
            "Email",
            width=230,
            anchor="center"
        )

        self.table.column(
            "Department",
            width=150,
            anchor="center"
        )

        self.table.column(
            "Designation",
            width=150,
            anchor="center"
        )

        self.table.column(
            "Salary",
            width=120,
            anchor="center"
        )

        self.table.column(
            "Address",
            width=250,
            anchor="center"
        )

        # ================= TABLE STYLE =================

        style = ttk.Style()

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=35,
            background="white",
            foreground="black",
            fieldbackground="white"
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold"),
            background="#1F4E78",
            foreground="white"
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#3498DB")
            ],
            foreground=[
                ("selected", "white")
            ]
        )

        # ================= LOAD DATA =================

        self.load_data()

    # ==================================================
    # LOAD EMPLOYEE DATA
    # ==================================================

    def load_data(self):

        try:

            employees = db.get_all_employees()

            # Clear table
            for item in self.table.get_children():

                self.table.delete(item)

            # Insert employees
            for employee in employees:

                self.table.insert(
                    "",
                    "end",
                    values=employee
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                f"Unable to load employees.\n\n{e}"
            )


# ==================================================
# OPEN VIEW EMPLOYEE
# ==================================================

def open_view(root):

    ViewEmployee(root)