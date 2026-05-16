from ast import pattern
from calendar import month
from datetime import datetime, date, time, timedelta 
import email
from html import entities
from logging import root
import tkinter as tk
from tkinter import messagebox
from Entities import Languages
from Services.DoctorServices import doctor_factory, get_available_Days, get_available_months, get_months, get_available_times
from Services.ProcedureServices import  procedure_factory
from Services.SpecializationServices import get_specs as get_specializations
from Services.SpecializationServices import specialization_factory
from data import doctorSchedule_repository
import re
from Services.ResponsibleServices import insert_contact, patient_factory, responsible_factory
from Services.ResponsibleServices import get_credentials_by_email
from Services.ResponsibleServices import get_user_by_email
from data.patient_repository import insert_patient
from Services.ReservationServices import insert_reservation, show_booking_information


def show_booking_screen(root, doc_id, proc_id, day, month, time, email, patient_id, year):
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    slot_start = datetime(year, month, day, int(time.split(":")[0]), int(time.split(":")[1]))
    messagebox.showinfo("Booking", f"Booking appointment on {slot_start.strftime('%Y-%m-%d %H:%M')} for patient ID {patient_id}, Doctor ID: {doc_id}, Procedure ID: {proc_id}")
    booking_id = insert_reservation(doc_id, slot_start, proc_id, patient_id)

    if booking_id is None or booking_id == -1:
        messagebox.showerror("Booking Failed", "Unable to book the appointment. Please try again.")
        show_patients(root, doc_id, proc_id, day, month, time, email, year)
        return
    else:
        booking_info = show_booking_information(booking_id)
        subtitle = tk.Label(
            root,
            text="BOOKING SUCCESSFUL! Booking ID: " + str(booking_id) + "\n" + "Patient name: " + booking_info[0] + " " + booking_info[1] + "\n" + "Booking Date: " + booking_info[2].strftime('%Y-%m-%d %H:%M') + "\n" + "Procedure: " + booking_info[3] + "\n" + "Price: " + str(booking_info[4]) + "€" + "\n" + "Doctor: " + booking_info[5] + " " + booking_info[6],
            font=("Arial", 12),
            bg="#f0f0f0"
        )
        subtitle.pack(pady=5)

        back_btn = tk.Button(
            root,
            text="← Back to main screen",
            font=("Arial", 10),
            command=lambda: show_specializations(root)
        )
        back_btn.pack(pady=10)

    

    

def add_patient_screen(root, doc_id, proc_id, day, month, time, responsible_id, email, year):
    for widget in root.winfo_children():
        widget.destroy()

    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    title = tk.Label(root, text="Patient Registration", font=("Arial", 16, "bold"), bg="#f0f0f0")
    title.pack(pady=(80, 10))

    fields = {}
    labels = ["First Name", "Last Name", "Date of Birth (YYYY-MM-DD)"]

    for label in labels:
        tk.Label(root, text=label + ":", font=("Arial", 12), bg="#f0f0f0").pack()
        entry = tk.Entry(root, font=("Arial", 12), width=30)
        entry.pack(pady=3)
        fields[label] = entry

    def add_patient(root, doc_id, proc_id, day, month, time, year):
        first = fields["First Name"].get()
        last = fields["Last Name"].get()
        dob = fields["Date of Birth (YYYY-MM-DD)"].get()

        if (first == "" or last == "" or dob == ""):
            messagebox.showerror("Error", "All fields are required")
            return
        
        if not is_letters_only(first) or not is_letters_only(last):
            messagebox.showerror("Error", "First and Last name must contain only letters")
            return
        
        # Date of Birth validation
        is_valid_dob, dob_message = validate_dob(dob)
        if not is_valid_dob:
            messagebox.showerror("Error", dob_message)
            return

        messagebox.showinfo("Success", "Adding patient successful!")
        insert_patient(first, last, dob, responsible_id)# Go to patient list after registration
        show_patients(root, doc_id, proc_id, day, month, time, email, year)

    register_btn = tk.Button(root, text="Add patient", font=("Arial", 12), width=20, command=lambda: add_patient(root, doc_id, proc_id, day, month, time, year))
    register_btn.pack(pady=15)

    back_btn = tk.Button(root, text="← Back", font=("Arial", 10),
                         command=lambda: show_patients(root, doc_id, proc_id, day, month, time, email, year))
    back_btn.pack()

