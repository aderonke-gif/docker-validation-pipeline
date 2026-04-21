import csv
import sys

print("Starting validation...")

with open("/data/dataset.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    headers = reader.fieldnames

# Check 1: Required columns exist
required = ["id", "label", "feature_1"]
missing = [c for c in required if c not in headers]
if missing:
    print(f"❌ Missing columns: {missing}")
    sys.exit(1)
print("✅ Column check passed")

# Check 2: No empty values
for i, row in enumerate(rows):
    for col in required:
        if not row[col].strip():
            print(f"❌ Empty value in row {i+1}, column '{col}'")
            sys.exit(1)
print("✅ Null check passed")

# Check 3: ID must be unique
ids = [row["id"] for row in rows]
if len(ids) != len(set(ids)):
    print("❌ Duplicate IDs found!")
    sys.exit(1)
print("✅ ID uniqueness check passed")

print("🎉 All validations passed! Safe to proceed.")
