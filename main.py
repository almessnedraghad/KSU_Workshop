import tkinter
from tkinter import messagebox
import hashlib
import sqlite3
import random
from tkinter import ttk
from datetime import datetime


conn = sqlite3.connect("ksuworkshop.db")
cursor = conn.cursor()
cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS users (
          
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            student_id TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password_hash TEXT NOT NULL
          
        )
        '''
    )
cursor.execute('''
    CREATE TABLE IF NOT EXISTS workshops (
        workshop_id INTEGER PRIMARY KEY,
        name TEXT,
        location TEXT,
        capacity INTEGER,
        date_time TEXT,
        current_bookings INTEGER DEFAULT 0
    )
    ''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS bookings (
        booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        workshop_id INTEGER,
        FOREIGN KEY(student_id) REFERENCES users(student_id),
        FOREIGN KEY(workshop_id) REFERENCES workshops(workshop_id)
    )
    ''')
conn.commit()

admin_password = hashlib.sha256("admin123".encode()).hexdigest()  # Admin password is "admin123"
cursor.execute('''
INSERT OR IGNORE INTO users (first_name, last_name, student_id, email, phone, password_hash)
VALUES ('Admin', 'User', '000000001', 'admin@ksu.edu.sa', '0500000000', ?)
''', (admin_password,))
conn.commit()
conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

class KSUworkShop:
    def __init__(self):
        # main window
        self.main_window = tkinter.Tk()
        self.main_window.title("KSU WorkShop")
        self.main_window.geometry("400x200")

        # to load image icon , if not found exception
        try:
            self.main_window.iconphoto(False, tkinter.PhotoImage(file="ksu_shieldlogo_colour_rgb.png"))
        except Exception as e:
            print(f"Error loading icon: {e}")

        self.top_frame = tkinter.Frame(self.main_window)
        self.middle_frame = tkinter.Frame(self.main_window)

        self.welcomeLabel = tkinter.Label(self.top_frame, text="Welcome to KSU Workshop",  bg= '#AECCE4', font=("Arial", 16))
        self.sign_button = tkinter.Button(self.middle_frame, text="Sign Up", command=self.sign_up_window)
        self.log_button = tkinter.Button(self.middle_frame, text="Log In", command=self.log_in_window)

        self.top_frame.pack(pady=20)
        self.middle_frame.pack(pady=20)
        self.welcomeLabel.pack()
        self.sign_button.pack(side=tkinter.LEFT, padx=10 )
        self.log_button.pack(side=tkinter.RIGHT, padx=10)

        self.main_window.mainloop()

    def sign_up_window(self):
        signup_window = tkinter.Tk()
        signup_window.title("Sign Up")
        signup_window.geometry("600x600")
        tkinter.Label(signup_window, text="Sign Up Window", bg="#AECCE4", font=("Arial", 14)).pack(pady=20)

        self.level1_frame=  tkinter.Frame(signup_window)
        self.level2_frame = tkinter.Frame(signup_window)
        self.level3_frame = tkinter.Frame(signup_window)
        self.level4_frame = tkinter.Frame(signup_window)
        self.level5_frame = tkinter.Frame(signup_window)

        self.prompt_labelFN=tkinter.Label(self.level1_frame, text="First name" , bg="#d6e5f2")
        self.name_entry1=tkinter.Entry(self.level1_frame , width=20 )

        self.prompt_labelLN = tkinter.Label(self.level1_frame, text="Last name" , bg="#d6e5f2")
        self.name_entry2=tkinter.Entry(self.level1_frame , width=20 )

        self.prompt_labelPS = tkinter.Label(self.level2_frame, text="Password" , bg="#d6e5f2")
        self.name_entry3=tkinter.Entry(self.level2_frame , width=20 , show="*")

        self.prompt_labelEM = tkinter.Label(self.level2_frame, text="Email" , bg="#d6e5f2")
        self.name_entry4=tkinter.Entry(self.level2_frame , width=20)

        self.prompt_labelPN = tkinter.Label(self.level3_frame, text="Phone number" , bg="#d6e5f2")
        self.name_entry5=tkinter.Entry(self.level3_frame , width=20)

        self.prompt_labelID = tkinter.Label(self.level3_frame, text="Student ID" , bg="#d6e5f2")
        self.name_entry6=tkinter.Entry(self.level3_frame , width=20)

        self.submit_button=tkinter.Button(self.level4_frame, text="SUBMIT" , command=self.submit)
        self.log_button=tkinter.Button(self.level5_frame, text="LOG IN", command= lambda: self.switch_to_login(signup_window))

        self.level1_frame.pack(pady=20)
        self.level2_frame.pack(pady=20)
        self.level3_frame.pack(pady=20)
        self.level4_frame.pack(pady=20)
        self.level5_frame.pack(pady=20)
        self.prompt_labelFN.pack(pady=20,side=tkinter.LEFT)
        self.name_entry1.pack(pady=20,side=tkinter.LEFT)
        self.prompt_labelLN.pack(pady=20,side=tkinter.LEFT)
        self.name_entry2.pack(pady=20,side=tkinter.LEFT)
        self.prompt_labelPS.pack(pady=20,side=tkinter.LEFT)
        self.name_entry3.pack(pady=20,side=tkinter.LEFT)
        self.prompt_labelEM.pack(pady=20,side=tkinter.LEFT)
        self.name_entry4.pack(pady=20,side=tkinter.LEFT)
        self.prompt_labelPN.pack(pady=20,side=tkinter.LEFT)
        self.name_entry5.pack(pady=20,side=tkinter.LEFT)
        self.prompt_labelID.pack(pady=20,side=tkinter.LEFT)
        self.name_entry6.pack(pady=20,side=tkinter.LEFT)
        self.submit_button.pack(pady=20,side=tkinter.LEFT)
        self.log_button.pack(pady=20,side=tkinter.LEFT)

        signup_window.mainloop()

    def switch_to_login(self , signup_window):
        signup_window.destroy()
        self.log_in_window()

    def log_in_window(self):
        login_window = tkinter.Tk()
        login_window.title("Log In")
        login_window.geometry("400x300")

        tkinter.Label(login_window, text="Log In window",  bg="#AECCE4", font=("Arial", 14)).pack(pady=20)

        tkinter.Label(login_window, text="ID:",  bg="#d6e5f2").pack()
        self.login_id_entry = tkinter.Entry(login_window, width=30)
        self.login_id_entry.pack()

        tkinter.Label(login_window, text="Password:", bg="#d6e5f2").pack()
        self.login_password_entry = tkinter.Entry(login_window, width=30, show="*")
        self.login_password_entry.pack()

        tkinter.Button(login_window, text="LOG IN", command=self.check_login).pack(pady=20)

        login_window.mainloop()

    def submit(self): # validation of sign up window
        first_name = self.name_entry1.get()
        last_name = self.name_entry2.get()
        student_id = self.name_entry6.get()
        email = self.name_entry4.get()
        phone = self.name_entry5.get()
        password = self.name_entry3.get()

        if len(student_id) != 9 or not student_id.isdigit():
            messagebox.showerror("Error", "Student ID must be 9 digits.")
            return
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters.")
            return
        if not email.endswith("@student.ksu.edu.sa"):
            messagebox.showerror("Error", "Email must be in format XXXXX@student.ksu.edu.sa")
            return
        if not phone.startswith("05") or len(phone) != 10:
            messagebox.showerror("Error", "Phone number must be in format 05XXXXXXXX")
            return

        password_hash = hash_password(password)
        try:
            conn = sqlite3.connect("ksuworkshop.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)",(first_name, last_name, student_id, email, phone, password_hash) )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Sign up successful! You can now log in.")

            self.main_window.destroy()
            self.log_in_window()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Student ID or email already exists.")

    def check_login(self):  # validation of log in window
        id = self.login_id_entry.get()
        password = self.login_password_entry.get()
        if len(id) != 9 or not id.isdigit():
            messagebox.showerror("Error", "ID must be 9 digits.")
            return

        hashed_password = hash_password(password)

        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE student_id = ? AND password_hash = ?", (id, hashed_password))
        result = cursor.fetchone()

        if result:
            if id == "000000001" : #user is admin
                if password == "admin123":
                    self.admin_window()
                else:
                    messagebox.showerror("Error", "Incorrect password.")
            else:
                self.student_window()
        else:
            messagebox.showerror("Error", "Invalid ID or password.")
        conn.close()

    def admin_window(self):
        admin_window = tkinter.Tk()
        admin_window.title("Admin")
        admin_window.geometry("500x400")
        tkinter.Label(admin_window, text="Welcome to Admin window" ,bg="#AECCE4", font=("Arial", 16)).pack(pady=20)

        tkinter.Label(admin_window, text="Workshop Name:", bg="#d6e5f2").pack()
        self.workshop_name = tkinter.Entry(admin_window, width=30)
        self.workshop_name.pack()

        tkinter.Label(admin_window, text="Workshop Location:", bg="#d6e5f2").pack()
        self.workshop_location = tkinter.Entry(admin_window, width=30)
        self.workshop_location.pack()

        tkinter.Label(admin_window, text="Workshop Capacity:", bg="#d6e5f2").pack()
        self.workshop_capacity = tkinter.Entry(admin_window, width=30)
        self.workshop_capacity.pack()

        tkinter.Label(admin_window, text="Workshop Date & Time:", bg="#d6e5f2").pack()
        self.workshop_date_time = tkinter.Entry(admin_window, width=30)
        self.workshop_date_time.pack()

        tkinter.Button(admin_window, text="Create Workshop", command=self.create_workshop).pack(pady=10)
        tkinter.Button(admin_window, text="Backup Database", command=self.backup_database).pack(pady=10)
        tkinter.Button(admin_window, text="LOG OUT", command= self.sign_up_window ).pack(pady=10)

    def create_workshop(self):
        name = self.workshop_name.get()
        location = self.workshop_location.get()
        capacity = self.workshop_capacity.get()
        date_time = self.workshop_date_time.get()

        if not name or not location or not capacity.isdigit() or not date_time:
            messagebox.showerror("Error", "Please fill all fields correctly.")
            return

        workshop_id = random.randint(10000, 99999)

        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()
        cursor.execute('''
                INSERT INTO workshops (workshop_id, name, location, capacity, date_time, current_bookings)
                VALUES (?, ?, ?, ?, ?, 0)
            ''', (workshop_id, name, location, int(capacity), date_time))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", f"Workshop created with ID: {workshop_id}")

    def backup_database(self):
        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM workshops")
        rows = cursor.fetchall()
        conn.close()

        with open("workshops_backup.csv", "w", newline="") as file:
            file.write("Workshop ID,Name,Location,Capacity,Date & Time,Current Bookings\n")
            for row in rows:
                file.write(",".join(map(str, row)) + "\n")

        messagebox.showinfo("Success", "Backup saved as workshops_backup.csv")



    def student_window(self):
        student_win = tkinter.Tk()
        student_win.title("Student Window")
        student_win.geometry("700x600")
        tkinter.Label(student_win, text="Welcome to Student window", font=("Arial", 16)).pack(pady=20)

        notebook = ttk.Notebook(student_win)
        notebook.pack(pady=10, expand=True)
        book_tab = tkinter.Frame(notebook, background="#d6e5f2")  # First tab
        view_tab = tkinter.Frame(notebook, background="#d6e5f2")  # Second tab
        notebook.add(book_tab, text="Book a Workshop")
        notebook.add(view_tab, text="View My Workshops")
        notebook.pack(expand=True, fill="both")

        #book tab
        self.book_tab_label = tkinter.Label(book_tab, text="Select a Workshop to Book:" , bg="#d6e5f2" )
        self.book_tab_label.pack(pady=10)

        self.workshop_combobox = ttk.Combobox(book_tab , width= 80)
        self.workshop_combobox.pack(pady=10)

        self.book_button = tkinter.Button(book_tab, text="Book", command=self.book_workshop)
        self.book_button.pack(pady=10)

        self.logout_button_book = tkinter.Button(book_tab, text="Log out", command=self.sign_up_window)
        self.logout_button_book.pack(pady=10)

        #view tab
        self.activeWokshoplable = tkinter.Label(view_tab, text="Your Active Workshops:" , bg="#d6e5f2" )
        self.activeWokshoplable.pack(pady=10)

        self.ActiveWorkshop_labelsFrame = tkinter.Frame(view_tab, bg="#d6e5f2")
        self.ActiveWorkshop_labelsFrame.pack(pady=20, fill="both", expand=True)

        self.AllWorkshop_labelsFrame = tkinter.Frame(view_tab, bg="#d6e5f2")
        self.AllWorkshop_labelsFrame.pack(pady=20, fill="both", expand=True)

        self.show_button = tkinter.Button(view_tab, text="Show Bookings", command=self.show_bookings)
        self.show_button.pack(pady=10)

        self.logout_button_view = tkinter.Button(view_tab, text="Log out", command=self.sign_up_window)
        self.logout_button_view.pack(pady=10)


        self.load_workshops() # to display available workshops in combobox
        self.active_bookings() # to show active bookings in ActiveWorkshop_labelsFrame

    def load_workshops(self):

        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()

        current  = datetime.now()
        current = datetime(current.year, current.month, current.day)
        cursor.execute("SELECT * FROM workshops WHERE datetime(date_time) > ?" , (current,))
        workshops = cursor.fetchall()

        self.workshop_combobox['values'] = [
            f"ID: {workshop[0]} | Name: {workshop[1]} | Location: {workshop[2]} | Date&Time: {workshop[4]} "
            for workshop in workshops]

        conn.close()

    def book_workshop(self):
            selected_workshop = self.workshop_combobox.get()
            workshop_id = int(selected_workshop.split(' | ')[0].replace("ID: ", ""))
            student_id = self.login_id_entry.get()

            conn = sqlite3.connect("ksuworkshop.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM bookings WHERE student_id = ? AND workshop_id = ?", (student_id, workshop_id))
            existing_booking = cursor.fetchone()

            if existing_booking:
                messagebox.showerror("Error", "You have already booked this workshop!")
                self.log_transaction(student_id, selected_workshop, "Failed - Already Booked")
                return

            cursor.execute("SELECT current_bookings, capacity FROM workshops WHERE workshop_id = ?", (workshop_id,))
            workshop = cursor.fetchone()

            if workshop and workshop[0] < workshop[1]:

                cursor.execute("INSERT INTO bookings (student_id, workshop_id) VALUES (?, ?)",
                               (student_id, workshop_id))
                cursor.execute("UPDATE workshops SET current_bookings = current_bookings + 1 WHERE workshop_id = ?",
                               (workshop_id,))
                conn.commit()
                messagebox.showinfo("Success", "Workshop booked successfully!")
                self.log_transaction(student_id, selected_workshop, "Success")

            else:
                messagebox.showerror("Error", "No available spots for this workshop.")
                self.log_transaction(student_id, selected_workshop, "Failed - No Available Spots")

            conn.close()
    def log_transaction(self, student_id, workshop_details, status):
        timestamp = str(datetime.now())

        workshop_info = workshop_details.split(" | ")
        workshop_name = workshop_info[1].replace("Name: ", "")
        workshop_location = workshop_info[2].replace("Location: ", "")
        workshop_datetime = workshop_info[3].replace("Date&Time: ", "")

        with open("transaction.log", "a") as log_file:
            log_file.write(f"{timestamp} | Student ID: {student_id} | Workshop: {workshop_name} | "
                           f"Location: {workshop_location} | Date&Time: {workshop_datetime} | Status: {status}\n")

    def active_bookings(self):
        student_id = self.login_id_entry.get()

        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()

        current = datetime.now()
        current = datetime(current.year, current.month, current.day)

        cursor.execute("""
            SELECT workshops.name, workshops.location, workshops.date_time 
            FROM bookings
            JOIN workshops ON bookings.workshop_id = workshops.workshop_id
            WHERE bookings.student_id = ? AND workshops.date_time > ?
        """, (student_id, current))

        bookings = cursor.fetchall()

        if bookings:
            for workshop in bookings:
                workshop_details = f"Name: {workshop[0]} | Location: {workshop[1]} | Date&Time: {workshop[2]}"
                label = tkinter.Label(self.ActiveWorkshop_labelsFrame, text=workshop_details, bg="#d6e5f2",
                                      font=("Arial", 15))
                label.pack(pady=5)
        else:
            messagebox.showinfo("No Workshops", "You have no active workshops booked.")

        conn.close()


    def show_bookings(self):
        self.AllWorkshopLabel = tkinter.Label( self.AllWorkshop_labelsFrame, text="All Your Workshops:", bg="#d6e5f2")
        self.AllWorkshopLabel.pack(pady=10)

        student_id = self.login_id_entry.get()

        conn = sqlite3.connect("ksuworkshop.db")
        cursor = conn.cursor()

        cursor.execute("""
                SELECT workshops.name, workshops.location, workshops.date_time
                FROM bookings
                JOIN workshops ON bookings.workshop_id = workshops.workshop_id
                WHERE bookings.student_id = ?
            """, (student_id,))

        bookings = cursor.fetchall()

        if bookings:
            for workshop in bookings:
                AllWorkshop_details = f"Name: {workshop[0]} | Location: {workshop[1]} | Date&Time: {workshop[2]}"
                label = tkinter.Label(self.AllWorkshop_labelsFrame, text=AllWorkshop_details, bg="#d6e5f2",
                                      font=("Arial", 15))
                label.pack(pady=5)

        else:
            messagebox.showinfo("No Workshops", "You don't have workshops booked.")

        conn.close()



Object= KSUworkShop()












