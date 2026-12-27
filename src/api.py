from fastapi import FastAPI, Depends
from pydantic import BaseModel
import sqlite3
from datetime import datetime, timezone

from pathlib import Path
import joblib



PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "xgb_final_exp008.pkl"

app = FastAPI()
model = joblib.load(MODEL_PATH)

sqlite_file_name = "prediction_database.db"

def get_db():
    conn = sqlite3.connect(sqlite_file_name)
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    conn = sqlite3.connect(sqlite_file_name)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS prediction_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            probability REAL,
            is_fraud INTENGER
            )
        """)
    conn.commit()
    conn.close()

init_db()

class Transaction(BaseModel):
    Time: int 
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float 
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float 
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float 
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: int

@app.post("/predict")
def predict(tx:Transaction, db=Depends(get_db)):
    import pandas as pd

    df = pd.DataFrame([tx.model_dump()])
    threshold = 0.5
    prob = float(model.predict_proba(df)[:,1][0])
    is_fraud = (prob >= threshold)

    db.execute(
        "INSERT INTO prediction_log (timestamp, probability, is_fraud) VALUES (?,?,?)",
        (datetime.now(timezone.utc).isoformat(), prob, is_fraud)
    )
    db.commit()

    return{"Prediction": prob, "is_fraud": is_fraud, "threshold": threshold}