from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import GoogleSearchTool
from agent_instructions import get_agent_instructions
from google.genai import types

from utils import wikipedia_tool, arxiv_tool, report_writer_tool


root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A research assistant that gathers information from Wikipedia, arXiv, and Google Search to create a summary report on a given topic.',
    instruction=get_agent_instructions(),
    tools=[
        wikipedia_tool,
        arxiv_tool,
        GoogleSearchTool(bypass_multi_tools_limit=True),
        report_writer_tool
    ],
    generate_content_config= types.GenerateContentConfig(
        safety_settings=[
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
                threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
            )
        ]
    )
)
