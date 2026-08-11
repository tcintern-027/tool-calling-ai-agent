from langchain_core.messages import HumanMessage

from app.graph.workflow import graph


def run_agent(user_input: str):
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ]
        }
    )

    return result["messages"][-1].content


def main():
    print("=" * 60)
    print("AI TOOL-USING ASSISTANT")
    print("=" * 60)
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input:
            continue

        try:
            response = run_agent(user_input)
            print(f"\nAssistant: {response}\n")

        except Exception as exc:
            error_message = str(exc)

            if "429" in error_message or "Too Many Requests" in error_message:
                print(
                    "\nAssistant: The LLM provider rate limit was reached. "
                    "Please wait a moment and try again.\n"
                )
            else:
                print(
                    f"\nAssistant: An error occurred while processing "
                    f"your request: {exc}\n"
                )


if __name__ == "__main__":
    main()