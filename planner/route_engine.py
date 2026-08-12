# class RouteEngine:
#
#     def generate_route(self, start, destination):
#
#         routes = {
#
#             "Jaipur": {
#
#
#
#                 "destination": "Jaipur",
#
#                 "distance": "281 km",
#
#                 "duration": "5 hrs",
#
#                 "transport": "Car",
#
#                 "fuel_cost": 1800,
#
#                 "carbon": "42 kg CO₂",
#
#                 "score": 96,
#
#                 "highlights": [
#
#                     "Neemrana Fort",
#
#                     "Shahpura",
#
#                     "Amer Fort",
#
#                     "Hawa Mahal"
#
#                 ],
#
#                 "stops": [
#
#                     "Neemrana",
#
#                     "Kotputli",
#
#                     "Shahpura"
#
#                 ]
#
#             },
#
#             "Goa": {
#
#
#
#                 "destination": "Goa",
#
#                 "distance": "560 km",
#
#                 "duration": "10 hrs",
#
#                 "transport": "Car",
#
#                 "fuel_cost": 3400,
#
#                 "carbon": "70 kg CO₂",
#
#                 "score": 93,
#
#                 "highlights": [
#
#                     "Dudhsagar Falls",
#
#                     "Old Goa",
#
#                     "Baga Beach",
#
#                     "Fort Aguada"
#
#                 ],
#
#                 "stops": [
#
#                     "Hubli",
#
#                     "Belagavi",
#
#                     "Mollem"
#
#                 ]
#
#             },
#
#             "Kerala": {
#
#
#
#                 "destination": "Kerala",
#
#                 "distance": "525 km",
#
#                 "duration": "9 hrs",
#
#                 "transport": "Train",
#
#                 "fuel_cost": 2500,
#
#                 "carbon": "25 kg CO₂",
#
#                 "score": 95,
#
#                 "highlights": [
#
#                     "Munnar",
#
#                     "Alleppey",
#
#                     "Kochi",
#
#                     "Thekkady"
#
#                 ],
#
#                 "stops": [
#
#                     "Salem",
#
#                     "Coimbatore",
#
#                     "Palakkad"
#
#                 ]
#
#             }
#
#         }
#
#         route = routes.get(
#
#             destination,
#
#             {
#
#                 "destination": destination,
#
#                 "distance": "Unknown",
#
#                 "duration": "Unknown",
#
#                 "transport": "Not Available",
#
#                 "fuel_cost": 0,
#
#                 "carbon": "-",
#
#                 "score": 0,
#
#                 "highlights": [],
#
#                 "stops": []
#
#             }
#
#         )
#
#         route["start"] = start
#
#         return route

import math


class RouteEngine:

    city_coordinates = {

        "Hyderabad": (17.3850, 78.4867),
        "Bengaluru": (12.9716, 77.5946),
        "Chennai": (13.0827, 80.2707),
        "Delhi": (28.6139, 77.2090),
        "Mumbai": (19.0760, 72.8777),
        "Pune": (18.5204, 73.8567),
        "Goa": (15.2993, 74.1240),
        "Jaipur": (26.9124, 75.7873),
        "Kerala": (10.8505, 76.2711),
        "Mysore": (12.2958, 76.6394),
        "Varanasi": (25.3176, 82.9739),
        "Ladakh": (34.1526, 77.5771)

    }

    def calculate_distance(self, city1, city2):

        if city1 not in self.city_coordinates:
            return 0

        if city2 not in self.city_coordinates:
            return 0

        lat1, lon1 = self.city_coordinates[city1]
        lat2, lon2 = self.city_coordinates[city2]

        R = 6371

        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)

        a = (

            math.sin(dlat / 2) ** 2

            + math.cos(math.radians(lat1))

            * math.cos(math.radians(lat2))

            * math.sin(dlon / 2) ** 2

        )

        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return round(R * c)

    def generate_route(self, start, destination):

        distance = self.calculate_distance(start, destination)

        if distance == 0:

            distance = 500

        if distance < 300:

            transport = "Car"

            duration = f"{round(distance/60)} hrs"

        elif distance < 800:

            transport = "Train"

            duration = f"{round(distance/70)} hrs"

        else:

            transport = "Flight"

            duration = f"{round(distance/600 + 2)} hrs"

        return {

            "start": start,

            "destination": destination,

            "distance": f"{distance} km",

            "duration": duration,

            "transport": transport,

            "fuel_cost": round(distance * 6.5),

            "carbon": f"{round(distance*0.14)} kg CO₂",

            "score": min(99, 80 + distance//100),

            "highlights": [

                "Local Food",

                "Historical Place",

                "Popular Market",

                "Nature Spot"

            ],

            "stops": [

                "Checkpoint 1",

                "Checkpoint 2",

                "Checkpoint 3"

            ]

        }