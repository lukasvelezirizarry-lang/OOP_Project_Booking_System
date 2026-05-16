import pyodbc
# cxnx = pyodbc.connect("Driver={ODBC Driver 18 for SQL Server};
# Data Source=kompiuteris3000\\SQLEXPRESS;
# Initial Catalog=BookingDB;
# Trusted_Connection=yes")

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_doctors_by_specialization(specialization_id):
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM [dbo].[doctor] WHERE specializationid = ?", specialization_id)
    doctors = cursor.fetchall()
    return doctors