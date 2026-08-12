class BudgetEngine:

    def calculate_budget(self, total_budget, duration):

        hotel = int(total_budget * 0.35)
        food = int(total_budget * 0.20)
        transport = int(total_budget * 0.15)
        sightseeing = int(total_budget * 0.10)
        shopping = int(total_budget * 0.05)
        emergency = int(total_budget * 0.05)

        used = (
            hotel
            + food
            + transport
            + sightseeing
            + shopping
            + emergency
        )

        remaining = total_budget - used

        return {

            "total_budget": total_budget,

            "daily_budget": round(total_budget / duration),

            "remaining": remaining,

            "hotel": hotel,

            "food": food,

            "transport": transport,

            "sightseeing": sightseeing,

            "shopping": shopping,

            "emergency": emergency,

            "tips": [

                "Book hotels early for lower prices.",

                "Use public transport whenever possible.",

                "Keep 10% budget for emergencies.",

                "Try local restaurants instead of tourist cafes."

            ],

            "pie_chart": {

                "labels": [

                    "Hotel",

                    "Food",

                    "Transport",

                    "Sightseeing",

                    "Shopping",

                    "Emergency"

                ],

                "values": [

                    hotel,

                    food,

                    transport,

                    sightseeing,

                    shopping,

                    emergency

                ]

            },

            "bar_chart": {

                "labels": [

                    "Hotel",

                    "Food",

                    "Transport",

                    "Sightseeing",

                    "Shopping",

                    "Emergency"

                ],

                "values": [

                    hotel,

                    food,

                    transport,

                    sightseeing,

                    shopping,

                    emergency

                ]

            }

        }