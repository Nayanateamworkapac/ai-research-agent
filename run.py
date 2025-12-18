from agent import ResearchAgent

agent = ResearchAgent()

goal = input("Enter research goal: ")
output = agent.run(goal)

print("\n🧠 Agent Memory:")
for item in output:
    print("-", item)
