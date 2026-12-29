from google.colab import userdata
from smolagents import CodeAgent, LiteLLMModel
from tools import (affordable_trips, randfontein_joburg_fare,
                   bounce_fourways_cost)

model = LiteLLMModel(
    model_id="gemini/gemini-3.5-flash-lite",
    api_key=userdata.get("GEMINI_API_KEY"),
)
agent = CodeAgent(
    tools=[affordable_trips, randfontein_joburg_fare,
           bounce_fourways_cost],
    model=model, max_steps=5,
)

agent.run(
    "2 people from Randfontein, 2 days, no car, R2000 total. "
    "It's school holidays. Which trips fit, what is the return "
    "taxi fare to Johannesburg, and what does Bounce Fourways cost? "
    "Show every price with its label from the tool. "
    "Don't add prices together. Say that the taxi fare to Fourways "
    "is not known yet. Answer in short sentences."
)