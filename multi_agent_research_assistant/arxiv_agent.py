from google.adk.agents.llm_agent import Agent
from utils import arxiv_tool

arxiv_agent = Agent(
    model='gemini-2.5-flash',
    name='arxiv_agent',
    description='An expert at finding and summarizing academic papers from the arXiv repository.',
    instruction='You are a specialized agent whose only job is to search arXiv for academic papers on a given topic. Use the arxiv_tool to find them.',
    tools=[arxiv_tool]
)