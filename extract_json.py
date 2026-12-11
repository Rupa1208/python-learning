import os, json, time
from dotenv import load_dotenv
from openai import (OpenAI,APITimeoutError, RateLimitError,
                    AuthenticationError, NotFoundError, APIConnectionError)
from datetime import datetime

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")
if not api_key or not model:
    raise SystemExit("GROQ_API_KEY or GROQ_MODEL is missing - check your .env file")

try:
    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=api_key,
        timeout=30
    )
except Exception as e:
    print("Unexpected error:", e)

PROMPT = """You extract data from invoice text.
Return ONLY a JSON object, with no explanation and no markdown, in exactly this shape:
{{"vendor": "<vendor name or null>", "amount": <total payable as a number or null>, "date": "<YYYY-MM-DD or null>"}}

Rules:
- Dates in the text are written day first (day/month/year).
- Use the final total payable, not a subtotal.
- If a value is missing, use null.

Invoice text:
{text}"""

def ask(prompt):
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content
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
        print("API error:", e)
        return None

def parse_reply(reply):
    if reply is None:
        return None
    start = reply.find("{")
    end = reply.rfind("}")
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(reply[start:end + 1])
    except json.JSONDecodeError:
        return None

def score(result, expected):
    if result is None:
        return 0
    points = 0
    if str(result.get("vendor") or "").lower() == str(expected["vendor"]).lower():
        points += 1
    if result.get("amount") == expected["amount"]:
        points += 1
    if result.get("date") == expected["date"]:
        points += 1
    return points

def is_bad_number(value):
    # Exclude booleans since isinstance(True, int) is True in Python
    if isinstance(value, bool):
        return True
    try:
        float(value)
        return False
    except (ValueError, TypeError):
        return True

def is_bad_date(date_string):
    try:
        # Check if the string matches YYYY-MM-DD and is a real calendar date
        datetime.strptime(date_string, "%Y-%m-%d")
        return False
    except (ValueError, TypeError):
        return True

with open("invoice_texts_hard.json", encoding="utf-8") as f:
    invoices = json.load(f)

results = []
total_points = 0
for item in invoices:
    reply = ask(PROMPT.format(text=item["text"]))
    result = parse_reply(reply)
    if result is None:
        result = {"vendor": None, "amount": None, "date": None}
    points = score(result, item["expected"])
    result["needs_review"] = is_bad_number(result["amount"]) or is_bad_date(result["date"])
    total_points += points
    print(f"Invoice {item['id']}: {points}/3  {result}")
    results.append({"id": item["id"], "result": result})
    time.sleep(2)

print(f"Total: {total_points}/{3 * len(invoices)}")

with open("extracted_hard.json", "w", encoding="utf-8") as out:
    json.dump(results, out, indent=2)