from abc import ABC, abstractmethod

# Abstract base class
class BookingItems(ABC):
    @abstractmethod
    def get_BookingItems(self):
        """Get the items associated with the booking item"""
        pass

    def get_doctors(self):
        """Get the doctors associated with the booking item"""
        pass

# Concrete subclass
class Specialization(BookingItems):
    def __init__(self, specialization_id, specialization_name):
        self._specialization_id = specialization_id
        self.specialization_name = specialization_name

    def get_BookingItems(self):
        import data.procedures_repository as procedures_repo
        procedures = procedures_repo.get_procedures(self._specialization_id)
        return procedures
    
    def get_doctors(self):
        import data.doctor_repository as doctors_repo
        doctors = doctors_repo.get_doctors_by_specialization(self._specialization_id)
        return doctors




