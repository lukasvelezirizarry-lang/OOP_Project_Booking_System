import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

def get_doctor_schedules(doctor_id):
    cursor = cxnx.cursor()
    cursor.execute("select * from DBO.DoctorSchedule WHERE doctorid = ? and SlotStartDateTime>= DATEADD(HOUR, 2, GETDATE())", doctor_id)
    schedules = cursor.fetchall()
    return schedules

def get_doctor_schedules_by_month(doctor_id, start_date, end_date):
    cursor = cxnx.cursor()
    cursor.execute("declare @start_time datetime;"
        "set @start_time = GETDATE();"
        "set @start_time = DATEADD(HOUR, 2, @start_time);"
        "select * from DBO.DoctorSchedule WHERE doctorid = ? and SlotStartDateTime>= ? and SlotStartDateTime< ? and SlotStartDateTime>= @start_time", doctor_id, start_date, end_date)
    schedules = cursor.fetchall()
    return schedules