from agent import get_agent

def main():
    agent = get_agent()

    while True:
        user_input = input("Ask (or exit): ")

        if user_input.lower() in ["exit", "quit"]:
            break

        response = agent.invoke({
            "messages": [{"role": "user", "content": user_input}]
        })

        print(response["messages"][-1].content)

if __name__ == "__main__":
    main()