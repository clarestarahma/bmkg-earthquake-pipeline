from objects.earthquake import Earthquake


def validate(earthquakes: list):
    valid_records = []
    rejected_records = []
    seen = set()

    for earthquake in earthquakes:
        reasons = []
        if not isinstance(earthquake, Earthquake):
            rejected_records.append({
                "record": earthquake,
                "reason": "Invalid record type"
            })
            continue

         # Required fields
        if earthquake.waktu is None:
            reasons.append("Missing event time")

        if not earthquake.wilayah:
            reasons.append("Missing wilayah")

        # Coordinate validation
        if earthquake.latitude is None or not -90 <= earthquake.latitude <= 90:
            reasons.append("Invalid latitude")

        if earthquake.longitude is None or not -180 <= earthquake.longitude <= 180:
            reasons.append("Invalid longitude")

        # Magnitude validation
        if earthquake.magnitude is None or not 0 <= earthquake.magnitude <= 10:
            reasons.append("Invalid magnitude")

        # Depth validation
        if earthquake.kedalaman_km is None or earthquake.kedalaman_km < 0:
            reasons.append("Invalid depth")

        # Duplicate validation
        key = (
            earthquake.waktu,
            earthquake.latitude,
            earthquake.longitude
        )

        if not reasons:
            if key in seen:
                reasons.append("Duplicate earthquake record")
            else:
                seen.add(key)

        if reasons:
            rejected_records.append({
                "record": earthquake,
                "reason": "; ".join(reasons)
            })
        else:
            valid_records.append(earthquake)

    return valid_records, rejected_records