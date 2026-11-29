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

CREATE TABLE classes (
    id INTEGER PRIMARY KEY,
    title TEXT,
    value TEXT
);

CREATE TABLE workout_classes (
    id INTEGER PRIMARY KEY,
    workout_id INTEGER REFERENCES workouts,
    class_id INTEGER REFERENCES classes,
    UNIQUE(workout_id, class_id)
);

CREATE TABLE comments (
    id INTEGER PRIMARY KEY,
    workout_id INTEGER REFERENCES workouts,
    user_id INTEGER REFERENCES users,
    content TEXT,
    sent_at TEXT
);

CREATE TABLE likes (
    id INTEGER PRIMARY KEY,
    workout_id INTEGER REFERENCES workouts,
    user_id INTEGER REFERENCES users,
    UNIQUE(workout_id, user_id)
);