def show_patients(root, doc_id, proc_id, day, month, time, email, year):
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="Welcome to the VERY amazing Dental Office!",
        font=("Arial", 16, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(80, 20))

    # Subtitle
    subtitle = tk.Label(
        root,
        text="Who is the booking for?",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=10)

    # Create responsible object using factory
    user_info = get_user_by_email(email)

    responsible_id = user_info[0]

    responsible = responsible_factory(
        id=user_info[0],
        name=user_info[1],
        last_name=user_info[2],
        email=user_info[3],
        phone=user_info[4],
        dob=user_info[5]
    )

    patients = responsible.get_patients()

    # ONE variable shared by all radio buttons
    selected_patient = tk.StringVar()

    if patients:
        selected_patient.set(patients[0][0])

    # Frame for radio buttons
    radio_frame = tk.Frame(root, bg="#f0f0f0")
    radio_frame.pack(pady=10)

    # Create radio buttons
    for patient_data in patients:

        patient = patient_factory(
            id=patient_data[0],
            name=patient_data[2],
            last_name=patient_data[3],
            date_of_birth=patient_data[4]
        )

        user_display = (
            f"{patient._name} "
            f"{patient._last_name} "
            f"(DOB: {patient._Date_of_birth})"
        )

        # Use patient ID as value
        radio_btn = tk.Radiobutton(
            radio_frame,
            text=user_display,
            variable=selected_patient,
            value=patient._id,
            font=("Arial", 11),
            bg="#f0f0f0"
        )

        radio_btn.pack(anchor=tk.W, padx=20)

    # Function when Book button is clicked
    def book_selected():
        chosen_patient_id = selected_patient.get()

        show_booking_screen(root, doc_id, proc_id, day, month, time, email, chosen_patient_id, year)

        # print("Selected patient ID:", chosen_patient_id)

        # Call your booking function here
        # book_appointment(
        #     chosen_patient_id,
        #     doc_id,
        #     proc_id,
        #     day,
        #     month,
        #     time
        # )

    # Buttons frame
    button_frame = tk.Frame(root, bg="#f0f0f0")
    button_frame.pack(pady=20)

    # Book button
    book_btn = tk.Button(
        button_frame,
        text="Book",
        font=("Arial", 12),
        width=15,
        bg="#4CAF50",
        fg="white",
        command=book_selected   
    )

    book_btn.pack(side=tk.LEFT, padx=10)

    # Add patient button
    add_patient_btn = tk.Button(
        button_frame,
        text="Add patient",
        font=("Arial", 12),
        width=15,
        bg="#2196F3",
        fg="white",
        command=lambda: add_patient_screen(
            root,
            doc_id,
            proc_id,
            day,
            month,
            time,
            responsible_id,
            email,
            year    
        )
    )

    add_patient_btn.pack(side=tk.LEFT, padx=10)

def validate_password(password: str) -> bool:
    """
    Validates a password based on security rules.
    Returns True if valid, False otherwise, and prints feedback.
    """
    # Define allowed special characters
    special_chars = "@$!%*#?&"

    # Criteria checks
    criteria = {
        "Length (8-20 chars)": 8 <= len(password) <= 20,
        "At least one lowercase letter": bool(re.search(r"[a-z]", password)),
        "At least one uppercase letter": bool(re.search(r"[A-Z]", password)),
        "At least one digit": bool(re.search(r"\d", password)),
        f"At least one special character ({special_chars})": bool(re.search(f"[{re.escape(special_chars)}]", password)),
        "No spaces allowed": not bool(re.search(r"\s", password))
    }
    valid = all(criteria.values())
    return valid

def validate_dob(dob_str, date_format="%Y-%m-%d", min_age=0, max_age=120):
    """
    Validate a date of birth string.

    Args:
        dob_str (str): Date of birth as a string.
        date_format (str): Expected date format (default: YYYY-MM-DD).
        min_age (int): Minimum allowed age (default: 0).
        max_age (int): Maximum allowed age (default: 120).

    Returns:
        tuple: (is_valid: bool, message: str)
    """
    try:
        # Parse the date string strictly according to the format
        dob = datetime.strptime(dob_str, date_format).date()
    except ValueError:
        return False, f"Invalid date or format. Expected format: {date_format}"

    today = date.today()

    # Date must be in the past
    if dob >= today:
        return False, "Date of birth must be in the past."

    # Calculate age
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

    # Check age range
    if age < min_age:
        return False, f"Age must be at least {min_age} years."
    if age > max_age:
        return False, f"Age cannot be greater than {max_age} years."

    return True, f"Valid date of birth. Age: {age} years."

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def is_letters_only(s: str) -> bool:
    # Returns True if all characters are alphabetic and string is not empty
    return s.isalpha()

