import json


def read_json(file_path):
    """Read a JSON test-data file and return it as Python data."""
    with open(file_path) as f:
        return json.load(f)
