import database as db
from services.pdf import make_pdf
from services.weather import parse_daily

PLAN = {
    "destination": "Jaipur",
    "summary": "Forts & food <3",
    "days": [{"day": 1, "title": "Old city", "morning": "Amber Fort",
              "afternoon": "City Palace", "evening": "Bazaar",
              "food": "Dal baati", "places": ["Amber Fort"]}],
    "budget": {"stay": 2000, "food": 800, "transport": 500, "activities": 600},
}


def test_parse_daily():
    daily = {"time": ["2026-12-07"], "temperature_2m_max": [27],
             "temperature_2m_min": [12], "precipitation_probability_max": [0]}
    assert parse_daily(daily) == [{"date": "2026-12-07", "max": 27, "min": 12, "rain": 0}]


def test_pdf():
    assert make_pdf(PLAN).startswith(b"%PDF")


def test_save_and_load_trip(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_FILE", str(tmp_path / "test.db"))
    db.init_db()
    db.save_trip(PLAN)
    trip_id, title = db.list_trips()[0]
    assert title == "Jaipur (1 days)"
    assert db.load_trip(trip_id) == PLAN
