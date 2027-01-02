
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

def ask(question: str) -> str:
    start = time.time()

    key = "answer:" + question.strip().lower()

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

    seconds = time.time() - start

    print(answer)
    print(f"Took {seconds:.2f} seconds")

    history.insert_one({
        "question": question,
        "answer": answer,
        "cached": cached,
        "seconds": seconds,
        "created_at": datetime.now(timezone.utc),
    })

    return answer


question = input("Ask: ")
ask(question)
