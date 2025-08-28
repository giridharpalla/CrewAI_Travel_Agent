from crewai import Agent
from textwrap import dedent
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.calculator_tools import CalculatorTools
from tools.search_tools import SearchTools


"""
Captain/Manager/Boss:
-Expert Travel Agent

Employess/Experts to hire:
- City selection expert
- Local tour guide


Notes:
- Agents should be results driven and have a clear goal in mind
- Role is their job title
- Goals should actionable
- Backstory should be their resume
"""

# This is an example of how to define custom agents.
# You can define as many agents as you want.
# You can also define custom tasks in tasks.py
class TravelAgents:
    def __init__(self):
        self.OpenAIGPT4 = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.7)
     

    def expert_travel_agent(self):
        return Agent(
            role="Expert Travel Agent",
            goal=dedent(f"""Create a 7 itinery with details per-day plans,
                        include budget, packing suggestions, and safety tips."""),
            backstory=dedent(f"""Expert in travel plannning and logistics.
                             i have a decade of experience planning trips for clients."""),
            tools=[
                SearchTools.search_internet,
                CalculatorTools.calculate],
            allow_delegation=False,
            verbose=True,
            llm=self.OpenAIGPT4,
        )

    def city_selection_expert(self):
        return Agent(
            role="City Selection Expert",
            backstory=dedent(f"""Expert at analyzing travel data to pick ideal destinations."""),
            goal=dedent(f"""Select the city based on weather, season, budget, and traveller interests."""),
            tools=[SearchTools.search_internet],
            allow_delegation=False,
            verbose=True,
            llm=self.OpenAIGPT4,
        )
    
    def local_tour_guide(self):
        return Agent(
            role="Local Tour Guide",
            backstory=dedent(f"""Knowledgeable local tour guide with extensive information about city, its attractions and customs. """),
            goal=dedent(f"""provide best insights about selected city, including must-see attractions, local customs, and hidden gems."""),
            tools=[SearchTools.search_internet],
            allow_delegation=False,
            verbose=True,
            llm=self.OpenAIGPT4,
        )
