from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from agent_instructions import get_orchestrator_agent_instructions
from wiki_agent import wiki_agent
from arxiv_agent import arxiv_agent
from report_writer_agent import report_writer_agent 
from web_search_agent import web_search_agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='The main controller for a multi-agent research team.',
    instruction=get_orchestrator_agent_instructions(),
    tools=[
        AgentTool(wiki_agent),
        AgentTool(arxiv_agent),
        AgentTool(report_writer_agent),
        AgentTool(web_search_agent),
    ]
)
