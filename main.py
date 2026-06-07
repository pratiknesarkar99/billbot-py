import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

from tools import load_bill, parse_bill, compare_bills, summarize_bill

load_dotenv()


def main():
    model = ChatOpenAI(
        model="openrouter/free",
        temperature=0,
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")
    )

    tools = [load_bill, parse_bill, compare_bills, summarize_bill]
    agent_executor = create_react_agent(model, tools)

    conversation_history = []

    print("\nWelcome to BillBot!")
    print("I can help you understand, break down, and compare your bills.")
    print("You can give me a file path to a .txt or .pdf bill, or just ask a question.")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        conversation_history.append(HumanMessage(content=user_input))

        print("\nBillBot: ", end="", flush=True)

        full_response = ""

        try:
            for chunk in agent_executor.stream(
                {"messages": conversation_history}
            ):
                if "agent" in chunk and "messages" in chunk["agent"]:
                    for message in chunk["agent"]["messages"]:
                        if message.content:
                            print(message.content, end="", flush=True)
                            full_response += message.content

        except Exception as e:
            print(f"\nSomething went wrong: {e}")
            conversation_history.pop()
            continue

        print("\n")

        if full_response:
            conversation_history.append(AIMessage(content=full_response))


if __name__ == "__main__":
    main()