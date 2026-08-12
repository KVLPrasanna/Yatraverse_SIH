from planner.gemini_service import GeminiService

service = GeminiService()

prompt = """
Plan a 3-day trip to Jaipur.

Budget: ₹20,000

Interests:
- Heritage
- Food
- Festivals

Include:

1. Day-wise itinerary
2. Local food
3. Hidden gems
4. Budget
5. Tips
"""

print(service.generate_itinerary(prompt))