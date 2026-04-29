from fastapi import FastAPI
from orchestrator.orchestrator import Orchestrator

app = FastAPI()
orch = Orchestrator()

@app.get("/run")
def run(goal: str):
    return orch.run(goal)
