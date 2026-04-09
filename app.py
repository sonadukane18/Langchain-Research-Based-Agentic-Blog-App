import streamlit as st
import time
import os
from dotenv import load_dotenv

# Import our agents
from agents.researcher import run_research_agent
from agents.competitor import run_competitor_agent
from agents.writer import run_writer_agent

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="AI Agentic Content Writer",
    page_icon="✍️",
    layout="wide",
)

# Custom CSS for a better look
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00FFAA;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #A0AEC0;
        margin-bottom: 2rem;
    }
    .agent-pipeline {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #1E293B;
        border: 1px solid #334155;
    }
</style>
""", unsafe_allow_html=True)


def check_api_keys():
    """Verify that required API keys are present."""
    groq_key = os.getenv("GROQ_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")
    
    missing = []
    if not groq_key or groq_key == "your_groq_api_key_here":
        missing.append("GROQ_API_KEY")
    if not tavily_key or tavily_key == "your_tavily_api_key_here":
        missing.append("TAVILY_API_KEY")
        
    return missing


def main():
    st.markdown('<p class="main-header">AI Content Writer Agents</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">LangChain + Groq + Tavily Multi-Agent Pipeline</p>', unsafe_allow_html=True)

    # Sidebar for API key status
    with st.sidebar:
        st.header("⚙️ Configuration")
        missing_keys = check_api_keys()
        
        if missing_keys:
            st.error(f"Missing API Keys: {', '.join(missing_keys)}")
            st.info("Please add them to your `.env` file.")
            st.stop()
        else:
            st.success("API Keys Loaded successfully!")
            
        st.markdown("---")
        st.markdown("### Agent Pipeline Architecture")
        st.markdown("""
        1. **Researcher Agent**: Uses Tavily Search to gather facts and trends.
        2. **Competitor Agent**: Uses Tavily Search to analyze top-ranking posts.
        3. **Writer Agent**: Uses Groq LLM (Llama 3.3 70B) to write the final structured post.
        """)
        
    # Main content area
    topic = st.text_input("Enter a blog topic:", placeholder="e.g., The Future of AI Agents in 2026")
    
    if st.button("Generate Blog Post", type="primary"):
        if not topic:
            st.warning("Please enter a topic first.")
            return

        st.session_state.blog_output = ""
        st.session_state.research = ""
        st.session_state.competitors = ""

        with st.container():
            st.markdown('<div class="agent-pipeline">', unsafe_allow_html=True)
            
            # Step 1: Research
            with st.status("🕵️ Step 1/3: Researching Topic...", expanded=True) as status:
                st.write("Initializing Researcher Agent...")
                research_data = run_research_agent(
                    topic, 
                    progress_callback=lambda msg: st.write(msg)
                )
                st.session_state.research = research_data
                status.update(label="🕵️ Step 1/3: Research Complete!", state="complete", expanded=False)

            # Step 2: Competitor Analysis
            with st.status("📊 Step 2/3: Analyzing Competitors...", expanded=True) as status:
                st.write("Initializing Competitor Agent...")
                competitor_data = run_competitor_agent(
                    topic,
                    progress_callback=lambda msg: st.write(msg)
                )
                st.session_state.competitors = competitor_data
                status.update(label="📊 Step 2/3: Competitor Analysis Complete!", state="complete", expanded=False)

            # Step 3: Blog Generation
            with st.status("✍️ Step 3/3: Drafting Final Blog Post...", expanded=True) as status:
                st.write("Feeding data to Writer Agent...")
                blog_content = run_writer_agent(
                    topic,
                    st.session_state.research,
                    st.session_state.competitors,
                    progress_callback=lambda msg: st.write(msg)
                )
                st.session_state.blog_output = blog_content
                status.update(label="✍️ Step 3/3: Blog Ready!", state="complete", expanded=False)

            st.markdown('</div>', unsafe_allow_html=True)
            st.success("Agent pipeline finished successfully!")

    # Display Results
    if "blog_output" in st.session_state and st.session_state.blog_output:
        st.markdown("---")
        
        # Tabs to show everything
        tab1, tab2, tab3 = st.tabs(["📝 Final Blog Post", "🕵️ Research Data", "📊 Competitor Analysis"])
        
        with tab1:
            st.markdown(st.session_state.blog_output)
            st.download_button(
                label="Download Markdown",
                data=st.session_state.blog_output,
                file_name=f"{topic.replace(' ', '_').lower()}.md",
                mime="text/markdown"
            )
            
        with tab2:
            st.markdown(st.session_state.research)
            
        with tab3:
            st.markdown(st.session_state.competitors)


if __name__ == "__main__":
    main()
