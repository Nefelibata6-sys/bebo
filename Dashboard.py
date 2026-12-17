import tkinter as tk
from tkinter import ttk
import time
from tkinter import messagebox
import json
import os
import threading

#themes and colors
THEME_BG = "#2b2b2b"
THEME_FG = "#e8e8e8"
THEME_ACCENT = "#4a9eff"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#3c3c3c"
THEME_FONT = ("Verdana", 10)

#more themes and colors
def apply_theme(root):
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

    style.configure(".", background=THEME_BG, foreground=THEME_FG,
                    fieldbackground=THEME_FIELD_BG, font=THEME_FONT)


hours = 6
min = 58
def clock():
    global hours, min

    while True:
        min = min + 1
        time.sleep(5)

        if min == 60:
            hours = hours + 1
            min = 0
        print(f"{hours:02}:{min:02}", flush=True)

thread = threading.Thread(target=clock)
thread.start()


destinations = ["Couva", "San Fernando", "Port Of Spain", "St. Augustine", "Sangre Grande", "Rio Claro", "Mayaro", "Toco", "Diego Martin"]
#main user dashboard
class Dashboard(tk.Frame):
    def __init__(self, master, email, username, password, phone):
        super().__init__(master, bg=THEME_BG)

        #user information gotten from signup and stored within a text file (Accounts.txt)
        self.saved_email = email
        self.saved_username = username
        self.saved_password = password
        self.saved_phone = phone

        self.root = master
        apply_theme(master)

        self.Dashboard_TTTS = tk.Label(self, text="TTTS", font=("Helvetica", 17))
        self.Dashboard_TTTS.place(x=225, y=10, width=350, height=50)

        self.My_Profile_button = tk.Button(self, text="My Profile", command=self.on_My_Profile_button, bg="#2e3033")
        self.My_Profile_button.place(x=690, y=19, width=96, height=32)

        self.Dashboard_order_but = tk.Button(self, text="Oder Taxi", command=self.on_Dashboard_order_but, bg="#2e3033")
        self.Dashboard_order_but.place(x=7, y=260, width=96, height=32)

        self.Dashboard_Wel_Text = tk.Label(self, text="Welcome Back!", font=("Helvetica", 11))
        self.Dashboard_Wel_Text.place(x=295, y=60, width=210, height=40)

        self.Line = ttk.Separator(self, orient="horizontal")
        self.Line.place(x=0, y=100, width=800, height=20)

        self.Dashboard_Account_Text = tk.Label(self, text="Your Account", font=("Helvetica", 14))
        self.Dashboard_Account_Text.place(x=0, y=120, width=380, height=30)

        self.Destinations_text = tk.Label(self, text="Destinations")
        self.Destinations_text.place(x=50, y=174, width=190, height=26)

        self.Logout_Button = tk.Button(self, text="Logout", command=self.on_Logout_Button, bg="#2e3033", font=("Helvetica", 12))
        self.Logout_Button.place(x=680, y=330, width=96, height=32)

        self.Location_menu = ttk.Combobox(self, values= destinations, state='readonly')
        self.Location_menu.place(x=17, y=210, width=160, height=28)


        self.Location_Selector = tk.Button(self, text="Select Destination?", command=self.on_Location_Selector, bg="#2e3033")
        self.Location_Selector.place(x=190, y=210, width=140, height=30)

    def on_My_Profile_button(self):
        self.pack_forget()
        self.Profile_window = Profile(self.master, self.saved_username, self.saved_email, self.saved_password, self.saved_phone)
        self.Profile_window.pack(fill="both", expand=True)

    def on_Dashboard_order_but(self):
        self.pack_forget()
        self.payment_window =  Payment(self.master, self.saved_username, self.saved_email, self.saved_password, self.saved_phone, self.location)
        self.payment_window.pack(fill="both", expand=True)

    def on_Logout_Button(self):
        from Login import Login_win

        self.root.withdraw()
        self.login_window = Login_win(self.root)

    def on_Location_Selector(self):
        self.location = self.Location_menu.get()
        self.Destinations_text.config(text=f"Destination: {self.location}")

        location = self.Location_menu.get()
        print(location)



