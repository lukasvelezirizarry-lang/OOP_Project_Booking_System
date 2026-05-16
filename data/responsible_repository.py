import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_contacts():
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM dbo.responsible")
    contacts = cursor.fetchall()
    return contacts

def get_credentials_by_email(email, password):
    cursor = cxnx.cursor()
    sql = "EXEC dbo.ValidateUser @email = ?, @ResponsiblePassword = ?"
    params = (email, password )
    cursor.execute(sql, params)
    row = cursor.fetchone()

    return bool(row[0])  # Convert to Python bool

    

def insert_contact(name, last_name, email, phone, dob, password):
    cursor = cxnx.cursor()

    sql = "EXEC [dbo].[RegisterUser] ?, ?, ?, ?, ?, ?"
    params = (name, last_name, email, phone, password, dob)

    try:
        cursor.execute(sql, params)
        cxnx.commit()
        return True
    except pyodbc.Error as e:
        return False

def get_user_by_email(email):
    cursor = cxnx.cursor()
    sql = "SELECT Id, ContactName, ContactLastName, Email, PhoneNumber, DateOfBirth FROM dbo.responsible WHERE email = ?"
    params = (email,)
    cursor.execute(sql, params)
    row = cursor.fetchone()
    return row
