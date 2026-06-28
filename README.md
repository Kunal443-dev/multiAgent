# 🔬 ResearchMind: Multi-Agent AI Research System

ResearchMind is an elegant, multi-agent AI application built with **LangChain** and **Streamlit**. It coordinates four specialized AI agents to gather web search results, scrape top resources, draft a detailed research report, and evaluate/critique the final draft.

---

## 🚀 How It Works

The research pipeline executes in four sequential stages:
1. **🔍 Search Agent**: Uses the Tavily API to gather recent and reliable snippets and URLs on your research topic.
2. **📄 Reader Agent**: Selects the most relevant URL and scrapes full text content for deeper analysis.
3. **✍️ Writer Chain**: Consolidates the research and drafts a highly-structured markdown report (Introduction, Key Findings, Conclusion, Sources).
4. **🧐 Critic Chain**: Critically reviews the drafted report, provides constructive feedback, and scores it.

---

## 🛠️ Local Setup

### 1. Install Dependencies
Ensure you have Python 3.9+ installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your API credentials:
```bash
cp .env.example .env
```
Inside `.env`, populate:
* `OPENAI_API_KEY`: Your OpenAI API key (used for the `gpt-4o-mini` agents).
* `TAVILY_API_KEY`: Your Tavily API key (used for web searches).

---

## 💻 Running the Application

### Option A: Interactive Web UI (Recommended)
Launch the Streamlit web application:
```bash
streamlit run app.py
```
Open your browser to the URL displayed in the terminal (usually `http://localhost:8501`).

### Option B: Terminal Command Line
Run the pipeline directly in your console:
```bash
python pipeline.py
```
Enter a research topic when prompted.

---

## 📦 Project Structure

* `app.py`: Streamlit application incorporating custom styles, responsive layouts, and step-by-step progress feedback.
* `pipeline.py`: Console entry point for executing the research pipeline directly.
* `agents.py`: Agent/Chain orchestration code, model setup, prompts, and LangChain `create_agent` wiring.
* `tools.py`: LangChain-integrated custom tools for Tavily search and BeautifulSoup webpage scraping.
* `requirements.txt`: Python package requirements.
* `.env.example`: Template for configuration variables.

---

## ☁️ Deployment Guide

This project is fully ready to deploy to **Streamlit Community Cloud**, **Hugging Face Spaces**, or other cloud hosting providers.

### Deploying to Streamlit Community Cloud:
1. Push this codebase to a public GitHub repository.
2. Visit [share.streamlit.io](https://share.streamlit.io) and log in.
3. Click **New app**, select your repository, branch, and specify `app.py` as the main file path.
4. Click **Advanced settings...** before deploying.
5. In the **Secrets** section, add your API keys:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key"
   TAVILY_API_KEY = "your-tavily-api-key"
   ```
6. Click **Deploy**. Your app will automatically build, install dependencies from `requirements.txt`, and start running!
