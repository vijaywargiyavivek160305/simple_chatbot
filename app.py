import streamlit as st
from chatbot import create_chat_chain, get_chatbot_response

WELCOME_MESSAGE = "Hello! I am your AI assistant. How can I help you today?"

st.set_page_config(
    page_title="Simple AI Chatbot",
    page_icon="🤖",
    layout="centered",
)


@st.cache_resource
def load_chat_chain():
    """Create and cache the LangChain LCEL chain once across reruns."""
    return create_chat_chain()


# Sidebar with project info and controls
with st.sidebar:
    st.header("🤖 AI Chatbot")
    st.write(
        "A beginner-friendly conversational AI app built with Python, "
        "LangChain (LCEL), Groq, and Streamlit."
    )
    st.divider()
    st.subheader("Configuration")
    st.markdown(
        "- **Model:** `openai/gpt-oss-20b`\n"
        "- **Provider:** Groq\n"
        "- **Framework:** LangChain"
    )
    st.divider()
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]
        st.rerun()

# Main chat header
st.title("🤖 Simple AI Chatbot")
st.caption("Ask anything below to start a conversation.")
st.divider()

# Initialize the cached LangChain backend safely
try:
    chat_chain = load_chat_chain()
except Exception as error:
    st.error(f"Failed to initialize the AI backend: {error}")
    st.stop()

# Initialize chat history in session state on first load
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]

# Render all saved chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box pinned to the bottom
user_prompt = st.chat_input("Type your message here...")

if user_prompt and user_prompt.strip():
    clean_prompt = user_prompt.strip()

    # 1. Save and display the user's message
    st.session_state.messages.append({"role": "user", "content": clean_prompt})
    with st.chat_message("user"):
        st.markdown(clean_prompt)

    # 2. Generate, display, and save the real AI response
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                assistant_reply = get_chatbot_response(chat_chain, clean_prompt)
            st.markdown(assistant_reply)
            st.session_state.messages.append(
                {"role": "assistant", "content": assistant_reply}
            )
        except Exception as error:
            st.error(
                f"Sorry, something went wrong while generating a response: {error}"
            )