# gmapq.dict2csv.logic
from typing import Any


def flatten_dict(data: dict, parent_key: str="", sep: str="_") -> dict:
    items = []
    for key, val in data.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(val, dict):
            items.extend(flatten_dict(val, new_key, sep).items())
        elif isinstance(val, list):
            if val and isinstance(val[0], dict):
                flattened_items = [flatten_dict(item, new_key, sep) for item in val]
                combined_items = {k: v for d in flattened_items for k, v in d.items()}
                items.extend(combined_items.items())
            else:
                items.append((new_key, "; ".join(str(v) for v in val)))
        else:
            items.append((new_key, val))
    else:
        items.append((parent_key, data))
    return dict(items)


# def escape_csv_value(value: Any) -> str:
#     if value is None:
#         return ""
#     value_str = str(value)
#     value_str = value_str.replace('"', '""')