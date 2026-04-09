"""
Competitor Analysis Agent
Uses Groq LLM + Tavily Search to analyze top competitor blogs on a topic.
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from utils.prompts import COMPETITOR_SYSTEM_PROMPT, COMPETITOR_HUMAN_PROMPT

load_dotenv()


def create_competitor_agent():
    """Create and return the competitor analysis agent."""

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
        ("system", COMPETITOR_SYSTEM_PROMPT),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # Create agent and executor
    agent = create_tool_calling_agent(llm, [search_tool], prompt)
    agent_executor = AgentExecutor(agent=agent, tools=[search_tool], verbose=True)

    return agent_executor


def run_competitor_agent(topic: str, progress_callback=None) -> str:
    """
    Run the competitor agent to analyze top articles on a topic.

    Args:
        topic: The topic to analyze
        progress_callback: Optional callback to report progress

    Returns:
        Competitor analysis report as a string
    """
    if progress_callback:
        progress_callback("Initializing competitor analysis agent...")

    agent = create_competitor_agent()

    if progress_callback:
        progress_callback("Searching for and analyzing top competitor blogs...")

    # Invoke the agent
    input_text = COMPETITOR_HUMAN_PROMPT.format(topic=topic)
    result = agent.invoke({"input": input_text})

    if progress_callback:
        progress_callback("Competitor analysis complete!")

    return result["output"]
