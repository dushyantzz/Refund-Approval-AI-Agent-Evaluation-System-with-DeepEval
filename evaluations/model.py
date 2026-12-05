import os

from dotenv import load_dotenv
from deepeval.models import GeminiModel

load_dotenv()

# DeepEval's native Gemini judge model. It authenticates with your
# GOOGLE_API_KEY via the google-genai SDK (a bare model string would
# instead be routed through DeepEval's gateway).
eval_model = GeminiModel(
    model="gemini-3.8-flash",
    api_key=os.environ["GOOGLE_API_KEY"],
)