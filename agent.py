from planner import plan_tasks
from tools import search_tool, summarize_tool
from memory import AgentMemory

class ResearchAgent:
    def __init__(self):
        self.memory = AgentMemory()

    def run(self, goal):
        print(f"\n🎯 Goal: {goal}\n")

        tasks = plan_tasks(goal)

        for task in tasks:
            print(f"➡️ Executing: {task}")
            self.memory.add(task)

            if "Search" in task:
                result = search_tool(goal)
            elif "Summarize" in task:
                result = summarize_tool(goal)
            else:
                result = "Structured report prepared"

            self.memory.add(result)

        return self.memory.show()
