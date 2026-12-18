from fastapi import APIRouter, Query, HTTPException, Depends, Path
from api.dependencies import get_db
from typing import List
from api.schemas.earthquake import EarthquakeResponse
from psycopg2 import OperationalError


router = APIRouter (
    prefix="/earthquakes",
    tags=["Earthquakes"]
)

@router.get("/", response_model=List[EarthquakeResponse])
def get_earthquakes(
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    min_magnitude: float = Query(default=None, ge=0, le=10),
    province: str | None = None,
    conn = Depends(get_db)
):

    try:
        with conn.cursor() as cursor:
            query = (
                """
                SELECT g.*
                FROM gempa_bumi g
                LEFT JOIN provinsi p ON g.provinsi_id = p.id
                WHERE (%s IS NULL OR g.magnitude >= %s)
                AND (%s IS NULL OR p.name ILIKE %s)
                ORDER BY g.waktu DESC
                LIMIT %s OFFSET %s;
                """
            )

            cursor.execute(
                query, 
                (
                    min_magnitude,
                    min_magnitude,
                    province,
                    f"%{province}%" if province else None,
                    limit,
                    offset
                )
            )

            records = cursor.fetchall()

            columns = [desc[0] for desc in cursor.description]

            return [
                dict(zip(columns, record))
                for record in records
            ]

    except OperationalError:
        raise HTTPException(
            status_code=503,
            detail="Database service unavailable"
        )


@router.get("/stats")
def get_earthquake_stats(
    conn = Depends(get_db)
):

    with conn.cursor() as cursor:
        query = """
            SELECT
                COUNT(*) AS total_earthquakes,
                AVG(magnitude) AS average_magnitude,
                MAX(magnitude) AS max_magnitude,
                MIN(magnitude) AS min_magnitude
            FROM gempa_bumi;
        """

        cursor.execute(query)
        record = cursor.fetchone()

        columns = [desc[0] for desc in cursor.description]
        return dict(zip(columns, record))


@router.get("/{earthquake_id}", response_model=EarthquakeResponse)
def get_earthquake_by_id(
    earthquake_id: int = Path(ge=1),
    conn = Depends(get_db)
):
    with conn.cursor() as cursor:
        query = """
            SELECT *
            FROM gempa_bumi
            WHERE id = %s;
        """

        cursor.execute(query, (earthquake_id,))
        record = cursor.fetchone()

        if record is None:
            raise HTTPException(
                status_code=404,
                detail="Earthquake not found"
            )

        columns = [desc[0] for desc in cursor.description]
        return dict(zip(columns, record))
