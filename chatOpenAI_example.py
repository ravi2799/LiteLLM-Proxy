from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Configure ChatOpenAI to use your local LiteLLM proxy
llm = ChatOpenAI(
    model="llama-4-maverick",  # Use any model from your config: gpt-3.5-turbo, gpt-4, gpt-4o, gpt-4o-mini
    openai_api_base="http://localhost:4000/v1",  # Your LiteLLM proxy URL
    openai_api_key="sk-1234",  # Your master_key from config (or remove if no auth)
    temperature=0.7,
    max_tokens=1000
)

# Example 1: Simple chat
def simple_chat():
    print("=== Simple Chat Example ===")
    response = llm.invoke("Hello! What model are you and how can you help me?")
    print(f"Response: {response.content}")
    print()

# Example 2: Chat with system message
def chat_with_system():
    print("=== Chat with System Message ===")
    messages = [
        SystemMessage(content="You are a helpful AI assistant specialized in Python programming."),
        HumanMessage(content="Can you explain what LiteLLM is and why it's useful?")
    ]
    response = llm.invoke(messages)
    print(f"Response: {response.content}")
    print()


# Example 4: Streaming response
def streaming_chat():
    print("=== Streaming Response ===")
    print("Question: Tell me a short story about AI")
    print("Streaming response:")
    
    for chunk in llm.stream("Tell me a short story about AI"):
        print(chunk.content, end="", flush=True)
    print("\n")

if __name__ == "__main__":
    try:
        # Run examples
        simple_chat()
        # chat_with_system()
        # compare_models()
        streaming_chat()
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure your LiteLLM proxy is running on http://localhost:4000")
        print("2. Check if authentication is required (master_key in config)")
        print("3. Verify the model names match your config file")
