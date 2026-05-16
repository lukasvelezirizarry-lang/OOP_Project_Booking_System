import pyodbc

cxnx = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=kompiuteris3000\\SQLEXPRESS;"
    "Database=BookingDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;",
    autocommit=True
)

def get_reservations():
    cursor = cxnx.cursor()
    cursor.execute("SELECT * FROM dbo.reservation")
    reservations = cursor.fetchall()
    return reservations

def insert_reservation(doctor_id, slot_start, procedure_id, patient_id):
    cursor = cxnx.cursor()

    sql = "EXEC dbo.GetReservedBooking @DoctorId=?, @SlotStartDateTime=?, @ProcedureId=?, @Patientid=?"
    params = (doctor_id, slot_start, procedure_id, patient_id)
    cursor.execute(sql, params)
    #cursor.execute("declare @id int;"

    row = cursor.fetchone()
    return int(row[0]) 

def get_booking_information(reservation_id):
    cursor = cxnx.cursor()
    sql = "EXEC dbo.GetBookingInfo @ReservationId = ?"
   # params = (reservation_id)
    cursor.execute(sql, reservation_id)
    booking_info = cursor.fetchone()
    return booking_info
 