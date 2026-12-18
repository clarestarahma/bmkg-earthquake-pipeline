INSERT INTO gempa_bumi (
    provinsi_id,
    waktu,
    latitude,
    longitude,
    magnitude,
    kedalaman_km,
    wilayah,
    potensi,
    dirasakan,
    shakemap
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (waktu, latitude, longitude)
DO NOTHING
RETURNING id;