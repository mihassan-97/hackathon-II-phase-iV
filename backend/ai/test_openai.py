import os
import openai
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

response = openai.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello, can you summarize my tasks?"}]
)

print(response.choices[0].message.content)
