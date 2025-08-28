# To know more about the Task class, visit: https://docs.crewai.com/concepts/tasks
from crewai import Task
from textwrap import dedent


"""
* Begin with the end in mind. Identify the specific outcome your tasks are aiming to achieve.
* Break down the outcome into actionable tasks, assigning each task to the appropriate agent.
* Ensure tasks are descriptive, providing clear instructions and expected deliverables.

Goal:

* Develop a detailed itinerary, including city selection, attractions, and practical travel advice.

Key Steps for Task Creation:

1. Identify the Desired Outcome: Define what success looks like for your project.

   * A detailed 7 day travel itinerary.

2. Task Breakdown: Divide the goal into smaller, manageable tasks that agents can execute.

   * Itenerary Planning: develop a detailed plan for each day of the trip.
   * City Selection: Analyze and pick the best cities to visit.
   * Local Tour Guide: Find a local expert to provide insights and recommendations.

3. Assign Tasks to Agents: Match tasks with agents based on their roles and expertise.

4. Task Description Template:

   * Use this template as a guide to define each task in your CrewAI application.
   * This template helps ensure that each task is clearly defined, actionable, and aligned with the specific goals of

## Template:
---
def [task_name](self, agent, [parameters]):
    return Task(description=dedent(f'''
    **Task**: [Provide a concise name or summary of the task.]
    **Description**: [Detailed description of what the agent is expected to do, including actionable steps and expected deliverables.]

    **Parameters**:
    - [Parameter 1]: [Description]
    - [Parameter 2]: [Description]
    ... [Add more parameters as needed.]

    **Note**: [Optional section for incentives or encouragement for high-quality work. This can include tips, additional context, or rewards.]
    '''), agent=agent)
"""

class TravelTasks:
    def __tip_section(self):
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"
    
    def plan_itinerary(self, agent, city, travel_dates, interests):
        return Task(
            description=dedent(
                f"""
                **Task**: Develop a Travel Itinerary  
                **Description**: Create a detailed travel itinerary for the selected city based on the specified travel dates.  
                The itinerary should include daily schedules, must-see attractions, hidden gems, 
                dining recommendations, and time allocation. Provide practical advice such as 
                transportation options, best visiting hours, and estimated costs. Make sure to plan 
                for the exact number of days specified in the travel dates.

                **Parameters**:  
                - City: {city}  
                - Travel Dates: {travel_dates}  
                - Interests: {interests}  

                **Note**: {self.__tip_section()}
                """
            ),
            expected_output="A comprehensive travel itinerary with daily schedules for the exact duration specified, including attractions, dining recommendations, transportation options, and cost estimates.",
            agent=agent,
        )

    def identify_city(self, agent, origin, cities, interests, travel_dates):
        return Task(
            description=dedent(
                f"""
                **Task**: Identify the Best City for the Trip  
                **Description**: Analyze and select the best city for the trip based on specific
                criteria such as weather patterns, seasonal events, and travel costs.  
                This task involves comparing multiple cities, considering factors like current weather
                conditions, upcoming cultural or seasonal events, and overall travel expenses.  
                Your final answer must be a detailed report on the chosen city,
                including actual flight costs, weather forecast, and attractions.

                **Parameters**:  
                - Origin: {origin}  
                - Cities: {cities}  
                - Interests: {interests}  
                - Travel Dates: {travel_dates}  

                **Note**: {self.__tip_section()}
                """
            ),
            expected_output="A detailed report on the selected city with flight costs, weather forecast, attractions, and justification for the choice.",
            agent=agent,
        )

    def gather_city_info(self, agent, city, travel_dates, interests):
        return Task(
            description=dedent(
                f"""
                **Task**: Gather In-depth City Guide Information  

                **Description**: Compile an in-depth guide for the selected city, gathering information 
                about key attractions, local customs, special events, and daily activity recommendations.  
                This guide should provide a thorough overview of what the city has to offer, 
                including hidden gems, cultural hotspots, must-visit landmarks, weather forecasts, 
                and high-level cost insights.  

                **Parameters**:  
                - City: {city}  
                - Interests: {interests}  
                - Travel Dates: {travel_dates}  

                **Note**: {self.__tip_section()}
                """
            ),
            expected_output="A comprehensive city guide with attractions, local customs, special events, hidden gems, and cost insights.",
            agent=agent,
        )