def show_forgot_password_screen(root, doc_id, proc_id, day, month, time, year):
    for widget in root.winfo_children():
        widget.destroy()

    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    title = tk.Label(root, text="Password Reset", font=("Arial", 16, "bold"), bg="#f0f0f0")
    title.pack(pady=(80, 10))

    tk.Label(root, text="Enter your email:", font=("Arial", 12), bg="#f0f0f0").pack()
    email_entry = tk.Entry(root, font=("Arial", 12), width=30)
    email_entry.pack(pady=5)

    def confirm():
        if not is_valid_email(email_entry.get()):
            messagebox.showerror("Error", "Invalid email format")
            return
        messagebox.showinfo("Password Reset", "A password reset link has been sent to your email")
        show_registration_screen(root, doc_id, proc_id, day, month, time)

    confirm_btn = tk.Button(root, text="Confirm", font=("Arial", 12), width=20, command=confirm)
    confirm_btn.pack(pady=15)

    back_btn = tk.Button(root, text="← Back", font=("Arial", 10),
                         command=lambda: show_registration_screen(root, doc_id, proc_id, day, month, time, year))
    back_btn.pack()


def show_register_screen(root, doc_id, proc_id, day, month, time, year):
    for widget in root.winfo_children():
        widget.destroy()

    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    title = tk.Label(root, text="User Registration", font=("Arial", 16, "bold"), bg="#f0f0f0")
    title.pack(pady=(80, 10))

    fields = {}
    labels = ["First Name", "Last Name", "Email", "Phone (+370...)", "Date of Birth (YYYY-MM-DD)", "Password", "Re-enter Password"]

    for label in labels:
        tk.Label(root, text=label + ":", font=("Arial", 12), bg="#f0f0f0").pack()
        entry = tk.Entry(root, font=("Arial", 12), width=30)
        entry.pack(pady=3)
        fields[label] = entry

    # Mask passwords
    fields["Password"].config(show="*")
    fields["Re-enter Password"].config(show="*")

    # Show/hide password
    def toggle_password():
        if fields["Password"].cget("show") == "":
            fields["Password"].config(show="*")
            fields["Re-enter Password"].config(show="*")
            toggle_btn.config(text="Show")
        else:
            fields["Password"].config(show="")
            fields["Re-enter Password"].config(show="")
            toggle_btn.config(text="Hide")

    toggle_btn = tk.Button(root, text="Show", font=("Arial", 10), command=toggle_password)
    toggle_btn.pack()

    # Validation + register
    def register(root, doc_id, proc_id, day, month, time):
        first = fields["First Name"].get()
        last = fields["Last Name"].get()
        email = fields["Email"].get()
        phone = fields["Phone (+370...)"].get()
        dob = fields["Date of Birth (YYYY-MM-DD)"].get()
        pw1 = fields["Password"].get()
        pw2 = fields["Re-enter Password"].get()

        if (first == "" or last == "" or email == "" or phone == "" or dob == "" or pw1 == "" or pw2 == ""):
            messagebox.showerror("Error", "All fields are required")
            return
        
        if not is_letters_only(first) or not is_letters_only(last):
            messagebox.showerror("Error", "First and Last name must contain only letters")
            return

        # Email validation
        if not is_valid_email(email):
            messagebox.showerror("Error", "Invalid email format")
            return

        # Phone validation
        if not phone.startswith("+370") or not phone[4:].isdigit() or not (len(phone) == 12):
            messagebox.showerror("Error", "Phone number must start with +370 and contain 8 digits")
            return
        
        # Date of Birth validation
        is_valid_dob, dob_message = validate_dob(dob)
        if not is_valid_dob:
            messagebox.showerror("Error", dob_message)
            return
        
        # Password validation
        if not validate_password(pw1):
            messagebox.showerror("Error", "Password does not meet security requirements")
            return

        # Password match
        if pw1 != pw2:
            messagebox.showerror("Error", "Passwords do not match")
            return

        successful = insert_contact(first, last, email, phone, dob, pw1)

        if not successful:
            messagebox.showerror("Error", "Registration failed. Email is already in use. If this is you, please login instead.")
            return

        messagebox.showinfo("Success", "Registration successful!")
        show_registration_screen(root, doc_id, proc_id, day, month, time, year)  # Go to login after registration

    register_btn = tk.Button(root, text="Register", font=("Arial", 12), width=20, command=lambda: register(root, doc_id, proc_id, day, month, time))
    register_btn.pack(pady=15)

    back_btn = tk.Button(root, text="← Back", font=("Arial", 10),
                         command=lambda: show_registration_screen(root, doc_id, proc_id, day, month, time, year))
    back_btn.pack()


