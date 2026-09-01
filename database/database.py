import sqlite3
import os

DATABASE_NAME = os.path.join(
    os.path.dirname(__file__),
    "yatraverse.db"
)


def get_connection():

    connection = sqlite3.connect(DATABASE_NAME)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    schema_path = os.path.join(
        os.path.dirname(__file__),
        "schema.sql"
    )

    with open(schema_path, "r") as file:

        cursor.executescript(file.read())

    connection.commit()

    connection.close()

    print("Database Initialized successfully.")
def save_trip(trip, itinerary):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        INSERT INTO trips(

            destination,
            budget,
            duration,
            travel_type,
            travel_date,
            interests,
            itinerary

        )

        VALUES(?,?,?,?,?,?,?)

    """,

    (

        trip.destination,
        trip.budget,
        trip.duration,
        trip.travel_type,
        trip.travel_date,
        ", ".join(trip.interests),
        itinerary

    )

    )

    connection.commit()

    connection.close()


def get_all_trips():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT *

        FROM trips

        ORDER BY created_at DESC

    """)

    rows = cursor.fetchall()

    connection.close()

    return rows