class Memory:
    def __init__(self):
        self.logs = []

    def add(self, role, content):
        self.logs.append({"role": role, "content": content})

    def get_context(self):
        return self.logs[-10:]
