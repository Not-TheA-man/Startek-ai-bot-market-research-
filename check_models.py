import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Set GROQ_API_KEY in .env or environment to list Groq models.")
    raise SystemExit(1)

try:
    import requests

    response = requests.get(
        "https://api.groq.com/openai/v1/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=30,
    )
    response.raise_for_status()
    print("Available Groq models:")
    for model in response.json().get("data", []):
        print(f"  {model['id']}")
except Exception as e:
    print("Error listing Groq models:", e)
