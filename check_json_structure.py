import os, json

folder = "cricsheet_json"
sample_file = None

# Pick the first JSON file
for f in os.listdir(folder):
    if f.endswith(".json"):
        sample_file = os.path.join(folder, f)
        break

if not sample_file:
    print("❌ No JSON files found in cricsheet_json folder!")
else:
    print(f"📄 Checking structure of: {sample_file}")
    with open(sample_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Print top-level keys
    print("\nTop-level keys:")
    print(data.keys())

    # Print info block
    print("\nInfo block:")
    print(json.dumps(data.get("info", {}), indent=2))
