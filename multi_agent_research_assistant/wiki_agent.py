from google.adk.agents.llm_agent import Agent
from utils import wikipedia_tool

wiki_agent = Agent(
    model='gemini-2.5-flash',
    name='wiki_agent',
    description='An expert at finding and summarizing information from Wikipedia.',
    instruction='You are a specialized agent and tour only task is to accept a research query and use the `wikipedia_tool` to find relevant information.',
    tools=[wikipedia_tool]
)