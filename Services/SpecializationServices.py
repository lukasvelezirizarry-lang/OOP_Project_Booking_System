from Entities.BookingItems import Specialization

from data.specialization_repository import get_specializations as get_specialization_repository
    
def get_specs():
    return get_specialization_repository()

def specialization_factory(id, name):
    return Specialization(id, name)

