import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

# Load environment variables from .env (for local development)
load_dotenv()

MODEL_NAME = "openai/gpt-oss-120b"
SYSTEM_PROMPT = (
    "You are AI Smart Chatbot, a helpful, concise, and knowledgeable AI assistant "
    "powered by Groq and LangChain."
)

EXAMPLE_QUESTIONS = [
    "Explain quantum computing in simple terms",
    "Write a Python function to reverse a string",
    "Give me 5 productivity tips for developers",
    "What is the difference between AI, ML, and Deep Learning?",
]


def get_groq_api_key() -> str | None:
    """Read GROQ_API_KEY from environment (.env) or Streamlit Cloud secrets."""
    api_key = os.getenv("GROQ_API_KEY")
    if api_key and api_key != "your_groq_api_key_here":
        return api_key.strip()

    try:
        secret_key = st.secrets.get("GROQ_API_KEY")
        if secret_key and secret_key != "your_groq_api_key_here":
            return str(secret_key).strip()
    except Exception:
        # st.secrets raises if no secrets.toml exists locally
        pass

    return None


def inject_custom_css() -> None:
    """Apply dark ChatGPT-style UI enhancements."""
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #0e1117;
            color: #fafafa;
        }
        .main-header {
            text-align: center;
            padding: 1rem 0 0.5rem 0;
        }
        .main-header h1 {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
            background: linear-gradient(90deg, #10a37f, #38bdf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .welcome-box {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 12px;
            padding: 1.25rem;
            margin: 1rem 0 1.25rem 0;
        }
        div.stButton > button {
            border-radius: 10px;
            border: 1px solid #30363d;
            background-color: #161b22;
            color: #e6edf3;
            transition: all 0.2s ease;
        }
        div.stButton > button:hover {
            border-color: #10a37f;
            color: #10a37f;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def build_langchain_messages(history: list[dict]) -> list:
    """Convert session chat history into LangChain message objects."""
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for msg in history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            messages.append(AIMessage(content=msg["content"]))
    return messages


def generate_response(api_key: str, history: list[dict]) -> str:
    """Invoke Groq LLM via LangChain and return the assistant reply."""
    llm = ChatGroq(
        model=MODEL_NAME,
        api_key=api_key,
        temperature=0.7,
    )
    lc_messages = build_langchain_messages(history)
    response = llm.invoke(lc_messages)
    return response.content


def main() -> None:
    st.set_page_config(
        page_title="AI Smart Chatbot",
        page_icon="🤖",
        layout="centered",
        initial_sidebar_state="expanded",
    )

    inject_custom_css()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "pending_prompt" not in st.session_state:
        st.session_state.pending_prompt = None

    api_key = get_groq_api_key()

    # Sidebar with project info and controls
    with st.sidebar:
        st.title("🤖 AI Smart Chatbot")
        st.caption("LLM-Powered Conversational Assistant")
        st.divider()

        st.subheader("Project Information")
        st.markdown(
            f"""
            - **Model:** `{MODEL_NAME}`
            - **Provider:** Groq API
            - **Framework:** LangChain + Streamlit
            """
        )

        if api_key:
            st.success("API Key: Configured", icon="✅")
        else:
            st.warning("API Key: Not configured", icon="⚠️")

        st.divider()
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.pending_prompt = None
            st.rerun()

        st.markdown("---")
        st.caption("Built with Python, Streamlit, LangChain & Groq.")

    # Main Header
    st.markdown(
        """
        <div class="main-header">
            <h1>AI Smart Chatbot</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Welcome message & example questions when chat is empty
    if not st.session_state.messages:
        st.markdown(
            """
            <div class="welcome-box">
                <h4 style="margin-top:0;">👋 Welcome!</h4>
                <p style="margin-bottom:0; color:#c9d1d9;">
                    Ask me anything about coding, science, writing, or everyday problem-solving.
                    Type a question below or click one of the example prompts to get started.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("**Try an example question:**")
        cols = st.columns(2)
        for idx, question in enumerate(EXAMPLE_QUESTIONS):
            with cols[idx % 2]:
                if st.button(question, key=f"example_{idx}", use_container_width=True):
                    st.session_state.pending_prompt = question
                    st.rerun()

    # Render existing conversation history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept input from chat box or clicked example button
    user_input = st.chat_input("Ask a question...")
    prompt = user_input or st.session_state.pending_prompt
    if st.session_state.pending_prompt:
        st.session_state.pending_prompt = None

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            if not api_key:
                error_msg = (
                    "⚠️ **GROQ_API_KEY is missing.**\n\n"
                    "- **Local:** Add `GROQ_API_KEY=your_actual_key` to your `.env` file.\n"
                    "- **Streamlit Cloud:** Add `GROQ_API_KEY = \"your_actual_key\"` in App Settings → Secrets."
                )
                st.error(error_msg)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error_msg}
                )
            else:
                with st.spinner("Thinking..."):
                    try:
                        reply = generate_response(api_key, st.session_state.messages)
                        st.markdown(reply)
                        st.session_state.messages.append(
                            {"role": "assistant", "content": reply}
                        )
                    except Exception as exc:
                        err_text = (
                            f"❌ **Error generating response:** `{type(exc).__name__}`\n\n"
                            f"Please check your `GROQ_API_KEY`, network connection, or rate limits.\n\n"
                            f"Details: `{exc}`"
                        )
                        st.error(err_text)
                        st.session_state.messages.append(
                            {"role": "assistant", "content": err_text}
                        )


if __name__ == "__main__":
    main()
