from planner.gemini_service import GeminiService


class SuggestionEngine:

    def __init__(self):

        self.gemini = GeminiService()

    def generate_suggestions(
        self,
        start_location,
        destination,
        budget,
        duration,
        travel_type,
        interests
    ):

        prompt = f"""
You are YatraVerse AI, an intelligent Indian travel and tourism
recommendation system.

The user is planning a trip with the following details:

Starting Location:
{start_location}

Destination:
{destination}

Budget:
₹{budget}

Duration:
{duration} days

Travel Type:
{travel_type}

Interests:
{", ".join(interests)}

Generate personalized travel AND tourism recommendations.

Focus on recommendations that can help both:

1. Travelers
2. Local tourism businesses and destinations

Provide the following sections:

1. BEST HOTELS
Recommend suitable hotel types and examples based on the
destination, budget and travel type.

2. BEST RESTAURANTS
Recommend restaurants or restaurant types suitable for the
destination and user's preferences.

3. LOCAL FOOD TO TRY
Mention famous local dishes and where travelers can usually
find them.

4. BEST TRANSPORT OPTIONS
Recommend suitable transport options considering budget,
distance and convenience.

5. FAMOUS TOURIST ATTRACTIONS
Recommend important attractions.

6. HIDDEN GEMS
Recommend lesser-known places.

7. FAMILY-FRIENDLY ACTIVITIES
Suggest safe and enjoyable activities for families.

8. LOCAL EXPERIENCES
Suggest authentic experiences that allow tourists to interact
with local culture and communities.

9. SHOPPING
Recommend local products, markets and souvenirs.

10. TOURISM OPPORTUNITIES
Explain how tourists can support local hotels, restaurants,
guides, artisans, transport providers and small businesses.

11. SMART TRAVEL TIPS
Give practical destination-specific advice.

Important:
- Keep recommendations realistic.
- Do not invent exact prices.
- Do not claim a business is currently open unless known.
- Prefer categories and well-known examples when exact business
  information is uncertain.
- Make the recommendations personalized to the user's trip.
- Return clean structured text.
"""

        return self.gemini.generate_itinerary(prompt)