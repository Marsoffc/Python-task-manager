import json

with open("practice5/config/project.json", encoding="utf-8") as f:
    data = json.load(f)

print("Название:", data["name"])
print("Версия:", data["version"])
print("Количество возможностей:", len(data["features"]))