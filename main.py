from orchestrator.orchestrator import Orchestrator

if __name__ == "__main__":
    orchestrator = Orchestrator()
    goal = "calculate 2+2 and explain why AI agents matter"
    result = orchestrator.run(goal)

    for r in result:
        print(r)
