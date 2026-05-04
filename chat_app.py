import streamlit as st
import random

st.title("💬 ChatGPT")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Function to simulate AI response
def generate_response(user_input):
    responses = [
        "Interesting! Tell me more.",
        "I see, that makes sense.",
        "Can you explain that differently?",
        "That's a great point!",
        "I'm just a mock AI, but that sounds cool 😄",
        f"You said: {user_input}"
    ]
    return random.choice(responses)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Type your message..."):
    # Store user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate mock response
    response = generate_response(prompt)

    # Store assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)