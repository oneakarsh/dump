import os
import json

def read_and_clean_json(folder_path, valid_output, invalid_output):
    valid_data = []
    invalid_data = []
    seen_names = set()

    for filename in os.listdir(folder_path):
        if filename.endswith(".json"):
            file_path = os.path.join(folder_path, filename)

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # If file doesn't contain a list → invalid
                if not isinstance(data, list):
                    invalid_data.append({
                        "file": filename,
                        "reason": "Not a JSON array",
                        "content": data
                    })
                    continue

                for record in data:

                    # If not dictionary → invalid
                    if not isinstance(record, dict):
                        invalid_data.append({
                            "file": filename,
                            "reason": "Not a JSON object",
                            "record": record
                        })
                        continue

                    name = record.get("name")

                    # Missing or empty name
                    if not name or not isinstance(name, str) or not name.strip():
                        invalid_data.append({
                            "file": filename,
                            "reason": "Missing or empty name",
                            "record": record
                        })
                        continue

                    # Duplicate name
                    if name in seen_names:
                        invalid_data.append({
                            "file": filename,
                            "reason": "Duplicate name",
                            "record": record
                        })
                        continue

                    # Valid record
                    seen_names.add(name)
                    valid_data.append(record)

            except json.JSONDecodeError:
                invalid_data.append({
                    "file": filename,
                    "reason": "Invalid JSON format"
                })

    # Write valid records
    with open(valid_output, 'w', encoding='utf-8') as f:
        json.dump(valid_data, f, indent=4, ensure_ascii=False)

    # Write invalid records
    with open(invalid_output, 'w', encoding='utf-8') as f:
        json.dump(invalid_data, f, indent=4, ensure_ascii=False)

    print("Processing complete.")
    print(f"Valid records: {len(valid_data)}")
    print(f"Invalid records: {len(invalid_data)}")


# Example usage
folder_path = "./dataset/phones/"
output_file = "./dataset/phones/phone_restructure/"
read_and_clean_json(folder_path, f"{output_file}valid.json", f"{output_file}invalid.json")