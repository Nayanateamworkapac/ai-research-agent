from transformers import pipeline
import re

class LLMPlanner:
    def __init__(self):
        self.llm = pipeline(
            "text2text-generation",
            model="google/flan-t5-small",
            max_new_tokens=150
        )

    def plan(self, goal):
        prompt = (
            "You are an AI agent planner.\n"
            "Break the goal into exactly 3 clear steps.\n"
            "Format strictly as:\n"
            "1. Step one\n"
            "2. Step two\n"
            "3. Step three\n\n"
            f"Goal: {goal}\n"
        )

        response = self.llm(prompt)[0]["generated_text"]
        print("\n📝 Planner raw output:", response)

        # Match both "1. text" and "Step 1: text"
        matches = re.findall(
            r"(?:Step\s*)?\d+[:\.]\s*(.*?)(?=(?:Step\s*)?\d+[:\.]|$)",
            response
        )

        # Clean + deduplicate
        tasks = []
        for m in matches:
            task = m.strip()
            if task and task not in tasks:
                tasks.append(task)

        # Limit to 3 steps
        tasks = tasks[:3]


        if len(tasks) < 3:
            tasks = [
                "Identify core AI Engineer interview topics",
                "Study LLM, ML, NLP, and agent-based questions",
                "Prepare concise explanations and examples"
            ]

        return tasks

