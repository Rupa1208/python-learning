import os
from dotenv import load_dotenv
from openai import (OpenAI,APITimeoutError, RateLimitError,
                    AuthenticationError, NotFoundError, APIConnectionError)
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key:
    print("GROQ_API_KEY is missing - check your .env file")
if not model:
    print("GROQ_MODEL is missing - check your .env file")
try:
    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=api_key,
        timeout=30
    )

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "What is an invoice? Give a short answer"}],
    )
    print(response.choices[0].message.content)
except APITimeoutError:
    print("The request timed out - try again")
except RateLimitError:
    print("Rate limit reached - wait a minute and retry")
except AuthenticationError:
    print("API key rejected - check the key")
except NotFoundError:
    print("Model name not found - check the model list")
except APIConnectionError:
    print("Could not connect - check your internet")
except Exception as e:
    print("Unexpected error:", e)

