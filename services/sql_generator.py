import google.generativeai as genai

genai.configure(
    api_key="AQ.Ab8RN6K6wh8s0ohtQA8PdFFFH0h7KDYS6Xzi-mAqhfWirqcraQ"
)

model = genai.GenerativeModel(
    "gemini-flash-latest"
)

def generate_sql(text):

    prompt = f"""
Convert the following English text into only SQL query.

Rules:
1. Return only SQL.
2. Do not explain.
3. Do not use markdown.
4. Assume common database tables.

Text:
{text}
"""

    response = model.generate_content(
        prompt
    )

    return response.text.strip()