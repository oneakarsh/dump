import json
from urllib.parse import urlparse

# Read JSON file
brand="xiaomi"
file_name=( f"./dataset/{brand}_spec_scores.json")
with open(file_name, "r", encoding="utf-8") as f:
    data = json.load(f)

# If it's a list of objects
for item in data:
    if "url" in item:
        path = urlparse(item["url"]).path.strip("/")
        name = path.replace("-price-in-india", "").replace("-", " ")
        item["name"] = name
        item.pop("url")

# Write updated data to new file
with open(f"./dataset/{brand}_spec_scores_only.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("Done ✅")