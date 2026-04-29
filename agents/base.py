import openai, os

openai.api_key = os.getenv("OPENAI_API_KEY")

class BaseAgent:
    def __init__(self, name, system_prompt):
        self.name = name
        self.system_prompt = system_prompt

    def run(self, message, memory):
        messages = [{"role": "system", "content": self.system_prompt}]
        messages += memory.get_context()
        messages.append({"role": "user", "content": message})

        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message["content"]
        memory.add(self.name, reply)
        return reply
