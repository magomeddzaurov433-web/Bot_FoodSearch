CREATE TABLE IF NOT EXISTS dishes (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    cuisine TEXT NOT NULL,
    tastes TEXT[] NOT NULL,
    ingredients TEXT[] NOT NULL
);
