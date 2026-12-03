from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from config import GEMINI_API_KEY
from prompts import system_prompt
from tools import get_weather, get_current_time, tavily_search


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=GEMINI_API_KEY,
)

agent = create_agent(
    model=llm,
    system_prompt=system_prompt,
    tools=[get_weather, get_current_time, tavily_search],

)

def ask_agent(question: str):
    try:
        response = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })
        return response["messages"][-1].content[0]["text"]
    except Exception as e:
        return f"Error: {e}"
