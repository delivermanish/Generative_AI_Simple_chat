
import streamlit as st
#from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)

from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

# Page configuration
st.set_page_config(
    page_title="Analyst Chatbot",
    page_icon="😎",
    layout="centered"
)

# Chatbot UI
st.title("😎 Your Teacher")
st.caption("Your AI-powered Teacher")

# Teacher selection
teachers = {
    "Math Teacher": "Mathematics",
    "Biology Teacher": "Biology",
    "Physics Teacher": "Physics",
    "Chemistry Teacher": "Chemistry",
    "Computer Teacher": "Computer Science",
    "Games Teacher": "Sports and Games",
    "History Teacher":"History",
    "English and GK Teacher":"English and GK",
    "Gym Trainer":"Gym Trainer"
    
}

choice = st.selectbox(
    "Choose Your Teacher",
    list(teachers.keys())
)

# Dynamically determine mode
mode = teachers[choice]
#print(teachers.keys())

# Initialize model
# model = ChatOpenAI(
#     base_url="https://openrouter.ai/api/v1",
#     api_key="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",#st.secrets["OPENROUTER_API_KEY"],
#     model="mistralai/mistral-small-3.2-24b-instruct"
# )

model = init_chat_model('groq:openai/gpt-oss-120b', temperature=0.9) # or openai/gpt-oss-20b
# Initialize or update conversation history
if (
    "chatMessages" not in st.session_state
    or st.session_state.get("current_mode") != mode
):
    st.session_state.current_mode = mode

    st.session_state.chatMessages = [
        SystemMessage(
            content=f"You are an expert {mode} Teacher. "
                    f"Teach students clearly and explain concepts "
                    f"with appropriate examples."
        )
    ]

# Display current teacher
st.success(f"Current Assistant: {mode} Teacher")

# Display conversation history
for message in st.session_state.chatMessages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# Chat input
prompt = st.chat_input(
    f"Ask anything about {mode}..."
)

if prompt:

    if prompt == "0":
        st.stop()

    # Add user message
    st.session_state.chatMessages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner(f"{mode} Teacher is thinking..."):

            response = model.invoke(
                st.session_state.chatMessages
            )

            st.markdown(response.content)

    # Save AI response
    st.session_state.chatMessages.append(
        AIMessage(content=response.content)
    )
