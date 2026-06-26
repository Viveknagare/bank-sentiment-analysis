from openai import OpenAI
from dotenv import load_dotenv
import os
import pandas as pd
import json
from pathlib import Path
import time

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("✅ OpenAI Client Initialized Successfully")

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(BASE_DIR / "data" / "processed" / "cleaned_dataset.csv")

print(f"Dataset Loaded: {len(df)} articles")

new_columns = ["Driver", "Sub Driver", "Reason"]

for col in new_columns:
    if col not in df.columns:
        df[col] = ""
        
print(df.columns)

# because empty columns have float datatype and may cause error when we will put string into it
if "Driver" not in df.columns:
    df["Driver"] = ""

if "Sub Driver" not in df.columns:
    df["Sub Driver"] = ""

if "Reason" not in df.columns:
    df["Reason"] = ""

def build_prompt(article):
    prompt = f"""
    You are an expert BFSI Reputation Intelligence Analyst.
    
    Your task is to classify the following news article.
    
    You MUST choose ONLY ONE Driver and ONLY ONE Sub Driver from the taxonomy below.
    
    DRIVERS AND SUB DRIVERS
    
    1. Brand Perception
       - Thought Leadership
    
    2. Product Strategy
       - Product Launches / Positioning / Pricing / Offers
    
    3. Brand Visibility & Marketing
       - Campaigns / Sponsorships / Brand Ambassador / Awareness
    
    4. User Experience
       - Product & Service Quality
       - Customer Support & Complaint Resolution
       - Digital & Omnichannel Experience
    
    5. Responsible Business Practices
       - Regulatory Compliance & Ethical Governance
       - Social Impact & Community (CSR)
    
    Sentiment must be ONLY one of:
    - Positive
    - Neutral
    - Negative
    
    Return ONLY valid JSON in this format.
    
    {{
        "driver": "",
        "sub_driver": "",
        "sentiment": "",
        "reason": ""
    }}
    
    Reason should be less than 30 words.
    
    Article:
    
    {article}
    """
    
    return prompt

def process_article(df, index):
    """
    Process one article and update the dataframe.
    """

    try:
        article = df.loc[index, "content"]

        result = classify_article(article)

        classification = json.loads(result)

        df = update_dataframe(df, index, classification)

        return df

    except Exception as e:

        print(f"❌ Error processing article {index + 1}: {e}")

        df.loc[index, "Driver"] = "ERROR"
        df.loc[index, "Sub Driver"] = "ERROR"
        df.loc[index, "Reason"] = str(e)

        return df


def update_dataframe(df, index, classification):
    """
    Updates the dataframe with the LLM classification.
    """

    df.loc[index, "Driver"] = classification["driver"]
    df.loc[index, "Sub Driver"] = classification["sub_driver"]
    df.loc[index, "Reason"] = classification["reason"]

    return df


def classify_article(article):

    prompt = build_prompt(article)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert financial news analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    return response.choices[0].message.content

# result = classify_article(article)

# classification = json.loads(result)

# print("\n========== GPT RESPONSE ==========\n")
# print("\nDriver:", classification["driver"])
# print("Sub Driver:", classification["sub_driver"])
# print("Sentiment:", classification["sentiment"])
# print("Reason:", classification["reason"])


# # df.loc[0, "Driver"] = classification["driver"]
# # df.loc[0, "Sub Driver"] = classification["sub_driver"]
# # df.loc[0, "Reason"] = classification["reason"]
# # instead of above write 
# df = update_dataframe(df, 0, classification)

def process_dataset(df):

    total_articles = len(df)

    for index in df.index:   # Keep 3 for now

        print("=" * 60)
        print(f"Processing Article {index + 1}/{total_articles}")

        df = process_article(df, index)

        print("✅ Completed")
        time.sleep(1)
    return df

df = process_dataset(df)
print(df[["Title", "Driver", "Sub Driver", "Reason"]].head())

output_path = BASE_DIR / "data" / "processed" / "classified_dataset.csv"

df.to_csv(output_path, index=False)

print(f"\n✅ Classified dataset saved to:\n{output_path}")

print(df[["Driver", "Sub Driver", "Reason"]].head())

