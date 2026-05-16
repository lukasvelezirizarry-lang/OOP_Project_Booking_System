from abc import ABC, abstractmethod

# Abstract base class
class People(ABC):
   
    def get_schedule(self):
        """Get the booking associated with the person"""
        pass

    def get_booking_history(self):
        """Get the booking history associated with the person"""
        pass

    def get_patients(self):
        """Get the patients associated with the responsible person"""
        pass

    def add_patient(self, patient):
        """Add a patient to the responsible person"""
        pass

# Concrete subclass
class Doctor(People):
    def __init__(self, id, name, last_name, specialization_id):
        self._id = id
        self._name = name
        self._last_name = last_name  
        self._specialization_id = specialization_id

    def get_schedule(self):
        import data.doctorSchedule_repository as doctor_schedule_repo
        schedule = doctor_schedule_repo.get_doctor_schedules(self._id)
        return schedule
    
class Responsible(People):
    def __init__(self, id, name, last_name, email, phone_number, date_of_birth):
        self._id = id
        self._name = name
        self._last_name = last_name
        self._Email = email
        self._Phone_number = phone_number
        self._Date_of_birth = date_of_birth

    def get_patients(self):
        from data.patient_repository import get_patients
        patients = get_patients(self._id)
        return patients
    def add_patient(self, patient):
        from data.patient_repository import insert_patient
        return insert_patient(patient._name, patient._last_name, patient._Date_of_birth, self._id)

class Patient(People):
    def __init__(self, id, name, last_name, date_of_birth):
        self._id = id
        self._name = name
        self._last_name = last_name
        self._Date_of_birth = date_of_birth