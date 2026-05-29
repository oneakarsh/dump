import json
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# --- MongoDB connection ---
client = MongoClient("mongodb://localhost:27017/")
db = client["phone_db"]
collection = db["Phones"]


def process_json(file_path):
    failures = []
    success_count = 0

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        print("JSON is not an array. Exiting.")
        return

    for index, record in enumerate(data):
        try:
            # Must be dictionary
            if not isinstance(record, dict):
                raise ValueError("Record is not a JSON object")

            # Example required field validation
            if not record.get("name"):
                raise ValueError("Missing required field: name")

            # Insert into MongoDB
            collection.insert_one(record)
            success_count += 1

        except (ValueError, PyMongoError) as e:
            failures.append({
                "index": index,
                "record": record,
                "reason": str(e)
            })

    # Save failures
    with open("mongo_insert_failures.json", "w", encoding="utf-8") as f:
        json.dump(failures, f, indent=4, ensure_ascii=False)

    print(f"Inserted: {success_count}")
    print(f"Failed: {len(failures)}")


# Run
process_json("./dataset/phones/phone_restructure/valid.json")