def show_registration_screen(root, doc_id, proc_id, day, month, time, year):
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    title = tk.Label(
        root,
        text="User Login",
        font=("Arial", 16, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(80, 10))

    # Email
    email_label = tk.Label(root, text="Email:", font=("Arial", 12), bg="#f0f0f0")
    email_label.pack()
    email_entry = tk.Entry(root, font=("Arial", 12), width=30)
    email_entry.pack(pady=5)

    # Password
    password_label = tk.Label(root, text="Password:", font=("Arial", 12), bg="#f0f0f0")
    password_label.pack()

    password_var = tk.StringVar()
    password_entry = tk.Entry(root, textvariable=password_var, font=("Arial", 12), width=30, show="*")
    password_entry.pack(pady=5)

    # Show/Hide password
    def toggle_password():
        if password_entry.cget("show") == "":
            password_entry.config(show="*")
            toggle_btn.config(text="Show")
        else:
            password_entry.config(show="")
            toggle_btn.config(text="Hide")

    toggle_btn = tk.Button(root, text="Show", font=("Arial", 10), command=toggle_password)
    toggle_btn.pack()

    # Login button
    def login():
        email = email_entry.get()
        password = password_var.get()

        credentials = get_credentials_by_email(email, password)
        if credentials is None:
            messagebox.showerror("Login Failed", "Invalid credentials")
            return
        if credentials == 0:
            messagebox.showerror("Login Failed", "Invalid credentials")
            return

        messagebox.showinfo("Login", "User successfully logged in")
        show_patients(root, doc_id, proc_id, day, month, time, email, year)

    login_btn = tk.Button(root, text="Login", font=("Arial", 12), width=20, command=login)
    login_btn.pack(pady=15)

    # Register button
    register_btn = tk.Button(root, text="Register", font=("Arial", 10),
                             command=lambda: show_register_screen(root, doc_id, proc_id, day, month, time, year))
    register_btn.pack()

    # Forgot password button
    forgot_btn = tk.Button(root, text="Forgot Password?", font=("Arial", 10),
                           command=lambda: show_forgot_password_screen(root, doc_id, proc_id, day, month, time, year))
    forgot_btn.pack(pady=5)


def show_times(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name, day, month, year):
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a time:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)

    today = date.today()
    year = today.year

    startdate = datetime(year, month, day)
    enddate = startdate + timedelta(days=1)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    data = doctorSchedule_repository.get_doctor_schedules_by_month(doc_id, startdate, enddate)  
    
    COLUMNS = 7  # max buttons per row
    i=0
    for schedule in get_available_times(data, proc_id, quantity):
        row, col = divmod(i, COLUMNS)
        btn = tk.Button(
            frame,
            text=f"{schedule.strftime('%H:%M')}",
            font=("Arial", 12),
            width=10,
            command=lambda s=schedule: show_registration_screen(root, doc_id, proc_id, day, month, time=s.strftime('%H:%M'), year=year)
        )
        btn.grid(row=row, column=col, padx=5, pady=5)
        i+=1

        # Back button
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12),
                         command=lambda: show_days(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name, month))
    back_btn.pack(pady=20)

def show_days(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name, month):
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a day:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)

    today = date.today()
    year = today.year


    if month == today.month:
        startdate = datetime(year, month, today.day)
    else:
        startdate = datetime(year, month, 1)
    enddate = datetime(year, month + 1, 1) if month < 12 else datetime(year + 1, 1, 1)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    # messagebox.showinfo("Debug", f"Fetching doctor schedules for Doctor ID: {doc_id} from {startdate} to {enddate}")

    data = doctorSchedule_repository.get_doctor_schedules_by_month(doc_id, startdate, enddate)
    available_days = get_available_Days(data, proc_id, quantity)

    COLUMNS = 7  # max buttons per row
    i=0
    for day in available_days:
        row, col = divmod(i, COLUMNS)
        btn = tk.Button(
            frame,
            text=f"{day}",
            font=("Arial", 12),
            width=10,
            command=lambda d=day, y=year: show_times(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name, day=d, month=month, year=y)
            )
        btn.grid(row=row, column=col, padx=5, pady=5)
        i+=1

    # Back button
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12),
         command=lambda: show_schedules(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name))
    back_btn.pack(pady=20)

