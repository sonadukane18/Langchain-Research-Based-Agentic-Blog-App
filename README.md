# Scalable Multi-Agent Web Application Built Using LangChain

Welcome to the **AI Agentic Content Writer**! This is a simple, powerful application that automatically writes high-quality, well-researched blog posts for you using artificial intelligence. 

Instead of just asking an AI to write a blog post and getting generic text, this app uses a "multi-agent" approach. This means multiple AI assistants work together step-by-step to research, analyze, and finally write the perfect post for your chosen topic.

## How It Works

Behind the scenes, there is a pipeline of 3 specialized AI agents working together:

1. **🕵️ Researcher Agent:** First, this agent scours the internet using the Tavily Search engine to gather the latest facts, trends, and relevant information about your topic.
2. **📊 Competitor Agent:** Next, this agent looks at what top-ranking websites are already doing. It analyzes your competitors so your post can stand out.
3. **✍️ Writer Agent:** Finally, this agent takes all the research and competitor data and uses a powerful Large Language Model (Groq / Llama 3.3 70B) to draft a structured, engaging, and comprehensive blog post.

## What You Need to Run It

To use this app, you need a few API keys (passwords to let your app talk to external AI services):
- **Groq API Key:** To power the AI writing agent.
- **Tavily API Key:** To power the web-searching capabilities.

## Setup Instructions

If you'd like to run this app on your own computer, simply follow these steps:

1. **Install the required libraries:**
   Open your terminal and run the following command to install the necessary tools:
   ```bash
   pip install -r requirements.txt
   ```

2. **Add Your API Keys:**
   Create a new file named `.env` in the same folder as `app.py` and add your API keys like this:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

3. **Start the App:**
   Run the following command in your terminal to launch the user interface:
   ```bash
   streamlit run app.py
   ```

4. **Generate Articles:**
   The application will open in your web browser. Just type any topic you want to write about, hit "Generate Blog Post", and watch the AI do all the heavy lifting!

## Features

- **Beautiful Web Interface:** Easy-to-use visual dashboard built with Streamlit.
- **Real-time Progress Tracking:** Watch step-by-step as the AI agents conduct research, analyze competitors, and draft your content.
- **Downloadable Results:** Easily download the finished article as a Markdown file right from your browser.
- **Transparent Output:** You can view the raw research data and competitor analysis in separate tabs alongside your final blog post.

---
Built using Python, Streamlit, LangChain, Groq, and Tavily.
