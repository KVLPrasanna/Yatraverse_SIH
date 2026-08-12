# from dataclasses import dataclass
#
# from planner.gemini_service import GeminiService
#
#
# @dataclass
# class TripRequest:
#
#     start_location: str
#     destination: str
#     budget: int
#     duration: int
#     travel_type: str
#     interests: list
#     travel_date: str
#
#
# class AIPlanner:
#
#     def __init__(self):
#
#         self.gemini = GeminiService()
#
#     def create_trip(self, request: TripRequest):
#
#         prompt = f"""
# You are India's smartest AI Travel Planner.
#
# Generate a travel itinerary.
#
# start_location:
# {request.start_location}
#
# Destination:
# {request.destination}
#
# Budget:
# ₹{request.budget}
#
# Duration:
# {request.duration} days
#
# Travel Type:
# {request.travel_type}
#
# Travel Date:
# {request.travel_date}
#
# Interests:
# {", ".join(request.interests)}
#
# Return:
#
# 1. Day-wise itinerary
#
# 2. Famous places
#
# 3. Hidden gems
#
# 4. Local food
#
# 5. Cultural etiquette
#
# 6. Estimated budget
#
# 7. Packing tips
#
# 8. Emergency contacts
#
# 9. Best photo spots
#
# 10. Travel hacks
# """
#
#         return self.gemini.generate_itinerary(prompt)


from dataclasses import dataclass

from planner.gemini_service import GeminiService


@dataclass
class TripRequest:

    start_location: str
    destination: str
    budget: int
    duration: int
    travel_type: str
    interests: list
    travel_date: str


class AIPlanner:

    def __init__(self):

        self.gemini = GeminiService()

    def create_trip(self, request: TripRequest):

        prompt = f"""
You are India's smartest AI Travel Planner.

Create a practical, personalized travel itinerary for the user.

Starting Location:
{request.start_location}

Destination:
{request.destination}

Budget:
₹{request.budget}

Duration:
{request.duration} days

Travel Type:
{request.travel_type}

Travel Date:
{request.travel_date}

Interests:
{", ".join(request.interests)}

Provide:

1. Day-wise itinerary
2. Famous places
3. Hidden gems
4. Local food
5. Cultural etiquette
6. Estimated budget
7. Packing tips
8. Emergency contacts
9. Best photo spots
10. Travel hacks

Important:

- Consider the starting location.
- Keep recommendations realistic.
- Consider the user's budget.
- Avoid unnecessary expensive recommendations.
- Make the itinerary practical for the given duration.
- Clearly organize the response using headings.
"""

        return self.gemini.generate_itinerary(prompt)