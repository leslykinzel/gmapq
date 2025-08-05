from .logic import flatten_dict, escape_csv_value


def dict2csv(data: dict) -> str:
    places = data.get("places", [])
    if not places:
        return ""
    
    normalized_places = []
    headers = set()

    for place in places:
        flattened = flatten_dict(place)
        normalized_places.append(flattened)
        headers.update(flattened.keys())

    headers = sorted(headers)
    csv_lines = [",".join(headers)]

    for place_data in normalized_places:
        row = []
        for header in headers:
            value = place_data.get(header, "")
            # row.append(escape_csv_value(value))
            row.append(value)
        csv_lines.append(",".join(row))
    return "\n".join(csv_lines)
