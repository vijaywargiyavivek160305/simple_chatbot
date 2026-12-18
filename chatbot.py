import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable

def load_api_key()->str:
    """load and validate the gorq api key from .env file"""
    load_dotenv(override=True)
    api_key=os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found! Please check your .env file")
    return api_key


def create_chat_model(model_name:str="openai/gpt-oss-20b")->ChatGroq:
    """Initialize and return the Langchain ChatGroq model."""
    api_key=load_api_key()
    return ChatGroq(
        model=model_name,
        api_key=api_key,
        temperature=0.7,
        max_tokens=1024,
    )


def  create_prompt_template()->ChatPromptTemplate:
    """Create a reusable chat prompt template with system and human roles."""
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful,friendly, and consise ai assistant.",
            ),
            ("human","{user_input}"),
        ]
    )


def create_output_parser()->StrOutputParser:
    """create an output parser that extract plain text from ai message."""
    return StrOutputParser()

def create_chat_chain()->Runnable:
    """connect prompt,model,and output parser using lcel."""
    prompt=create_prompt_template()
    llm=create_chat_model()
    parser=create_output_parser()
    return prompt|llm|parser

def get_chatbot_response(chain:Runnable,user_input:str)->str:
    """invoke the LCEL chain with user input and return a clean string reply."""
    return chain.invoke({"user_input":user_input})

def run_terminal_chat() -> None:
    """Run an interactive question-and-answer loop in the terminal."""
    chat_chain = create_chat_chain()
    print("AI Chatbot is ready! Type 'exit' or 'quit' to stop.\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        try:
            reply = get_chatbot_response(chat_chain, user_input)
            print(f"AI: {reply}\n")
        except Exception as error:
            print(f"Error getting response: {error}\n")

            
if __name__ == "__main__":
    run_terminal_chat()