#user profile class
class Profile(tk.Frame):
    def __init__(self, master, username, email, password, phone):
        super().__init__(master, bg=THEME_BG)

        self.username = username
        self.email = email
        self.phone = phone
        self.password = password

        self.Profile_Text = tk.Label(self, text="Profile", font=("Helvetica", 18))
        self.Profile_Text.place(x=10, y=11, width=150, height=50)

        self.Pro_User_Text = tk.Label(self, text="Username", font=("Helvetica", 12))
        self.Pro_User_Text.place(x=30, y=120, width=160, height=30)

        self.Pro_User_Text.config(text=f"Username: {username}")

        self.Pro_Email_Text = tk.Label(self, text="Email", font=("Helvetica", 12))
        self.Pro_Email_Text.place(x=30, y=170, width=180, height=30)

        self.Pro_Email_Text.config(text=f"Email: {email}")

        self.Pro_Phone_Text = tk.Label(self, text="Phone Number", font=("Helvetica", 12))
        self.Pro_Phone_Text.place(x=30, y=210, width=180, height=30)

        self.Pro_Phone_Text.config(text=f"Phone Number: {phone}")

        self.Pro_Password_Text = tk.Label(self, text="Password", font=("Helvetica", 12))
        self.Pro_Password_Text.place(x=30, y=260, width=180, height=30)

        self.Pro_Password_Text.config(text=f"Password: {password}")

        self.Balance_Text = tk.Label(self, text="Balance: $", font=("Helvetica", 11))
        self.Balance_Text.place(x=600, y=23, width=160, height=26)

        


        self.Profile_Back_Button = tk.Button(self, text="Back", command=self.on_Profile_Back_Button, bg="#2e3033", font=("Helvetica", 14))
        self.Profile_Back_Button.place(x=680, y=330, width=96, height=32)
    
    #back button, goes back to the user dashboard
    def on_Profile_Back_Button(self):
        self.pack_forget()
        self.dashboard =  Dashboard(self.master, self.username, self.email, self.password, self.phone)
        self.dashboard.pack(fill="both", expand=True)


#user frame, order taxi
class Payment(tk.Frame):
    def __init__(self, master, username, email, password, phone, location):
        super().__init__(master)

        self.username = username
        self.email = email
        self.phone = phone
        self.password = password
        self.location = location

        # list of each location and cost (stored in the code itself)
        self.distances = {
        "Couva": {
            "San Fernando": 25,
            "Port Of Spain": 35,
            "St. Augustine": 25,
            "Sangre Grande": 55,
            "Rio Claro": 55,
            "Mayaro": 75,
            "Toco": 100,
            "Diego Martin": 40
        },

        "San Fernando": {
            "Couva": 25,
            "Port Of Spain": 50,
            "St. Augustine": 45,
            "Sangre Grande": 75,
            "Rio Claro": 45,
            "Mayaro": 65,
            "Toco": 120,
            "Diego Martin": 55
       },

        "Port Of Spain": {
            "Couva": 35,
            "San Fernando": 50,
            "St. Augustine": 15,
            "Sangre Grande": 45,
            "Rio Claro": 80,
            "Mayaro": 100,
            "Toco": 90,
            "Diego Martin": 10
        },

        "St. Augustine": {
            "Couva": 25,
            "San Fernando": 45,
            "Port Of Spain": 15,
            "Sangre Grande": 35,
            "Rio Claro": 70,
            "Mayaro": 90,
            "Toco": 80,
            "Diego Martin": 25
        },

        "Sangre Grande": {
            "Couva": 55,
            "San Fernando": 75,
            "Port Of Spain": 45,
            "St. Augustine": 35,
            "Rio Claro": 45,
            "Mayaro": 55,
            "Toco": 35,
            "Diego Martin": 55
        },

        "Rio Claro": {
            "Couva": 55,
            "San Fernando": 45,
            "Port Of Spain": 80,
            "St. Augustine": 70,
            "Sangre Grande": 45,
            "Mayaro": 25,
            "Toco": 80,
            "Diego Martin": 85
        },

        "Mayaro": {
            "Couva": 75,
            "San Fernando": 65,
            "Port Of Spain": 100,
            "St. Augustine": 90,
            "Sangre Grande": 55,
            "Rio Claro": 25,
            "Toco": 100,
            "Diego Martin": 105
        },

        "Toco": {
            "Couva": 100,
            "San Fernando": 120,
            "Port Of Spain": 90,
            "St. Augustine": 80,
            "Sangre Grande": 35,
            "Rio Claro": 80,
            "Mayaro": 100,
            "Diego Martin": 95
        },

        "Diego Martin": {
            "Couva": 40,
            "San Fernando": 55,
            "Port Of Spain": 10,
            "St. Augustine": 25,
            "Sangre Grande": 55,
            "Rio Claro": 85,
            "Mayaro": 105,
            "Toco": 95
        }} 

        
        self.Location_Pick_Text = tk.Label(self, text="Choose your current location", font=("Helvetica", 13))
        self.Location_Pick_Text.place(x=5, y=90, width=310, height=40)

        self.Payment_Order_Taxi = tk.Button(self, text="Order Taxi", command=self.on_Payment_Order_Taxi, bg="#2e3033")
        self.Payment_Order_Taxi.place(x=20, y=330, width=96, height=32)

        self.Payment_Text = tk.Label(self, text="Payment", font=("Helvetica", 16))
        self.Payment_Text.place(x=5, y=10, width=160, height=40)

        self.Current_Location_Menu = ttk.Combobox(self, values= destinations, state='readonly')
        self.Current_Location_Menu.place(x=20, y=130, width=200, height=30)

        self.Current_Location_Text = tk.Label(self, text="Your Current Location:", font=("Helvetica", 13))
        self.Current_Location_Text.place(x=15, y=170, width=320, height=40)

        self.Destination_Text = tk.Label(self, text="Your Destination:", font=("Helvetica", 13))
        self.Destination_Text.place(x=0, y=220, width=350, height=40)
        self.Destination_Text.config(text=f"Your Destination: {self.location}")

        self.Cost_Text = tk.Label(self, text="Cost:", font=("Helvetica", 14))
        self.Cost_Text.place(x=30, y=280, width=190, height=40)

        self.Payment_Back_Button = tk.Button(self, text="Back", command=self.on_Payment_Back_Button, bg="#2e3033", font=("Helvetica", 15))
        self.Payment_Back_Button.place(x=690, y=330, width=96, height=32)

        self.Current_Location_But = tk.Button(self, text="Select Location", command=self.on_Current_Location_But, bg="#2e3033", font=("Helvetica", 11))
        self.Current_Location_But.place(x=256, y=130, width=120, height=30)

    #gets the option from combo box and display cost
    def on_Current_Location_But(self):
            self.current_location =  self.Current_Location_Menu.get()
            self.Current_Location_Text.config(text=f"Destination: {self.current_location}")
            cost = self.distances[self.current_location][self.location]
            self.Cost_Text.config(text=f"Cost: ${cost}")
            print(cost)

        #books taxi and updates json file to show an increase of bookings
    def on_Payment_Order_Taxi(self):
        booking = {
            "booking_id": 1,
            "customer_email": self.email,
            "customer_username": self.username,
            "customer_phone": self.phone,
            "current_location": self.current_location,
            "destination": self.location,
            "hours": hours,
            "min": min,
            "driver_username": "none",
            "status": "Unassigned"}

        #Bookings are stored within a json file and json file updated
        try:
            with open("Bookings.json", "r") as file:
                bookings = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            bookings = []
        if len(bookings) > 0:
            booking["booking_id"] = bookings[-1]["booking_id"] + 1
        bookings.append(booking)

        with open("Bookings.json", "w") as file:
            json.dump(bookings, file, indent=4)
            messagebox.showinfo("Success", "Booking Successful.")


        

    def on_Payment_Back_Button(self):
        self.pack_forget()
        #passing user information through the dashboard 
        self.dashboard =  Dashboard(self.master, self.username, self.email, self.password, self.phone)
        self.dashboard.pack(fill="both", expand=True)


