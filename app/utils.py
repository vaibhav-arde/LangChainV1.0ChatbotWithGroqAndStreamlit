import streamlit as st

def setup_page():
    st.set_page_config(
        page_title="LangChain Chatbot",
        page_icon="🤖",
        layout="wide"
    )
    st.title("🤖 LangChain v1.0 Chatbot")
    st.markdown("""
    Welcome to the **LangChain v1.0 Chatbot** powered by **Groq**. 
    Select your model and settings in the sidebar to get started!
    """)
