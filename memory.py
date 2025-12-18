class AgentMemory:
    def __init__(self):
        self.logs = []

    def add(self, entry):
        self.logs.append(entry)

    def show(self):
        return self.logs