#main admin dashboard
class AdminDashboard(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.root = master

        apply_theme(self)


        self.Sep = ttk.Separator(self, orient="horizontal")
        self.Sep.place(x=0, y=100, width=800, height=20)

        self.Logout_Button_1 = tk.Button(self, text="Logout", command=self.on_Logout_Button_1, bg="#2e3033", font=("Helvetica", 12))
        self.Logout_Button_1.place(x=680, y=330, width=96, height=32)

        self.Admin_Text = tk.Label(self, text="Admin", font=("Helvetica", 21))
        self.Admin_Text.place(x=265, y=35, width=270, height=50)

        self.Assign_Driver_But = tk.Button(self, text="Assign Driver", command=self.on_Assign_Driver_But, bg="#2e3033", font=("Helvetica", 14))
        self.Assign_Driver_But.place(x=365, y=322, width=150, height=40)

        self.Total_Bookings_Num = tk.Label(self, text="0", font=("Helvetica", 22))
        self.Total_Bookings_Num.place(x=10, y=140, width=180, height=50)

        #displays the amount of bookings and unassigned within the admin page
        with open("Bookings.json", "r") as file:
            bookings = json.load(file)

        self.Total_Bookings_Num.config(text=len(bookings))


        self.Unassigned_Num = tk.Label(self, text="0", font=("Helvetica", 22))
        self.Unassigned_Num.place(x=265, y=140, width=180, height=50)

        #increases the value of unassigned bookings and displays it
        unassigned = 0

        for booking in bookings:
            if booking["status"] == "Unassigned":
                unassigned += 1

        self.Unassigned_Num.config(text=unassigned)


        self.Total_Bookings_Text = tk.Label(self, text="Total Bookings", font=("Helvetica", 14))
        self.Total_Bookings_Text.place(x=30, y=200, width=140, height=40)

        self.Unassigned_Text = tk.Label(self, text="Unassigned", font=("Helvetica", 14))
        self.Unassigned_Text.place(x=275, y=200, width=160, height=40)

        self.Admin_Customer_Menu = ttk.Combobox(self, values=[""])
        self.Admin_Customer_Menu.place(x=30, y=250, width=270, height=40)

        self.Admin_Driver_Menu = ttk.Combobox(self, values=["Mark"])
        self.Admin_Driver_Menu.place(x=30, y=310, width=270, height=40)

        #uses the json file to input amount of bookings into the combo boxes
        with open("Bookings.json", "r") as file:
            bookings = json.load(file)

        customer_list = []

        for booking in bookings:
            customer_list.append(booking["customer_username"])

        self.Admin_Customer_Menu["values"] = customer_list
        

        def load_bookings(self):
            with open("Bookings.json", "r") as file:
                bookings = json.load(file)

            booking_list = []

            for booking in bookings:
                booking_list.append(booking["customer_username"])


    def on_Logout_Button_1(self):
        from Login import Login_win

        self.root.withdraw()
        self.login_window = Login_win(self.root)

    def on_Assign_Driver_But(self):
        global unassigned
        with open("Bookings.json", "r") as file:
            bookings = json.load(file)
        for booking in bookings:
            booking["status"] = "Accepted"
        with open("Bookings.json", "w") as file:
            json.dump(bookings, file, indent=4)
        for booking in bookings:
            unassigned -= 1






#admin page where the admin can assign taxis to users
class AdminUserPage(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.root = master

        apply_theme(self)

        self.Admin_Back_Button = tk.Button(self, text="Back", command=self.on_Admin_Back_Button, bg="#2e3033", font=("Helvetica", 15))
        self.Admin_Back_Button.place(x=690, y=330, width=96, height=32)

        self.Admin_Customer_User = tk.Label(self, text="Customer Username:", font=("Helvetica", 12))
        self.Admin_Customer_User.place(x=30, y=140, width=460, height=40)

        self.Customer_Booking = ttk.Combobox(self, values=[""])
        self.Customer_Booking.place(x=50, y=70, width=270, height=40)

        self.Ride_Text = tk.Label(self, text="Location:", font=("Helvetica", 12))
        self.Ride_Text.place(x=30, y=190, width=340, height=40)

        self.Admin_Driver_User = tk.Label(self, text="Driver Username:", font=("Helvetica", 12))
        self.Admin_Driver_User.place(x=30, y=260, width=330, height=40)

        self.Assigned_Text = tk.Label(self, text="Assigned:")
        self.Assigned_Text.place(x=30, y=310, width=340, height=40)



    def on_Admin_Back_Button(self):
        self.pack_forget()

        self.dashboard =  Dashboard(self.master, self.username, self.email, self.password, self.phone)
        self.dashboard.pack(fill="both", expand=True)


#main driver dashboard
class DriverDashboard(tk.Frame):
    def __init__(self, master, email, username, password, phone):
        super().__init__(master)
        self.root = master

        self.username = username
        self.email = email
        self.phone = phone
        self.password = password

        apply_theme(self)

        self.Divider = ttk.Separator(self, orient="horizontal")
        self.Divider.place(x=0, y=100, width=800, height=20)

        self.Logout_Button_1 = tk.Button(self, text="Logout", command=self.on_Logout_Button_1, bg="#2e3033", font=("Helvetica", 12))
        self.Logout_Button_1.place(x=680, y=330, width=96, height=32)

        self.Accept_Trip = tk.Button(self, text="Accept Trip", command=self.on_Accept_Trip, bg="#2e3033", font=("Helvetica", 14))
        self.Accept_Trip.place(x=390, y=290, width=150, height=40)

        self.Total_Bookings_Num = tk.Label(self, text="0", font=("Helvetica", 22))
        self.Total_Bookings_Num.place(x=20, y=140, width=180, height=50)

        self.Total_Bookings_Text = tk.Label(self, text="Current Bookings", font=("Helvetica", 14))
        self.Total_Bookings_Text.place(x=30, y=200, width=180, height=40)

        self.Driver_Sel_Menu = ttk.Combobox(self, values=[""])
        self.Driver_Sel_Menu.place(x=35, y=290, width=270, height=40)


    def on_Logout_Button_1(self):
        from Login import Login_win
        
        self.root.withdraw()
        self.login_window = Login_win(self.root)

    #upon accepting the stored json file is changed to show that the booking is accepted
    def on_Accept_Trip(self):

        with open("Bookings.json", "r") as file:
            bookings = json.load(file)
        for booking in bookings:
            booking["status"] = "Accepted"
        with open("Bookings.json", "w") as file:
            json.dump(bookings, file, indent=4)
        for booking in bookings:
            unassigned -= 1




if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("470x380")
    apply_theme(root)

    dashboard = Dashboard(root)
    dashboard.pack(fill="both", expand=True)

    root.mainloop()
