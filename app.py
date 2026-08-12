from flask import Flask, render_template, request, jsonify, session
from flask_session import Session
from planner.budget_engine import BudgetEngine
from planner.suggestion_engine import SuggestionEngine
import traceback

from planner.route_engine import RouteEngine

from database.database import initialize_database, save_trip
from planner.planner import AIPlanner, TripRequest

app = Flask(__name__)

app.secret_key = "yatraverse_ai_secret"

app.config["SESSION_TYPE"] = "filesystem"

Session(app)

planner = AIPlanner()
from planner.assistant import TravelAssistant

assistant_ai = TravelAssistant()
budget_engine = BudgetEngine()
route_engine = RouteEngine()
suggestion_engine = SuggestionEngine()
initialize_database()

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/home")
def home():
    return render_template("index.html")

# @app.route("/")
# def home():
#     return render_template("index.html")

@app.route("/dashboard")
def dashboard():

    return render_template("dashboard.html")

@app.route("/plan", methods=["POST"])
def plan():

    try:

        data = request.get_json()
        print(data)

        trip = TripRequest(
            start_location=data["start_location"],
            destination=data["destination"],
            budget=int(data["budget"]),
            duration=int(data["duration"]),
            travel_type=data["travel_type"],
            interests=data["interests"],
            travel_date=data["travel_date"]

        )

        itinerary = planner.create_trip(trip)

        save_trip(trip, itinerary)
        session["latest_trip"] = {
            "start_location": trip.start_location,
            "destination": trip.destination,
            "budget": trip.budget,
            "duration": trip.duration,
            "travel_type": trip.travel_type,
            "travel_date": trip.travel_date,
            "interests": trip.interests
        }

        return jsonify({

            "success": True,

            "itinerary": itinerary

        })

    except Exception as e:

        print("\n========== ERROR ==========")
        traceback.print_exc()
        print("===========================\n")

        return jsonify({

            "success": False,
            "error": str(e)

        }), 500

@app.route("/routes")
def routes():

    latest_trip = session.get("latest_trip")

    if not latest_trip:

        return render_template(
            "routes.html",
            route_data=None
        )

    route_data = route_engine.generate_route(
        latest_trip.get("start_location", "Current Location"),
        latest_trip["destination"]
    )

    return render_template(
        "routes.html",
        route_data=route_data
    )

# @app.route("/suggestions")
# def suggestions():
#     return "<h1>Suggestions Page Coming Soon</h1>"
@app.route("/suggestions")
def suggestions():

    latest_trip = session.get("latest_trip")

    if latest_trip is None:

        return render_template(
            "suggestions.html",
            suggestions=None
        )

    return render_template(
        "suggestions.html",
        suggestions=None,
        trip=latest_trip
    )
@app.route("/generate-suggestions", methods=["POST"])
def generate_suggestions():

    try:

        data = request.get_json()

        start_location = data.get(
            "start_location",
            "Unknown"
        )

        destination = data.get(
            "destination"
        )

        budget = int(
            data.get("budget", 0)
        )

        duration = int(
            data.get("duration", 1)
        )

        travel_type = data.get(
            "travel_type",
            "General"
        )

        interests = data.get(
            "interests",
            []
        )

        result = suggestion_engine.generate_suggestions(

            start_location,

            destination,

            budget,

            duration,

            travel_type,

            interests

        )

        return jsonify({

            "success": True,

            "suggestions": result

        })

    except Exception as e:

        print("========== SUGGESTION ERROR ==========")

        print(e)

        print("======================================")

        return jsonify({

            "success": False,

            "error": str(e)

        }), 500

@app.route("/budget")
def budget():

    latest_trip = session.get("latest_trip")

    if latest_trip is None:

        return render_template(

            "budget.html",

            budget_data=None

        )

    budget_data = budget_engine.calculate_budget(

        latest_trip["budget"],

        latest_trip["duration"]

    )

    return render_template(

        "budget.html",

        budget_data=budget_data,

        destination=latest_trip["destination"]

    )


@app.route("/assistant")
def assistant():
    return render_template("assistant.html")

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    question = data["message"]

    reply = assistant_ai.ask(question)

    return jsonify({
        "reply": reply
    })

if __name__ == "__main__":
    app.run(debug=True)