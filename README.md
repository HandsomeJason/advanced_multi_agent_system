# Advanced Multi-Agent System

A production-style multi-agent framework with:
- Planner / Executor / Critic agents
- Tool calling system
- Memory (short-term + simple retrieval)
- FastAPI service
- Modular architecture

## Run

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
python main.py
```

## Run API
```bash
uvicorn api:app --reload
```
