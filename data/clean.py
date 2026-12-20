import pandas as pd
from pathlib import Path

# Layihənin əsas qovluğu
BASE_DIR = Path(__file__).resolve().parent.parent

# Fayl yolları
input_file = BASE_DIR / "data" / "raw.csv"
output_file = BASE_DIR / "data" / "clean.csv"


# Dataset oxunması
df = pd.read_csv(input_file)

print("Raw dataset loaded successfully")


# Status formatının düzəldilməsi
df["status"] = df["status"].str.upper()


# Boş dəyərlərin yoxlanması
df = df.drop_duplicates()


# Clean dataset saxlanılması
df.to_csv(output_file, index=False)

print("Cleaning completed successfully")
print(f"Saved file: {output_file}")
