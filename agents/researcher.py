"""
Topic Research Agent
Uses Groq LLM + Tavily Search to gather comprehensive information about a topic.
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from utils.prompts import RESEARCH_SYSTEM_PROMPT, RESEARCH_HUMAN_PROMPT

load_dotenv()


def create_research_agent():
    """Create and return the topic research agent."""

    # Initialize Groq LLM
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_tokens=1024,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    # Initialize Tavily Search tool
    search_tool = TavilySearchResults(
        max_results=2,
        api_key=os.getenv("TAVILY_API_KEY"),
    )

    # Create prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", RESEARCH_SYSTEM_PROMPT),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # Create agent and executor
    agent = create_tool_calling_agent(llm, [search_tool], prompt)
    agent_executor = AgentExecutor(agent=agent, tools=[search_tool], verbose=True)

    return agent_executor


def run_research_agent(topic: str, progress_callback=None) -> str:
    """
    Run the research agent to gather information about a topic.

    Args:
        topic: The topic to research
        progress_callback: Optional callback to report progress

    Returns:
        Research brief as a string
    """
    if progress_callback:
        progress_callback("Initializing research agent...")

    agent = create_research_agent()

    if progress_callback:
        progress_callback("Searching the web for topic information...")

    # Invoke the agent
    input_text = RESEARCH_HUMAN_PROMPT.format(topic=topic)
    result = agent.invoke({"input": input_text})

    if progress_callback:
        progress_callback("Topic research complete!")

    return result["output"]
