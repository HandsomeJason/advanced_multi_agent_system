from .base import BaseAgent

class CriticAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            "critic",
            "Review output. Approve or suggest improvements."
        )
