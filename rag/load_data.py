import json

def load_dataset():

    with open("data/medical_dataset.json", "r") as file:
        data = json.load(file)

    return data