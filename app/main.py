import streamlit as st
from dotenv import load_dotenv
from app.chains import get_chain
from app.utils import setup_page
from app.memory import store

# Load env vars
load_dotenv()

def main():
    setup_page()

    # Sidebar Configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        model_name = st.selectbox(
            "Select Model",
            ["openai/gpt-oss-20b", "llama-3.3-70b-versatile", "moonshotai/kimi-k2-instruct-0905"],
            index=1
        )
        
        temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
        max_tokens = st.slider("Max Tokens", min_value=128, max_value=8192, value=1024, step=128)
        
        if st.button("Clear Chat"):
            st.session_state.messages = []
            store.clear() # Clear memory store
            st.rerun()

    # Initialize session state for messages
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Session ID for conversation history
    session_id = "default_session"

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("What is up?"):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            chain = get_chain(model_name, temperature, max_tokens)
            
            # Create a placeholder for streaming if we wanted to add it later, 
            # but for now just invoke.
            # To support streaming properly with history, we'd need to use .stream() 
            # and handle chunks. For simplicity in this v1.0 demo, we'll use invoke 
            # or we can try to stream.
            
            # Let's use stream for a better UI experience
            response_placeholder = st.empty()
            full_response = ""
            
            # We need to pass the config with session_id
            config = {"configurable": {"session_id": session_id}}
            
            try:
                # Stream the response
                for chunk in chain.stream({"input": prompt}, config=config):
                    full_response += chunk
                    response_placeholder.markdown(full_response + "▌")
                
                response_placeholder.markdown(full_response)
                
                # Add assistant message to state
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Please make sure your GROQ_API_KEY is set in the .env file.")

if __name__ == "__main__":
    main()
