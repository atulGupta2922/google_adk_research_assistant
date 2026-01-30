from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import GoogleSearchTool

web_search_agent = Agent(
    model='gemini-2.5-flash',
    name='web_search_agent',
    description='An expert at searching the web to find relevant, up-to-date information on a topic using Google Search.',
    instruction='Your only task is to accept a research topic, use the `GoogleSearchTool` to find information about it, and return a concise summary of the search results.',
    tools=[GoogleSearchTool(bypass_multi_tools_limit=True)]
)