from data.reservation_repository import insert_reservation as insert_reservation_repository

def insert_reservation(doctor_id, slot_start, procedure_id, patient_id):
    return insert_reservation_repository(doctor_id, slot_start, procedure_id, patient_id)

def show_booking_information(reservation_id):
    from data.reservation_repository import get_booking_information as get_booking_information_repository
    return get_booking_information_repository(reservation_id)