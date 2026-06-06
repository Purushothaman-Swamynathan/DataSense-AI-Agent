from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get API key from .env
api_key = os.getenv("OPENAI_API_KEY")

# Create OpenAI client
client = OpenAI(api_key=api_key)

def analyze_dataset(df):

    prompt = f"""
    Analyze this dataset:

    Rows: {len(df)}
    Columns: {len(df.columns)}

    Give:
    1. Summary
    2. Trends
    3. Recommendations
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content