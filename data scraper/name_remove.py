import json

brand = "google"
file_name = f"./dataset/{brand}_dataset.json"

with open(file_name, "r", encoding="utf-8") as f:
    data = json.load(f)

cleaned_data = []
removed_records = []

for item in data:
    name = item.get("name")

    if name and str(name).strip():  # valid name
        cleaned_data.append(item)
    else:
        removed_records.append(item)

# Save cleaned file
with open(f"./dataset/phones/{brand}_phones_cleaned.json", "w", encoding="utf-8") as outfile:
    json.dump(cleaned_data, outfile, indent=4)

print("Cleaning completed!")
print(f"Remaining records: {len(cleaned_data)}")
print(f"Removed records: {len(removed_records)}")