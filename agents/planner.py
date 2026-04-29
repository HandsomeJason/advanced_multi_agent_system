from .base import BaseAgent

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "planner",
            "Break the goal into ordered actionable steps."
        )
