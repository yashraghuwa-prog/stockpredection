
from google import genai
from google.genai import types
from price_tool import get_price_summary
from report_tool import search_report
from forecast_tool import forecast_next_close
import time
import redis

from datetime import datetime, timezone
from pymongo import MongoClient

history = MongoClient("mongodb://localhost:27017")["stocks"]["chats"]
cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

question = input("Ask: ")
key = "answer:" + question.strip().lower()

start = time.time()


answer = cache.get(key)
cached = answer is not None

if answer is None:
    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            tools=[
                get_price_summary,
                search_report,
                forecast_next_close
            ]
        )
    )

    answer = response.text
    cache.setex(key, 3600, answer)

print(answer)
print(f"Took {time.time() - start:.2f} seconds")

history.insert_one({
    "question": question,
    "answer": answer,
    "cached": cached,
    "seconds": time.time() - start,
    "created_at": datetime.now(timezone.utc),
})

for chat_doc in history.find().sort("created_at", -1).limit(3):
    print(
        chat_doc["question"],
        "->",
        round(chat_doc["seconds"], 2),
        "s",
        "Cached:",
        chat_doc["cached"]
    )
