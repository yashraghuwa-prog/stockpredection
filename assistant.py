from google import genai
from google.genai import types
from price_tool import get_price_summary
from report_tool import search_report

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=input("Ask: "),
    config=types.GenerateContentConfig(tools=[get_price_summary, search_report]),
)
print(response.text)