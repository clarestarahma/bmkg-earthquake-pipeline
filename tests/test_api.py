from fastapi.testclient import TestClient
from api.main import app
from datetime import datetime, timezone
from api.dependencies import get_db
from unittest.mock import MagicMock

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_earthquakes():
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchall.return_value = [
        (
            1,
            datetime(2026, 12, 18, tzinfo=timezone.utc),
            -7.25,
            112.75,
            4.5,
            10.0,
            "Jawa Timur",
            1,
            None,
            None,
            None
        )
    ]

    mock_cursor.description = [
        (column,) for column in [
            "id",
            "waktu",
            "latitude",
            "longitude",
            "magnitude",
            "kedalaman_km",
            "wilayah",
            "provinsi_id",
            "potensi",
            "dirasakan",
            "shakemap"
        ]
    ]

    def override_get_db():
        yield mock_conn

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/earthquakes/")

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["magnitude"] == 4.5

    finally:
        app.dependency_overrides.clear()

def test_get_earthquake_by_id():
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchone.return_value = (
        1,
        datetime(2026, 12, 18, tzinfo=timezone.utc),
        -7.25,
        112.75,
        4.5,
        10.0,
        "Jawa Timur",
        1,
        None,
        None,
        None
    )

    mock_cursor.description = [
        (column,) for column in [
            "id",
            "waktu",
            "latitude",
            "longitude",
            "magnitude",
            "kedalaman_km",
            "wilayah",
            "provinsi_id",
            "potensi",
            "dirasakan",
            "shakemap"
        ]
    ]

    def override_get_db():
        yield mock_conn

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/earthquakes/1")

        assert response.status_code == 200
        assert response.json()["id"] == 1
        assert response.json()["magnitude"] == 4.5

    finally:
        app.dependency_overrides.clear()

def test_get_earthquake_not_found():
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchone.return_value = None

    def override_get_db():
        yield mock_conn

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/earthquakes/999999")

        assert response.status_code == 404
        assert response.json()["detail"] == "Earthquake not found"

    finally:
        app.dependency_overrides.clear()

def test_get_earthquake_stats():
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    mock_cursor.fetchone.return_value = (
        29,
        4.2,
        5.8,
        3.1
    )

    mock_cursor.description = [
        (column,) for column in [
            "total_earthquakes",
            "average_magnitude",
            "max_magnitude",
            "min_magnitude"
        ]
    ]

    def override_get_db():
        yield mock_conn

    app.dependency_overrides[get_db] = override_get_db

    try:
        response = client.get("/earthquakes/stats")

        assert response.status_code == 200
        assert response.json()["total_earthquakes"] == 29
        assert response.json()["average_magnitude"] == 4.2
        assert response.json()["max_magnitude"] == 5.8
        assert response.json()["min_magnitude"] == 3.1

    finally:
        app.dependency_overrides.clear()

def test_get_earthquakes_invalid_limit():
    response = client.get("/earthquakes/?limit=0")

    assert response.status_code == 422

def test_get_earthquakes_invalid_magnitude():
    response = client.get("/earthquakes/?min_magnitude=11")

    assert response.status_code == 422