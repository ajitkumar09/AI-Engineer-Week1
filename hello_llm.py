import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API key from .env
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Create Groq client
client = Groq(api_key=api_key)

# Ask a question
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in simple words."
        }
    ],
    temperature=0.7,
    max_tokens=300,
)

# Print AI response
print("\n🤖 AI Response:\n")
print(response.choices[0].message.content)