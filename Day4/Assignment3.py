import streamlit as st
from google import genai
import os
from dotenv import load_dotenv


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI API_KEY"))

st.title("The MULTIVERSE OF CHATBOTS")


personality = st.selectbox(
    "Who do you want to talk to?",
    [
        "An expert Hacker",
        "An angry Ravi Shastri",
        "A crazy Ronaldo fan",
        "Donald Trump"
    ]
)

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if user_message := st.chat_input("Say something..."):

    
    with st.chat_message("user"):
        st.markdown(user_message)


    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    
    ai_instructions = f"""
    You are acting as {personality}.
    Respond to the user's message while staying completely in character.

    User: {user_message}
    """

    with st.spinner("Connecting to the multiverse..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=ai_instructions
        )

        bot_reply = response.text


    with st.chat_message("assistant"):
        st.markdown(bot_reply)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": bot_reply
        }
    )