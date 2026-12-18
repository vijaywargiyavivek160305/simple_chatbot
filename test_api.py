import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables from the .env file
load_dotenv(override=True)

# 2. Read the Groq API key safely
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found! Please check your .env file.")

# 3. Initialize the official Groq client
client = Groq(api_key=groq_api_key)

# 4. Send a simple test prompt to an active model on your Groq account
print("Connecting to Groq API...")

try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "Say hello and confirm you are working in one short sentence.",
            }
        ],
        max_tokens=512,
    )
    print("Connection Successful!")
    print("AI Response:", response.choices[0].message.content)
except Exception as error:
    print("API Test Failed:", error)