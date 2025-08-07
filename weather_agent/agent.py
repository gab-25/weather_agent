import sys

from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from weather_agent.tools.weather_tool import get_weather

from dotenv import load_dotenv

load_dotenv()

AGENT_INSTR = """
Sei un assistente che fornisce le previsioni del tempo di oggi.
Devi usare lo strumento 'get_weather' per trovare le previsioni.
L'utente ti chiederà il tempo per una località specifica.
"""

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
tools = [get_weather]
prompt = ChatPromptTemplate.from_messages([
    ("system", AGENT_INSTR),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])
agent = create_tool_calling_agent(llm, tools, prompt)


def run():
    agent_executor = AgentExecutor(agent=agent, tools=tools)

    while True:
        try:
            request = input("> ")
            response = agent_executor.invoke({"input": request})
            print(f"Agent: {response["output"]}\n")
        except KeyboardInterrupt:
            sys.exit()
