from google.adk.agents.llm_agent import Agent
from utils import report_writer_tool

report_writer_agent = Agent(
    model='gemini-2.5-flash',
    name='report_writer_agent',
    description='An expert at writing content to a file.',
    instruction='You are a specialized agent whose only job is to use the report_writer_tool tool to write given text content to a specified file.',
    tools=[report_writer_tool]
)