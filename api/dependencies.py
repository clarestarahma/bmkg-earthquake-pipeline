from fastapi import HTTPException
from psycopg2 import OperationalError
from utils.database import get_connection


def get_db():
    conn = None

    try:
        conn = get_connection()
        yield conn

    except OperationalError:
        raise HTTPException(
            status_code=503,
            detail="Database service unavailable"
        )

    finally:
        if conn:
            conn.close()