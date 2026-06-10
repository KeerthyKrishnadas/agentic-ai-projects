from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# Create ChatOllama instance
llm = ChatOllama(model="qwen3:0.6b", temperature=0)

print("I'm a chatbot powered by Ollama. Ask me anything!")
print("Type 'bye' to exit")

while True:
    # Read input from user
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "bye":
        print("Chat ended.")
        break

    # Send input to model
    response = llm.invoke([HumanMessage(content=user_input)])

    # Print response
    print("Bot:", response.content)