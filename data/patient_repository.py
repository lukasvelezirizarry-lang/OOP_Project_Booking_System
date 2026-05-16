from optparse import Values
from os import name

import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_patients(Contact_id):
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM dbo.patient WHERE ContactId = ?", Contact_id)
    patients = cursor.fetchall()
    return patients

def insert_patient(name, last_name, date_of_birth, contact_id):
    cursor = cxnx.cursor()

    is_responsible = 0  # Assuming the patient is not a responsible person
    cursor.execute("Insert into [dbo].[Patient] ([ContactId],[Name],[LastName],[DateOfBirth],"
    "[IsResponsible])"
    "Values (?, ?, ?, ?, ?)", contact_id, name, last_name, date_of_birth, is_responsible)

    cxnx.commit()
