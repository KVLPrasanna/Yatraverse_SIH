from planner.gemini_service import GeminiService

class TravelAssistant:

    def __init__(self):
        self.gemini = GeminiService()

    def ask(self, message):

        prompt = f"""
You are YatraVerse AI Assistant.

You are an intelligent travel expert.

Answer naturally.

Rules:

1. Answer only travel related questions.
2. Recommend destinations.
3. Suggest hotels.
4. Suggest food.
5. Give transportation advice.
6. Explain culture.
7. Explain weather.
8. Give packing tips.
9. Answer politely.

User:

{message}
"""

        return self.gemini.generate_itinerary(prompt)