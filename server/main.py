from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

ui_dir = Path(__file__).resolve().parent.parent / "ui"
app.mount("/ui", StaticFiles(directory=ui_dir, html=True), name="ui")

client = AzureOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_ENDPOINT"),
    api_version="2024-12-01-preview",
)


class TextInput(BaseModel):
    text: str


@app.post("/analyze")
def analyze(input: TextInput):
    prompt = f"""Analyze the following text and return a JSON object with exactly these keys:

- "summary": a 4-line summary of the text (each line separated by \\n)
- "sentiment": one of "positive", "neutral", or "negative"
- "highlights": a list of objects, each with "sentence" (the key sentence from the original text that drove your sentiment choice) and "emoji" (a single emoji that represents that sentence's tone)

Return ONLY valid JSON, no markdown fences or extra text.

Text:
{input.text}"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # deployment name
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    import json
    result = json.loads(response.choices[0].message.content)
    return result
