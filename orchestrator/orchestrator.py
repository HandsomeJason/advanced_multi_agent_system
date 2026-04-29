from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.critic import CriticAgent
from memory.memory import Memory
from tools.calculator import calculator_tool

class Orchestrator:
    def __init__(self):
        self.memory = Memory()
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent(tools={"calculator": calculator_tool})
        self.critic = CriticAgent()

    def run(self, goal):
        plan = self.planner.run(goal, self.memory)
        steps = [s for s in plan.split("\n") if s.strip()]

        results = []

        for step in steps:
            result = self.executor.run(step, self.memory)
            review = self.critic.run(result, self.memory)

            results.append({
                "step": step,
                "result": result,
                "review": review
            })

        return results
