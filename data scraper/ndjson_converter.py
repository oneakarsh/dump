import json

input_file = "samsung_live_dataset.ndjson"
output_file = "samsung_phones.json"

with open(input_file, "r") as infile:
    data = [json.loads(line) for line in infile]

with open(output_file, "w") as outfile:
    json.dump(data, outfile, indent=4)

print("Conversion complete.")
