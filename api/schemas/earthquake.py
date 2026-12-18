from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class EarthquakeResponse(BaseModel):
    id: int
    waktu: datetime
    latitude: float
    longitude: float
    magnitude: float
    kedalaman_km: float
    wilayah: str
    provinsi_id: Optional[int] = None
    potensi: Optional[str] = None
    dirasakan: Optional[str] = None
    shakemap: Optional[str] = None