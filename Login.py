from Signup import __init__
import tkinter as tk
from tkinter import ttk
from Dashboard import  Dashboard, AdminDashboard, DriverDashboard


THEME_BG = "#2b2b2b"
THEME_FG = "#e8e8e8"
THEME_ACCENT = "#4a9eff"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#3c3c3c"
THEME_FONT = ("Verdana", 10)


def apply_theme(root):
    """Apply the project theme as defaults; per-widget options override these."""
    root.configure(bg=THEME_BG)
    root.option_add("*background", THEME_BG)
    root.option_add("*foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)
    root.option_add("*Entry.background", THEME_FIELD_BG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Button.background", THEME_ACCENT)
    root.option_add("*Button.foreground", THEME_ACCENT_FG)
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure(".", background=THEME_BG, foreground=THEME_FG, fieldbackground=THEME_FIELD_BG, font=THEME_FONT)


class Login_win:
    def __init__(self, master):
        root = tk.Toplevel(master)
        self.root = root
        root.title("Login")
        root.geometry("700x380")
        root.geometry(
                f"+{(root.winfo_screenwidth() - 1000) // 2}"
                f"+{(root.winfo_screenheight() - 500) // 2}"
        )
        apply_theme(root)

        self.Login_Text = tk.Label(root, text="Login", font=("Helvetica", 19))
        self.Login_Text.place(x=185, y=10, width=330, height=60)

        self.Log_pg_Button = tk.Button(root, text="Login", command=self.on_Log_pg_Button, bg="#2e3033", font=("Helvetica", 17))
        self.Log_pg_Button.place(x=260, y=230, width=140, height=40)

        self.Admin_Text = tk.Label(root, text="Admin? Click this", font=("Helvetica", 13))
        self.Admin_Text.place(x=100, y=330, width=240, height=30)

        self.Admin_Testing = tk.Button(root, text="Testing", command=self.on_Admin_Testing, bg="#2e3033", font=("Helvetica", 13))
        self.Admin_Testing.place(x=310, y=330, width=110, height=30)

        self.Log_Email = tk.Entry(root)
        self.Log_Email.place(x=185, y=106, width=330, height=30)

        self.Log_Pass = tk.Entry(root)
        self.Log_Pass.place(x=185, y=175, width=330, height=30)

        self.Log_Email_text = tk.Label(root, text="Email", font=("Helvetica", 14))
        self.Log_Email_text.place(x=160, y=70, width=120, height=30)

        self.Log_pass_text = tk.Label(root, text="Password", font=("Helvetica", 14))
        self.Log_pass_text.place(x=170, y=145, width=120, height=30)

    def on_Log_pg_Button(self):
         email = self.Log_Email.get()
         password = self.Log_Pass.get()

         with open("Accounts.txt", "r") as file:
            for line in file:
                
                if not line.strip():
                    continue

                saved_email, saved_username, saved_password, saved_phone = line.strip().split(",")
            #checks for hardcoded driver email and password
            if email == "Driver@gmail.com" and password == "taxiboy86":
                self.root.withdraw()

                self.Driver_Window = tk.Toplevel(self.root)
                self.Driver_Window.geometry("800x380")
                apply_theme(self.Driver_Window)

                self.Driver_Dashboard = DriverDashboard(self.Driver_Window, saved_email, saved_username, saved_password, saved_phone)
                self.Driver_Dashboard.pack(fill="both", expand=True)
                return
            #checks for customer email and password
            elif email == saved_email and password == saved_password:
                self.root.withdraw()

                self.Signup_window = tk.Toplevel(self.root)
                self.Signup_window.geometry("800x380")
                apply_theme(self.Signup_window)

                dashboard = Dashboard(self.Signup_window, saved_email, saved_username, saved_password, saved_phone)
                dashboard.pack(fill="both", expand=True)
            return


    def on_Admin_Testing(self):
        self.root.withdraw()
        self.Admin_Testing_Window = tk.Toplevel(self.root)
        self.Admin_Testing_Page = AdminTesting(self.Admin_Testing_Window)
        self.Admin_Testing_Window.geometry("800x380")
        self.Admin_Testing_Page.pack(fill="both", expand=True)


#enter the admin code to access the main admin page or admin dashboard
class AdminTesting(tk.Frame):
    def __init__(self, master):
        super().__init__(master)

        apply_theme(self)

        self.Admin_Test_Text = tk.Label(self, text="Admin Testing", font=("Helvetica", 19))
        self.Admin_Test_Text.place(x=135, y=10, width=230, height=50)

        self.Admin_Testing_1 = tk.Label(self, text="Please Enter Unique Admin Code", font=("Helvetica", 12))
        self.Admin_Testing_1.place(x=120, y=80, width=270, height=30)

        self.Admin_Test_Enter = tk.Entry(self)
        self.Admin_Test_Enter.place(x=90, y=130, width=330, height=30)

        self.Admin_Testing_But = tk.Button(self, text="Enter", command=self.on_Admin_Testing_But, bg="#2e3033", font=("Helvetica", 14))
        self.Admin_Testing_But.place(x=160, y=190, width=180, height=30)

    #a unique code that only the admins know (check READ ME!.txt to view)
    def on_Admin_Testing_But(self):
        if self.Admin_Test_Enter.get() == "FFXUBERTTRS":

            self.master.withdraw()

            self.Admin_Window = tk.Toplevel(self.master)
            self.Admin_Window.geometry("800x380")

            admin = AdminDashboard(self.Admin_Window)
            admin.pack(fill="both", expand=True)

        else:
            print("no")



if __name__ == "__main__":
    root = tk.Tk()
    root.mainloop()
