from pymongo import MongoClient
import copy

# -------- CONFIG --------
OLD_MONGO_URI = "mongodb://localhost:27017/"
NEW_MONGO_URI = "mongodb://localhost:27017/"

OLD_DB_NAME = "phone_db"
OLD_COLLECTION = "phones_latest"

NEW_DB_NAME = "phone_db"
NEW_COLLECTION = "Clean"
# ------------------------

def restructure_specifications(specs):
    nested_specs = {}

    for key, value in specs.items():
        if "|" in key:
            category, sub_key = key.split("|", 1)
            category = category.strip()
            sub_key = sub_key.strip()
        else:
            category = "General"
            sub_key = key.strip()

        if category not in nested_specs:
            nested_specs[category] = {}

        nested_specs[category][sub_key] = value

    return nested_specs


def migrate_data():
    # Connect to old DB
    old_client = MongoClient(OLD_MONGO_URI)
    old_db = old_client[OLD_DB_NAME]
    old_collection = old_db[OLD_COLLECTION]

    # Connect to new DB
    new_client = MongoClient(NEW_MONGO_URI)
    new_db = new_client[NEW_DB_NAME]
    new_collection = new_db[NEW_COLLECTION]

    # Optional: clear new collection before inserting
    new_collection.delete_many({})

    cursor = old_collection.find({})

    for document in cursor:
        new_doc = copy.deepcopy(document)

        # Remove old _id so Mongo creates new one
        new_doc.pop("_id", None)

        # Transform specifications
        if "specifications" in new_doc and isinstance(new_doc["specifications"], dict):
            new_doc["specifications"] = restructure_specifications(
                new_doc["specifications"]
            )

        new_collection.insert_one(new_doc)

    print("✅ Migration completed successfully!")


if __name__ == "__main__":
    migrate_data()