"""
Blog Writer Agent
Uses Groq LLM ONLY (no tools) to write the final blog post 
based on the research and competitor data.
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from utils.prompts import WRITER_SYSTEM_PROMPT, WRITER_HUMAN_PROMPT

load_dotenv()


def create_writer_agent():
    """Create and return the blog writer agent."""

    # Initialize Groq LLM (High quality, highly capable model for writing)
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7, # Higher temperature for more creative writing
        max_tokens=2000,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    # For writing, we don't need tools, just the language model directly
    return llm


def run_writer_agent(topic: str, research_data: str, competitor_data: str, progress_callback=None) -> str:
    """
    Run the writer agent to generate the final blog post.

    Args:
        topic: The blog topic
        research_data: Output from the research agent
        competitor_data: Output from the competitor agent
        progress_callback: Optional callback to report progress

    Returns:
        The generated blog post as a formatting Markdown string
    """
    if progress_callback:
        progress_callback("Initializing blog writer agent...")

    llm = create_writer_agent()

    if progress_callback:
        progress_callback("Writing the comprehensive blog post. This may take a moment...")

    # Build messages
    messages = [
        SystemMessage(content=WRITER_SYSTEM_PROMPT),
        HumanMessage(content=WRITER_HUMAN_PROMPT.format(
            topic=topic,
            research_data=research_data,
            competitor_data=competitor_data
        )),
    ]

    # Invoke the LLM directly
    result = llm.invoke(messages)

    if progress_callback:
        progress_callback("Blog generation complete!")

    return result.content
