import os
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from app.prompts import get_chat_prompt
from app.memory import get_session_history

def get_chain(model_name="moonshotai/kimi-k2-instruct-0905", temperature=0.7, max_tokens=1024):
    """
    Creates the LangChain pipeline with the specified configuration.
    """
    
    # Initialize Groq Chat Model
    model = ChatGroq(
        model_name=model_name,
        temperature=temperature,
        max_tokens=max_tokens,
        # api_key is automatically read from env GROQ_API_KEY
    )

    # Get the prompt template
    prompt = get_chat_prompt()

    # Create the chain using LCEL
    chain = (
        prompt
        | model
        | StrOutputParser()
    )

    # Wrap with message history
    chain_with_history = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="history",
    )

    return chain_with_history
