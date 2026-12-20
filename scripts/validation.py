import pandas as pd
from pathlib import Path

# Layihənin əsas qovluğu
BASE_DIR = Path(__file__).resolve().parent.parent

# Clean dataset yolu
file_path = BASE_DIR / "data" / "clean.csv"


# Fayl yoxlaması
if not file_path.exists():
    print("ERROR: clean.csv file not found")
    exit()

# Dataset oxunması
df = pd.read_csv(file_path)

print("Starting validation...\n")


# 1. Column yoxlaması
required_columns = [
    "application_id",
    "created_at",
    "status",
    "score"
]

missing_columns = set(required_columns) - set(df.columns)

if not missing_columns:
    print("Column validation: PASSED")
else:
    print("Column validation: FAILED")
    print("Missing columns:", missing_columns)


# 2. Duplicate yoxlaması
duplicates = df.duplicated().sum()

if duplicates == 0:
    print("Duplicate check: PASSED")
else:
    print("Duplicate check: FAILED")
    print("Duplicate rows:", duplicates)


# 3. Missing values yoxlaması
missing_values = df.isnull().sum().sum()

if missing_values == 0:
    print("Missing value check: PASSED")
else:
    print("Missing value check: FAILED")
    print("Missing values:", missing_values)


# 4. Status yoxlaması
allowed_status = [
    "ACCEPTED",
    "REJECTED",
    "PENDING"
]

invalid_status = df[~df["status"].isin(allowed_status)]

if len(invalid_status) == 0:
    print("Status validation: PASSED")
else:
    print("Status validation: FAILED")
    print("Invalid status count:", len(invalid_status))


# 5. Score yoxlaması
invalid_score = df[
    (df["score"] < 0) |
    (df["score"] > 100)
]

if len(invalid_score) == 0:
    print("Score validation: PASSED")
else:
    print("Score validation: FAILED")
    print("Invalid scores:", len(invalid_score))


print("\nValidation completed.")
