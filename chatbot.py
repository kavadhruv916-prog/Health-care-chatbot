import streamlit as st
from groq import Groq

client = Groq(api_key="")

st.set_page_config(page_title="🩺 Health Awareness Chatbot", layout="centered")

st.title("🩺 Health Awareness Chatbot")
st.write("Ask me about diseases, symptoms, prevention, or treatments.")

# Chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []
# Display old messages
for msg in st.session_state["messages"]:
    role, content = msg
    with st.chat_message(role):
        st.write(content)
#take user input
if prompt := st.chat_input("Ask about any disease..."):
    #save user question
    st.session_state["messages"].append(("user", prompt))

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            #req to groq api
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "system", "content": "You are a helpful health awareness assistant."}] +
                         [{"role": role, "content": content} for role, content in st.session_state["messages"]], # pyright: ignore[reportArgumentType]
                temperature=0.7,
                max_tokens=800
            )
            reply = completion.choices[0].message.content
            st.write(reply)

    st.session_state["messages"].append(("assistant", reply))
