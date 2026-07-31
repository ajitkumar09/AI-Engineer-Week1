import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read API keys
groq_api_key = os.getenv("GROQ_API_KEY")
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

# Check if keys are available
if groq_api_key:
    print("✅ GROQ API Key loaded successfully")
else:
    print("❌ GROQ API Key not found")

if qdrant_url:
    print("✅ Qdrant URL loaded successfully")
else:
    print("❌ Qdrant URL not found")

if qdrant_api_key:
    print("✅ Qdrant API Key loaded successfully")
else:
    print("❌ Qdrant API Key not found")