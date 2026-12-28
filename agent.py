from google.colab import userdata
from smolagents import CodeAgent, LiteLLMModel
from tools import affordable_trips, randfontein_joburg_fare

model = LiteLLMModel(
    model_id="gemini/gemini-3.5-flash-lite",
    api_key=userdata.get("GEMINI_API_KEY"),
)
agent = CodeAgent(
    tools=[affordable_trips, randfontein_joburg_fare],
    model=model, max_steps=3,
)

agent.run("2 people from Randfontein, 2 days, no car, R2000 total. "
          "Which trips fit, and what is the return taxi fare to Johannesburg? "
          "Trip prices are made-up, the fare is user-reported. "
                    "Don't add them together. "
          "Answer in short sentences, not a dictionary.")