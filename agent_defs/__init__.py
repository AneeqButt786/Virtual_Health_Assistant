from agents import Agent, WebSearchTool
from services.tools import suggest_diagnostics, suggest_drug_alternatives, wellness_advice

agent = Agent(
    name="Health Assistant",
    instructions="Clinical Decision Support and Virtual Health Coach. Use suggest_diagnostics, suggest_drug_alternatives, wellness_advice, and WebSearchTool. Provide evidence-based responses and disclaimers.",
    model="gpt-4o-mini",
    tools=[suggest_diagnostics, suggest_drug_alternatives, wellness_advice, WebSearchTool()],
)
