import os,json,time
from json import JSONDecodeError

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

def ask(prompt):
    try:
        response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as er:
        print("Unexpected error:", er)
        
##PROMPT_V1 = "Extract the details from this invoice:\n\n{text}"

##PROMPT_V2 = "Extract the vendor name, total amount and invoice date from this invoice:\n\n{text}"

PROMPT_V3 = """You extract data from invoice text.
Return exactly three lines:
vendor: <vendor name>
amount: <total amount payable as a plain number, no currency symbol or commas>
date: <invoice date as YYYY-MM-DD>

Rules:
- Dates in the text are written day first (day/month/year).
- Use the final total payable, not a subtotal.
- If a value is missing, write: null

Invoice text:
{text}"""
try:
    with open("invoice_texts.json") as f:
        invoices=json.load(f)
    for item in invoices:
        print("=== INVOICE ",item["id"]," ====")
       ## print("V1:", ask(PROMPT_V1.format(text=item["text"])))
       ## print("V2:", ask(PROMPT_V2.format(text=item["text"])))
        ## print("V3:",ask(PROMPT_V3.format(text=item["text"])))
        print( ask(PROMPT_V3.format(text=item["text"])))
        ##print("Expected: ", item["expected"])
        time.sleep(2)
    f.close()
except FileNotFoundError:
    print("File not found in the directory")
except JSONDecodeError:
    print("JSON Error in the file")
except (KeyError,ValueError,TypeError) as err:
    print("Error Occurred: ", err)
