from objects.earthquake import Earthquake
from datetime import datetime


def transform(data: dict):
    earthquakes = []
    records = data["Infogempa"]["gempa"]

    # Samakan format object menjadi list
    if isinstance(records, dict):
        records = [records]

    for record in records:
        coordinates = record["Coordinates"].split(",")

        obj = Earthquake(
            waktu=datetime.fromisoformat(record["DateTime"]),
            latitude=float(coordinates[0]),
            longitude=float(coordinates[1]),
            magnitude=float(record["Magnitude"]),
            kedalaman_km=float(
                record["Kedalaman"].replace("km", "").strip()
            ),
            provinsi=extract_province(record["Wilayah"]),
            wilayah=record["Wilayah"],
            potensi=record.get("Potensi"),
            dirasakan=record.get("Dirasakan"),
            shakemap=record.get("Shakemap")
        )

        earthquakes.append(obj)

    return earthquakes

def extract_province(wilayah: str):
    PROVINCES = [
    "Aceh",
    "Sumatera Utara",
    "Sumatera Barat",
    "Riau",
    "Kepulauan Riau",
    "Jambi",
    "Sumatera Selatan",
    "Kepulauan Bangka Belitung",
    "Bengkulu",
    "Lampung",
    "DKI Jakarta",
    "Jawa Barat",
    "Jawa Tengah",
    "DI Yogyakarta",
    "Jawa Timur",
    "Banten",
    "Bali",
    "Nusa Tenggara Barat",
    "Nusa Tenggara Timur",
    "Kalimantan Barat",
    "Kalimantan Tengah",
    "Kalimantan Selatan",
    "Kalimantan Timur",
    "Kalimantan Utara",
    "Sulawesi Utara",
    "Gorontalo",
    "Sulawesi Tengah",
    "Sulawesi Barat",
    "Sulawesi Selatan",
    "Sulawesi Tenggara",
    "Maluku",
    "Maluku Utara",
    "Papua",
    "Papua Barat",
    "Papua Selatan",
    "Papua Tengah",
    "Papua Pegunungan",
    "Papua Barat Daya"
]

    wilayah_lower = wilayah.lower()

    for province in PROVINCES:
        if province.lower() in wilayah_lower:
            return province

    return None