def show_schedules(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name):
    # messagebox.showinfo("Schedules", "This will show the doctor's schedules (not implemented yet).")
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a month:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)

    # Get available months for doctor
    doctor = doctor_factory(doc_id, name, last_name, specialization_id)
    dates = doctor.get_schedule()

    # month = get_available_months(dates, proc_id, quantity)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    #for doc in doctors:
        #tk.Label(frame, text=f"• {doc}", font=("Arial", 12), bg="#f0f0f0").pack(anchor="w", padx=20)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    months = get_available_months(dates, proc_id, quantity)

    for month in months:
        btn = tk.Button(
            frame,
            text=f"{month}",
            font=("Arial", 12),
            width=35,
            command=lambda month=Languages.lithuanian(month).get_months_number(month): show_days(root, doc_id, specialization_id, proc_id, quantity, price, name, last_name, spec_name, month=month)
            )
        btn.pack(pady=5)

    # Back button
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12),
                         command=lambda: show_doctors(root, spec_name, proc_id, specialization_id, name, quantity, price))
    back_btn.pack(pady=20)



def show_doctors(root, spec_name,proc_id, specialization_id, name, quantity, price):    
    # Clear previous widgets (specialization screen)
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a doctor:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)


    # Get procedures from specialization
    # procedure = procedure_factory(proc_id, specialization_id, name, quantity, price)
    # procedures = specialization.get_BookingItems()

    # Get doctors from specialization
    specialization = specialization_factory(specialization_id, spec_name)
    doctors = specialization.get_doctors()

    # Show doctors as buttons or labels
    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    #for doc in doctors:
        #tk.Label(frame, text=f"• {doc}", font=("Arial", 12), bg="#f0f0f0").pack(anchor="w", padx=20)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    for doctor in doctors:
        btn = tk.Button(
            frame,
            text=f"{doctor[1]} {doctor[2]}",
            font=("Arial", 12),
            width=35,
            command=lambda docId=doctor[0], specId=specialization_id, procId=proc_id, qty=quantity, pr=price: show_schedules(root, docId, specId, procId, qty, pr, name=doctor[1], last_name=doctor[2], spec_name=spec_name)
            )
        btn.pack(pady=5)

    # Back button
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12),
                         command=lambda: show_procedures(root, specialization_id, spec_name))
    back_btn.pack(pady=20)

def show_procedures(root, spec_id, spec_name):
    # Clear previous widgets (specialization screen)
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")  # ← use your Dental Office logo file
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo  # keep reference
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a procedure:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)


    # Get procedures from specialization
    specialization = specialization_factory(spec_id, spec_name)
    procedures = specialization.get_BookingItems()

    # Show procedures as buttons or labels
    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    #for proc in procedures:
        #tk.Label(frame, text=f"• {proc}", font=("Arial", 12), bg="#f0f0f0").pack(anchor="w", padx=20)

    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    for proc in procedures:
        btn = tk.Button(
            frame,
            text=f"{proc[2]}",
            font=("Arial", 12),
            width=35,
            command=lambda p=proc: show_doctors(root,spec_name, p[0], p[1], p[2], p[3], p[4])       
            )
        btn.pack(pady=5)

    # Back button
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12),
                         command=lambda: show_specializations(root))
    back_btn.pack(pady=20)

def show_specializations(root):
    # Clear previous widgets (procedure screen)
    for widget in root.winfo_children():
        widget.destroy()

    # Logo
    logo = tk.PhotoImage(file="logo.png")
    logo_label = tk.Label(root, image=logo, bg="#f0f0f0")
    logo_label.image = logo
    logo_label.place(x=10, y=10)

    # Title
    title = tk.Label(
        root,
        text="WELCOME to the VERY amazing Dental office!",
        font=("Arial", 14, "bold"),
        bg="#f0f0f0"
    )
    title.pack(pady=(60, 10))

    subtitle = tk.Label(
        root,
        text="Please select a specialization:",
        font=("Arial", 12),
        bg="#f0f0f0"
    )
    subtitle.pack(pady=5)

    # Buttons
    frame = tk.Frame(root, bg="#f0f0f0")
    frame.pack(pady=10)

    for spec_id, spec_name in get_specializations():
        btn = tk.Button(
            frame,
            text=f"{spec_id}. {spec_name}",
            font=("Arial", 12),
            width=25,
            command=lambda sid=spec_id, sname=spec_name: show_procedures(root, sid, sname)
        )
        btn.pack(pady=5)

def main():
    root = tk.Tk()
    root.title("Dental Office Booking")
    root.geometry("500x500")
    root.config(bg="#f0f0f0")

    show_specializations(root)
    root.mainloop()

if __name__ == "__main__":
    main()
