from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

SYSTEM_PROMPT = """You are a helpful and friendly AI assistant.
Answer the user's questions to the best of your ability.
If you don't know the answer, just say that you don't know, don't try to make up an answer.
"""

def get_chat_prompt():
    return ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ])
