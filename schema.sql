CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password_hash TEXT
);

CREATE TABLE workouts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users,
    title TEXT,
    description TEXT,
    duration INTEGER,      -- minutes
    distance REAL,         -- km, can be NULL for gym etc.
    sent_at TEXT           -- workout date
);