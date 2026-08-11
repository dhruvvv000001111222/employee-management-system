import tkinter as tk
from tkinter import messagebox
from database import db


class LoginPage:

    def __init__(self, root):

        self.root = root

        self.main_frame = tk.Frame(
            self.root,
            bg="#F5F7FA"
        )

        self.main_frame.pack(fill="both", expand=True)

        # ================= LEFT FRAME ================= #

        self.left_frame = tk.Frame(
            self.main_frame,
            bg="#0D6EFD",
            width=500
        )

        self.left_frame.pack(
            side="left",
            fill="y"
        )

        tk.Label(
            self.left_frame,
            text="EMPLOYEE\nMANAGEMENT\nSYSTEM",
            bg="#0D6EFD",
            fg="white",
            font=("Segoe UI", 28, "bold"),
            justify="left"
        ).place(
            x=50,
            y=150
        )

        tk.Label(
            self.left_frame,
            text="Professional Desktop Application\nUsing Python + Tkinter + SQLite",
            bg="#0D6EFD",
            fg="white",
            font=("Segoe UI", 13)
        ).place(
            x=50,
            y=320
        )

        # ================= RIGHT FRAME ================= #

        self.right_frame = tk.Frame(
            self.main_frame,
            bg="white"
        )

        self.right_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            self.right_frame,
            text="Welcome Back",
            bg="white",
            fg="#0D6EFD",
            font=("Segoe UI", 28, "bold")
        ).pack(
            pady=40
        )

        # Username

        tk.Label(
            self.right_frame,
            text="Username",
            bg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=120)

        self.username = tk.Entry(
            self.right_frame,
            font=("Segoe UI", 13),
            width=30
        )

        self.username.pack(pady=10)

        # Password

        tk.Label(
            self.right_frame,
            text="Password",
            bg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=120)

        self.password = tk.Entry(
            self.right_frame,
            show="*",
            font=("Segoe UI", 13),
            width=30
        )

        self.password.pack(pady=10)

        self.show_password = tk.BooleanVar()

        tk.Checkbutton(
            self.right_frame,
            text="Show Password",
            variable=self.show_password,
            bg="white",
            command=self.toggle_password
        ).pack(pady=5)

        self.login_btn = tk.Button(
            self.right_frame,
            text="LOGIN",
            font=("Segoe UI", 13, "bold"),
            bg="#0D6EFD",
            fg="white",
            width=22,
            cursor="hand2",
            command=self.login
        )

        self.login_btn.pack(pady=30)
            # ================= SHOW / HIDE PASSWORD ================= #

    def toggle_password(self):

        if self.show_password.get():
            self.password.config(show="")
        else:
            self.password.config(show="*")


    # ================= LOGIN ================= #

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()

        # Empty Validation
        if username == "" or password == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Username and Password."
            )
            return

        try:

            user = db.check_login(username, password)

            if user:

                messagebox.showinfo(
                    "Success",
                    "Login Successful!"
                )

                # Remove Login Screen
                self.main_frame.destroy()

                # Open Dashboard
                from dashboard import Dashboard

                Dashboard(self.root)

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password."
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ================= CLEAR FIELDS ================= #

    def clear_fields(self):

        self.username.delete(0, tk.END)
        self.password.delete(0, tk.END)


    # ================= ENTER KEY LOGIN ================= #

    def bind_events(self):

        self.root.bind(
            "<Return>",
            lambda event: self.login()
        )