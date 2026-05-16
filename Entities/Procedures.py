
class Procedure:
    def __init__(self, procedure_id, specialization_id, procedure_name, quantity, price):
        self._procedure_id = procedure_id
        self._specialization_id = specialization_id
        self.procedure_name = procedure_name
        self.quantity = quantity
        self.price = price
