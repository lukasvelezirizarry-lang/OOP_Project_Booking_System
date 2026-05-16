from Entities.Procedures import Procedure

def procedure_factory(id, specialization_id, name, quantity, price):
    return Procedure(id, specialization_id, name, quantity, price)