import tkinter as tk
from tkinter import messagebox
from login import LoginPage


class EmployeeManagementSystem:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Employee Management System")

        self.root.geometry("1400x800")

        self.root.configure(bg="#F5F7FA")

        self.root.minsize(1200, 700)

        self.root.iconbitmap(default="")      # Later icon add karenge

        self.show_login()

        self.root.mainloop()

    def show_login(self):
        LoginPage(self.root)


if __name__ == "__main__":
    EmployeeManagementSystem()