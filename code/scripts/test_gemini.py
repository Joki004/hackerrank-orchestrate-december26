from dotenv import load_dotenv
from google import genai

load_dotenv("code/.env")
client = genai.Client()          # keep a reference so it stays open
response = client.models.generate_content(model="gemini-3.5-flash-lite", contents="Say OK")
print(response.text)
print(response.usage_metadata)   # token counts: what usage_report.md will need