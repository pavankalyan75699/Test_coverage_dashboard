from Coverage_app.data_loader import load_json
import json
import os

def test_load_json(tmp_path):
    data = {"name": "test", "age": 20}
    file_path = tmp_path / "sample.json"

    with open(file_path, "w") as f:
        json.dump(data, f)

    result = load_json(file_path)
    assert result == data
