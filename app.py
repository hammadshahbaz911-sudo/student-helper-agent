
import streamlit as st
from main import agent, config

# Page Configuration
st.set_page_config(
    page_title="Student Helper Agent",
    page_icon="🎓",
    layout="centered"
)

# App Heading
st.title("🎓 Student Helper Agent")
st.write("Your AI-powered study assistant.")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat Input
prompt = st.chat_input("Ask your study-related question...")

if prompt:

    # Display User Message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Get Agent Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = agent.invoke(
                {
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                },
                config
            )

            answer = response["messages"][-1].content

        st.write(answer)

    # Save Assistant Response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
