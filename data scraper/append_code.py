import json

# Fields you want to copy from json2
fields_to_merge = ["spec_score"]
brand = "apple"

file_name = f"./dataset/{brand}_clean_dataset.json"
spec_Score = f"./dataset/{brand}_spec_scores_only.json"

# Load JSON files
with open(file_name, "r", encoding="utf-8") as f1:
    data1 = json.load(f1)

with open(spec_Score, "r", encoding="utf-8") as f2:
    data2 = json.load(f2)

# Create lookup dictionary (case-insensitive)
lookup = {
    item["name"].strip().lower(): item
    for item in data2
    if "name" in item
}

valid_records = []
invalid_records = []

# Merge and filter
for item in data1:
    title = item.get("name", "").strip().lower()

    if title in lookup:
        # Merge selected fields
        for field in fields_to_merge:
            if field in lookup[title]:
                item[field] = lookup[title][field]
        valid_records.append(item)
    else:
        invalid_records.append(item)

# Save valid merged records
with open(f"./dataset/phones/{brand}_phones_valid.json", "w", encoding="utf-8") as outfile:
    json.dump(valid_records, outfile, indent=4)

# Save invalid records separately
with open(f"./dataset/phones/{brand}_invalid_records.json", "w", encoding="utf-8") as outfile:
    json.dump(invalid_records, outfile, indent=4)

print("Merging completed!")
print(f"Valid records: {len(valid_records)}")
print(f"Invalid records: {len(invalid_records)}")