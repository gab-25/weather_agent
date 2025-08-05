from google.adk import Agent

from weather_agent import prompt
from weather_agent.tools.weather_tool import get_weather

root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="A wather agent",
    instruction=prompt.ROOT_AGENT_INSTR,
    tools=[get_weather]
)
