import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app, FACILITIES


def test_health_endpoint():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_facility_data():
    response = app.test_client().get("/api/facilities")
    assert response.status_code == 200
    assert response.json["total_facilities"] == 3


def test_total_generation():
    total = sum(f["generation_kw"] for f in FACILITIES)
    assert total == 690


def test_offline_facility_count():
    offline = sum(1 for f in FACILITIES if f["status"] == "Offline")
    assert offline == 1
