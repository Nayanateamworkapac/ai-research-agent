from tools import search_tool, summarize_tool
from memory import AgentMemory
from llm_planner import LLMPlanner

class ResearchAgent:
    def __init__(self):
        self.memory = AgentMemory()
        self.planner = LLMPlanner()

    def run(self, goal):
        print(f"\n🎯 Goal: {goal}\n")

        tasks = self.planner.plan(goal)

        for task in tasks:
            print(f"➡️ Executing: {task}")
            self.memory.add(task)

            if "search" in task.lower():
                result = search_tool(goal)
            elif "summary" in task.lower() or "summarize" in task.lower():
                result = summarize_tool(goal)
            else:
                result = f"Completed task: {task}"


            self.memory.add(result)

        return self.memory.show()
