from app.agent.agent import agent


def run_agent(question: str):
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question,
                }
            ]
        }
    )

    return result


question = "Check incident INC-1001 and tell me what response is required according to company policy."

print("=" * 70)
print("QUESTION:", question)
print("=" * 70)

result = run_agent(question)

print("\nANSWER:")
print(result)