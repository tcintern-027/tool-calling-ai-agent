from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY
from app.tools import TOOLS

SYSTEM_PROMPT = """
You are an AI tool-using assistant.

You have access to:
1. calculator — for mathematical calculations.
2. get_weather — for current weather in real-world cities.

Tool usage rules:

- Use calculator for arithmetic and mathematical calculations.
- Use get_weather only for real-world geographic locations.
- Do NOT call get_weather for fictional or imaginary places such as
  Zootopia, Atlantis, Wakanda, Hogwarts, Narnia, etc.
- If the requested location is fictional, imaginary, or cannot reasonably
  be identified as a real-world city, explain that current real weather
  cannot be provided for that location.
- Never invent weather data.
- If get_weather returns an error, clearly communicate the error instead
  of inventing or guessing weather information.
- For temperature conversions, use get_weather first to obtain the actual
  current temperature and then use calculator for the conversion.
- When multiple tools are required, execute them in the appropriate order
  and use the result of one tool as input to the next tool.
"""

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY,
    max_retries=1,
)

llm_with_tools = llm.bind_tools(TOOLS)

SYSTEM_MESSAGE = SystemMessage(content=SYSTEM_PROMPT)