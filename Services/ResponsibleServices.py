from data.responsible_repository import insert_contact as insert_responsible_repository
from Entities.People import Responsible
from Entities.People import Patient

def insert_contact(name, last_name, email, phone, dob, password):
    return insert_responsible_repository(name, last_name, email, phone, dob, password)

def get_credentials_by_email(email, password) ->bool:
    from data.responsible_repository import get_credentials_by_email as get_credentials_by_email_repository
    return get_credentials_by_email_repository(email, password)   

def get_user_by_email(email):
    from data.responsible_repository import get_user_by_email as get_user_by_email_repository
    return get_user_by_email_repository(email)   

def responsible_factory(id, name, last_name, email, phone, dob):
    return Responsible(id, name, last_name, email, phone, dob)

def patient_factory(id, name, last_name, date_of_birth):
    return Patient(id, name, last_name, date_of_birth)

def insert_patient(name, last_name, date_of_birth, contact_id):
    from data.patient_repository import insert_patient as insert_patient_repository
    return insert_patient_repository(name, last_name, date_of_birth, contact_id)