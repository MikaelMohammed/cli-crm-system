import json
import os

def load_data(file_path):

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_data(file_path, data):

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def generate_id(data):

    if not data:
        return 1

    return max(item["id"] for item in data) + 1
