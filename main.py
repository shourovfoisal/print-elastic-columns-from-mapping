import json
from typing import Dict, Any

def load_mapping_properties(file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Dynamically get the index name (first key)
    index_name = next(iter(data))
    properties: Dict[str, Dict[str, Any]] = data[index_name]["mappings"]["properties"]

    return index_name, properties


def print_columns(properties: Dict[str, Dict[str, Any]]):
    for field in properties.keys():
        print(f"{field},", end="")
    print("")

if __name__ == "__main__":
    index, props = load_mapping_properties("input/mapping.json")
    print_columns(props)
