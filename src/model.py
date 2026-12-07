import json


def load_instance(path):
    with open(path) as f:
        data = json.load(f)
    return data["items"], data["capacity"]