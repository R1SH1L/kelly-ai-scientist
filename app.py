"""
Kelly - The AI Scientist Poet
A Streamlit web application for interactive AI poetry and analysis.
"""

import streamlit as st
from kelly_logic import chat_with_kelly

# Configure the Streamlit page
st.set_page_config(
    page_title="Kelly - AI Scientist Poet",
    page_icon="🧠",
    layout="centered"
)

# App header
st.title("Kelly - The AI Scientist Poet")
st.write("Ask questions about AI. Kelly responds with analytical poetry.")

# Main input section
user_input = st.text_input(
    "Your question:",
    placeholder="What is machine learning?"
)

# Response section
if user_input:
    if len(user_input.strip()) < 3:
        st.warning("Please ask a more detailed question.")
    else:
        with st.spinner("Kelly is thinking..."):
            try:
                output = chat_with_kelly(user_input)
                st.subheader("Kelly's Response:")
                st.write(output)
                
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Please try again.")
