from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY
from app.tools import TOOLS


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY,
    max_retries=1,
)

llm_with_tools = llm.bind_tools(TOOLS)