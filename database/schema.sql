--DROP TABLE IF EXISTS trips;
--
--CREATE TABLE trips (
--
--    id INTEGER PRIMARY KEY AUTOINCREMENT,
--
--    destination TEXT NOT NULL,
--
--    budget INTEGER NOT NULL,
--
--    duration INTEGER NOT NULL,
--
--    travel_type TEXT,
--
--    travel_date TEXT,
--
--    interests TEXT,
--
--    itinerary TEXT,
--
--    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
--
--);

CREATE TABLE IF NOT EXISTS trips (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    destination TEXT NOT NULL,

    budget INTEGER NOT NULL,

    duration INTEGER NOT NULL,

    travel_type TEXT,

    travel_date TEXT,

    interests TEXT,

    itinerary TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
