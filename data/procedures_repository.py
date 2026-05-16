import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_procedures(id):
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM [dbo].[procedures] WHERE specializationid = ?", id)
    procedures = cursor.fetchall()
    return procedures