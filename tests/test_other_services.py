import importlib.util
import os
import sys
import types
from datetime import datetime

from Entities.BookingItems import Specialization as SpecializationEntity
from Entities.People import Patient, Responsible
from Entities.Procedures import Procedure


def load_module_from_path(name, relative_path, extra_modules=None):
    if extra_modules:
        for module_name, module_obj in extra_modules.items():
            sys.modules[module_name] = module_obj

    module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", relative_path))
    spec = importlib.util.spec_from_file_location(name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_procedure_factory_returns_procedure():
    module = load_module_from_path("ProcedureServices_test", "Services/ProcedureServices.py")
    proc = module.procedure_factory(1, 10, "Cleaning", 2, 50)

    assert isinstance(proc, Procedure)
    assert proc._procedure_id == 1
    assert proc._specialization_id == 10
    assert proc.procedure_name == "Cleaning"
    assert proc.quantity == 2
    assert proc.price == 50


def test_reservation_service_wrappers(monkeypatch):
    fake_repo = types.ModuleType("data.reservation_repository")
    fake_repo.insert_reservation = lambda doctor_id, slot_start, procedure_id, patient_id: 999
    fake_repo.get_booking_information = lambda reservation_id: (
        999,
        "Patient",
        "Last",
        datetime(2026, 5, 1, 9, 0),
        "Cleaning",
        50,
        "Doctor",
        "Who",
    )

    monkeypatch.setitem(sys.modules, "data.reservation_repository", fake_repo)
    module = load_module_from_path("ReservationServices_test", "Services/ReservationServices.py")

    reservation_id = module.insert_reservation(1, datetime(2026, 5, 1, 9, 0), 2, 3)
    assert reservation_id == 999

    booking_info = module.show_booking_information(999)
    assert booking_info[0] == 999
    assert booking_info[3] == datetime(2026, 5, 1, 9, 0)
    assert booking_info[4] == "Cleaning"


def test_responsible_service_wrappers(monkeypatch):
    fake_res_repo = types.ModuleType("data.responsible_repository")
    fake_res_repo.insert_contact = lambda name, last_name, email, phone, dob, password: True
    fake_res_repo.get_credentials_by_email = lambda email, password: (email == "test@example.com" and password == "secret")
    fake_res_repo.get_user_by_email = lambda email: (1, "Jane", "Doe", email, "+37012345678", "1990-01-01")

    fake_patient_repo = types.ModuleType("data.patient_repository")
    fake_patient_repo.insert_patient = lambda name, last_name, date_of_birth, contact_id: 123

    monkeypatch.setitem(sys.modules, "data.responsible_repository", fake_res_repo)
    monkeypatch.setitem(sys.modules, "data.patient_repository", fake_patient_repo)

    module = load_module_from_path("ResponsibleServices_test", "Services/ResponsibleServices.py")

    assert module.insert_contact("Jane", "Doe", "test@example.com", "+37012345678", "1990-01-01", "secret") is True
    assert module.get_credentials_by_email("test@example.com", "secret") is True
    assert module.get_credentials_by_email("test@example.com", "wrong") is False

    user = module.get_user_by_email("test@example.com")
    assert user[0] == 1
    assert user[3] == "test@example.com"

    responsible = module.responsible_factory(1, "Jane", "Doe", "test@example.com", "+37012345678", "1990-01-01")
    assert isinstance(responsible, Responsible)
    assert responsible._id == 1
    assert responsible._name == "Jane"

    patient = module.patient_factory(2, "Joe", "Bloggs", "2010-01-01")
    assert isinstance(patient, Patient)
    assert patient._id == 2
    assert patient._name == "Joe"

    assert module.insert_patient("Joe", "Bloggs", "2010-01-01", 1) == 123


def test_specialization_service_wrappers(monkeypatch):
    fake_spec_repo = types.ModuleType("data.specialization_repository")
    fake_spec_repo.get_specializations = lambda: [(1, "General"), (2, "Ortho")]

    monkeypatch.setitem(sys.modules, "data.specialization_repository", fake_spec_repo)
    module = load_module_from_path("SpecializationServices_test", "Services/SpecializationServices.py")

    specs = module.get_specs()
    assert specs == [(1, "General"), (2, "Ortho")]

    spec = module.specialization_factory(1, "General")
    assert isinstance(spec, SpecializationEntity)
    assert spec._specialization_id == 1
    assert spec.specialization_name == "General"
