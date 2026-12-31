import json

data = {
    "name": "Alice",
    "age": 30,
    "skills": ["Python", "FastAPI"]
}

# Open the file in write mode ('w') with UTF-8 encoding
with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)

with open("data.json","r", encoding="utf-8") as f:
    loaded_data = json.load(f)
    print(loaded_data)


