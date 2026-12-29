# AI Smart Chatbot – LLM Powered

A clean, modern, dark-themed ChatGPT-style AI chatbot built with **Python**, **Streamlit**, **LangChain**, and the **Groq API** (`openai/gpt-oss-120b`).

## Features

- Modern ChatGPT-style dark interface
- Conversation history within the session
- Clickable example questions & welcome screen
- Sidebar with project details and **Clear Chat** button
- Loading spinner and graceful error handling
- Secure API key configuration via `.env` (local) and `st.secrets` (Streamlit Community Cloud)

## Tech Stack

- **Python**
- **Streamlit**
- **LangChain** (`langchain-groq`, `langchain-core`)
- **Groq API** (`openai/gpt-oss-120b`)
- **python-dotenv**

## Local Setup

1. Clone or open the `AI_Smart_Chatbot` folder.
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add your Groq API key to `.env`:
   ```env
   GROQ_API_KEY=gsk_your_actual_groq_api_key
   ```
5. Run the app:
   ```bash
   streamlit run app.py
   ```

## Deploy to Streamlit Community Cloud

1. **Create a GitHub Repository:**
   - Go to [github.com/new](https://github.com/new) and create a new repository (e.g., `AI_Smart_Chatbot`).
   - Push this project to GitHub (make sure `.env` is **not** committed — `.gitignore` already excludes it):
     ```bash
     git init
     git add .
     git commit -m "Initial commit: AI Smart Chatbot"
     git branch -M main
     git remote add origin https://github.com/<your-username>/AI_Smart_Chatbot.git
     git push -u origin main
     ```
2. **Deploy on Streamlit Community Cloud:**
   - Sign in at [share.streamlit.io](https://share.streamlit.io) with your GitHub account.
   - Click **New app**, select your repository, branch (`main`), and main file path (`app.py`).
3. **Configure Secrets:**
   - Before or after deploying, open **App settings → Secrets** in Streamlit Cloud.
   - Add your Groq API key in TOML format:
     ```toml
     GROQ_API_KEY = "gsk_your_actual_groq_api_key"
     ```
   - Save and reboot the app. Your chatbot is now live!
