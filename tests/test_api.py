import pytest
from fastapi.testclient import TestClient

from src.api import app, get_db
import sqlite3

def override_get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS prediction_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            probability REAL,
            is_fraud INTENGER
            )
        """)
    try:
        yield conn
    finally:
        conn.close()

@pytest.fixture
def client():
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

VALID_PAYLOAD = {
    "Time": 0,
    "V1": -1.35,
    "V2": 0,
    "V3": 0,
    "V4": 0,
    "V5": 0,
    "V6": 0,
    "V7": 0,
    "V8": 0,
    "V9": 0,
    "V10": 0,
    "V11": 0,
    "V12": 0,
    "V13": 0,
    "V14": 0,
    "V15": 0,
    "V16": 0,
    "V17": 0,
    "V18": 0,
    "V19": 0,
    "V20": 0,
    "V21": 0,
    "V22": 0,
    "V23": 0,
    "V24": 0,
    "V25": 0,
    "V26": 0,
    "V27": 0,
    "V28": 0,
    "Amount": 100
}

def test_predict_returns_200(client):
    response = client.post("/predict", json=VALID_PAYLOAD)
    assert response.status_code == 200
    body = response.json()
    assert "Prediction" in body
    assert 0.0 <= body["Prediction"] <= 1.0

def test_predict_missing_field_returns_422(client):
    payload = {"Time": 0.0, "Amount": 100.0}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422

def test_threshold_logic(client):
    response = client.post("/predict", json=VALID_PAYLOAD)
    body = response.json()
    assert body["is_fraud"] == (body["Prediction"] >= body["threshold"])