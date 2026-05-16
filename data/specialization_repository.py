import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_specializations():
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM dbo.specialization")
    specializations = cursor.fetchall()
    return specializations