from .base import BaseAgent

class ExecutorAgent(BaseAgent):
    def __init__(self, tools=None):
        super().__init__(
            "executor",
            "Execute tasks. Use tools when necessary."
        )
        self.tools = tools or {}

    def run(self, message, memory):
        # naive tool trigger
        if "calculate" in message and "calculator" in self.tools:
            return self.tools["calculator"](message)
        return super().run(message, memory)
