from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Earthquake:
    waktu: datetime
    latitude: float
    longitude: float
    magnitude: float
    kedalaman_km: float
    wilayah: str
    potensi: Optional[str] = None
    dirasakan: Optional[str] = None
    shakemap: Optional[str] = None
    provinsi: Optional[str] = None