import os
import importlib.util
from datetime import datetime


def load_doctorservices_module():
    module_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "Services", "DoctorServices.py")
    )
    spec = importlib.util.spec_from_file_location("DoctorServices", module_path)
    ds = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ds)
    return ds


def make_row(dt, status="A", schedule_id=1, doctor_id=1):
    # create a dummy row where schedule ID is index 0, doctor ID is index 1,
    # datetime is index 2, and status is index 3
    return (schedule_id, doctor_id, dt, status)


def test_get_available_months_empty():
    ds = load_doctorservices_module()
    assert ds.get_available_months([], proc_id=1, quantity=1) == []


def test_get_available_months_single_month(monkeypatch):
    ds = load_doctorservices_module()

    # Patch language factory to return predictable month names
    class DummyLang:
        def __init__(self, m):
            self._m = m

        def get_months(self):
            return "Gegužė" if self._m == 5 else "Unknown"

    monkeypatch.setattr(ds, "language_factory", lambda mid: DummyLang(mid))

    # Two consecutive available slots on the same day -> quantity=2 should be available
    data = [
        make_row(datetime(2026, 5, 1, 9, 0)),
        make_row(datetime(2026, 5, 1, 9, 15)),
        make_row(datetime(2026, 5, 1, 9, 30), status="B"),  # Not available
    ]

    months = ds.get_available_months(data, proc_id=1, quantity=2)
    assert isinstance(months, list)
    assert "Gegužė" in months


def test_get_available_months_multiple_months(monkeypatch):
    ds = load_doctorservices_module()

    class DummyLang:
        def __init__(self, m):
            self._m = m

        def get_months(self):
            return "Gegužė" if self._m == 5 else ("Birželis" if self._m == 6 else "Unknown")

    monkeypatch.setattr(ds, "language_factory", lambda mid: DummyLang(mid))

    # Build data spanning May and June with enough consecutive 'A' slots per day
    data = [
        make_row(datetime(2026, 5, 1, 9, 0)),
        make_row(datetime(2026, 5, 1, 9, 15)),
        make_row(datetime(2026, 6, 1, 9, 0)),
        make_row(datetime(2026, 6, 1, 9, 15)),
    ]

    months = ds.get_available_months(data, proc_id=1, quantity=2)
    assert months == ["Gegužė", "Birželis"]


def test_get_available_days_single_day():
    ds = load_doctorservices_module()

    data = [
        make_row(datetime(2026, 5, 1, 9, 0)),
        make_row(datetime(2026, 5, 1, 9, 15)),
        make_row(datetime(2026, 5, 1, 9, 30), status="B"),
    ]

    days = ds.get_available_Days(data, proc_id=1, quantity=2)
    assert days == [1]


def test_get_available_times_consecutive_slots():
    ds = load_doctorservices_module()

    data = [
        make_row(datetime(2026, 5, 1, 9, 0)),
        make_row(datetime(2026, 5, 1, 9, 15)),
        make_row(datetime(2026, 5, 1, 9, 30), status="B"),
    ]

    times = ds.get_available_times(data, proc_id=1, quantity=2)
    assert len(times) == 1
    assert times[0] == datetime(2026, 5, 1, 9, 0)
