import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

# Explicitly use the Google GenAI (API key) integration, NOT Vertex AI
# (Vertex AI requires a GCP project and raises GoogleAuthError otherwise).
model = init_chat_model(
    model="gemini-3.8-flash",
    model_provider="google_genai",
    api_key=os.environ["GOOGLE_API_KEY"],
)

if __name__ == "__main__":
    # Quick smoke test - only runs when this file is executed directly,
    # NOT when imported by agent.py
    response = model.invoke("tell me something about the sun in 2 sentences")
    print(response.content)