import os

import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(
    title="AmbuLink Ambulance API",
    description="API fictive de gestion des ambulances",
    version="1.0.0",
)


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://ambulink:ambulink@db:5432/ambulink",
)


class Ambulance(BaseModel):
    registration: str
    status: str
    latitude: float
    longitude: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db-health")
def db_health():
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {"status": "ok", "database": "connected"}

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )


@app.get("/ambulances")
def get_ambulances():
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, registration, status, latitude, longitude
                    FROM ambulances
                    ORDER BY id
                    """
                )

                rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "registration": row[1],
                "status": row[2],
                "latitude": row[3],
                "longitude": row[4],
            }
            for row in rows
        ]

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )


@app.post("/ambulances")
def create_ambulance(ambulance: Ambulance):
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO ambulances
                    (registration, status, latitude, longitude)
                    VALUES (%s, %s, %s, %s)
                    RETURNING id
                    """,
                    (
                        ambulance.registration,
                        ambulance.status,
                        ambulance.latitude,
                        ambulance.longitude,
                    ),
                )

                ambulance_id = cursor.fetchone()[0]
                conn.commit()

        return {
            "id": ambulance_id,
            "message": "Ambulance created",
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to create ambulance",
        )
