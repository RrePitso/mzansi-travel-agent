from google.colab import userdata
from smolagents import CodeAgent, LiteLLMModel
from tools import affordable_trips

model = LiteLLMModel(
    model_id="gemini/gemini-3.5-flash-lite",
    api_key=userdata.get("GEMINI_API_KEY"),
)
agent = CodeAgent(tools=[affordable_trips], model=model, max_steps=3)

agent.run("2 people from Randfontein, 2 days, no car, R2000 total. "
          "Which trips fit? Say that the prices are made-up.")