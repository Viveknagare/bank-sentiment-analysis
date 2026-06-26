import pandas as pd
import numpy as np
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_excel(BASE_DIR / "data" / "processed" / "Dataset.xlsx")

print("\n========== FIRST 5 RECORDS ==========\n")
print(df.head())

print("\n========== DATASET SHAPE ==========\n")
print(df.shape)

print("\n========== COLUMN INFORMATION ==========\n")
print(df.info())

print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())

print("\n========== DUPLICATE ROWS ==========\n")
print(df.duplicated().sum())

print("\n========== DUPLICATE URLS ==========\n")
print(df["URL"].duplicated().sum())

print("\n========== DUPLICATE TITLES ==========\n")
print(df["Title"].duplicated().sum())

print("\n========== DUPLICATE HIT SENTENCES ==========\n")
print(df["Hit Sentence"].duplicated().sum())

# //actual duplicate values in hit sentence
print(
    df["Hit Sentence"]
      .dropna()
      .duplicated()
      .sum()
)

# duplicate row remove

print(f"Rows before removing duplicates: {len(df)}")

df = df.drop_duplicates()

print(f"Rows after removing duplicates: {len(df)}")

# duplicate url remove

print(f"Rows before removing duplicate URLs: {len(df)}")

df = df.drop_duplicates(subset=["URL"])

print(f"Rows after removing duplicate URLs: {len(df)}")

# clean columns
text_columns = [
    "Title",
    "Opening Text",
    "Hit Sentence",
    "Source Name"
]

for col in text_columns:
    df[col] = (
        df[col]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )
    
    
# create column content to send it to LLM
def create_content(row):
    parts = []

    if row["Title"]:
        parts.append(f"Title: {row['Title']}")

    if row["Hit Sentence"]:
        parts.append(f"Hit Sentence: {row['Hit Sentence']}")

    if row["Opening Text"]:
        parts.append(f"Opening Text: {row['Opening Text']}")

    return "\n".join(parts)

df["content"] = df.apply(create_content, axis=1)

# check for the content column
print("\n========== SAMPLE CONTENT ==========\n")
print(df["content"].head(5))

#check for empty content cells
empty_content = (df["content"].str.strip() == "").sum()
print(f"\nEmpty content rows: {empty_content}")

#reset the index value
df = df.reset_index(drop=True)

print("\n========== FINAL SUMMARY ==========")
print(f"Total Records: {len(df)}")
print(f"Columns: {list(df.columns)}")


# here it shows that we have successfully added the content column
if "content" in df.columns:
    print("✅ Content column exists")
else:
    print("❌ Content column not found")
    

#drop driver and subdriver as they are not required right now
df = df.drop(columns=["Driver", "Sub Driver"])

print(df.head())

#saved the clean dataset
output_path = "data/processed/cleaned_dataset.csv"

df.to_csv(output_path, index=False)
