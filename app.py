import streamlit as st
from agentic_ai_system import MasterAgent

st.set_page_config(page_title="Tata Capital Loan Assistant", page_icon="💰")

st.title("Tata Capital AI Loan Assistant")
st.markdown("Simulating Agentic AI system for personal loan approval process.")


if "messages" not in st.session_state:
    st.session_state.messages = []


name = st.text_input("Enter your name to start the conversation")

if st.button("Start Conversation"):
    if not name:
        st.warning("Please enter your name to continue.")
    else:
        st.session_state.messages.clear()
        st.session_state.messages.append(("🤖 MasterAgent", f"Hello {name}! Let's start your loan journey."))

        master = MasterAgent()
        st.session_state.messages.append(("System", "Running agentic process..."))
        
        import io
        import sys
        buffer = io.StringIO()
        sys.stdout = buffer

        master.start_conversation(name)

        sys.stdout = sys.__stdout__
        output = buffer.getvalue()
        buffer.close()

        for line in output.strip().split("\n"):
            if line.strip():
                st.session_state.messages.append(("🤖", line))


for sender, text in st.session_state.messages:
    if sender == "🤖":
        st.markdown(f"**{sender}:** {text}")
    else:
        st.text(text)


import os
if os.path.exists("sanction_letter.pdf"):
    with open("sanction_letter.pdf", "rb") as pdf_file:
        st.download_button("📄 Download Sanction Letter", data=pdf_file, file_name="sanction_letter.pdf")
