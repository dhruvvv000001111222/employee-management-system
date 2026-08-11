import tkinter as tk
from tkinter import messagebox

from employee import open_employee
from view_employee import ViewEmployee
from search_Employee import SearchEmployee
from update_employee import UpdateEmployee
from delete_employee import DeleteEmployee


class Dashboard:

    def __init__(self, root):

        self.root = root

        # ================= MAIN FRAME =================

        self.frame = tk.Frame(
            root,
            bg="#F5F7FA"
        )

        self.frame.pack(
            fill="both",
            expand=True
        )

        # ================= TITLE =================

        tk.Label(
            self.frame,
            text="EMPLOYEE MANAGEMENT SYSTEM",
            font=("Segoe UI", 24, "bold"),
            bg="#F5F7FA",
            fg="#0D6EFD"
        ).pack(pady=20)

        # ================= SIDEBAR =================

        sidebar = tk.Frame(
            self.frame,
            bg="#212529",
            width=220
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        sidebar.pack_propagate(False)

        # ================= MENU TITLE =================

        tk.Label(
            sidebar,
            text="MENU",
            bg="#212529",
            fg="white",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=20)

        # ================= BUTTON STYLE =================

        btn = {
            "font": ("Segoe UI", 12, "bold"),
            "bg": "#0D6EFD",
            "fg": "white",
            "width": 20,
            "height": 2,
            "bd": 0,
            "cursor": "hand2"
        }

        # ================= ADD EMPLOYEE =================

        tk.Button(
            sidebar,
            text="➕ Add Employee",
            command=lambda: open_employee(self.root),
            **btn
        ).pack(pady=8)

        # ================= VIEW EMPLOYEE =================

        tk.Button(
            sidebar,
            text="👀 View Employee",
            command=lambda: ViewEmployee(self.root),
            **btn
        ).pack(pady=8)

        # ================= SEARCH EMPLOYEE =================

        tk.Button(
            sidebar,
            text="🔍 Search Employee",
            command=lambda: SearchEmployee(self.root),
            **btn
        ).pack(pady=8)

        # ================= UPDATE EMPLOYEE =================

        tk.Button(
            sidebar,
            text="✏️ Update Employee",
            command=lambda: UpdateEmployee(self.root),
            **btn
        ).pack(pady=8)

        # ================= DELETE EMPLOYEE =================

        tk.Button(
            sidebar,
            text="❌ Delete Employee",
            command=lambda: DeleteEmployee(self.root),
            **btn
        ).pack(pady=8)

        # ================= LOGOUT =================

        tk.Button(
            sidebar,
            text="🚪 Logout",
            command=self.logout,
            bg="#DC3545",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            width=20,
            height=2,
            bd=0,
            cursor="hand2"
        ).pack(
            side="bottom",
            pady=20
        )

        # ================= CONTENT =================

        content = tk.Frame(
            self.frame,
            bg="#F5F7FA"
        )

        content.pack(
            fill="both",
            expand=True
        )

        # ================= WELCOME =================

        tk.Label(
            content,
            text="Welcome Admin",
            font=("Segoe UI", 28, "bold"),
            bg="#F5F7FA",
            fg="#212529"
        ).pack(pady=40)

        tk.Label(
            content,
            text="Dashboard Loaded Successfully ✅",
            font=("Segoe UI", 16),
            bg="#F5F7FA",
            fg="green"
        ).pack()


    # ==================================================
    # LOGOUT
    # ==================================================

    def logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:

            self.frame.destroy()

            from login import LoginPage

            LoginPage(self.root)