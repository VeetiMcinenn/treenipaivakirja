import random
import sqlite3

from werkzeug.security import generate_password_hash

db = sqlite3.connect("database.db")

db.execute("DELETE FROM likes")
db.execute("DELETE FROM comments")
db.execute("DELETE FROM workout_classes")
db.execute("DELETE FROM workouts")
db.execute("DELETE FROM users")

user_count = 1000
workout_count = 10**6
comment_count = 10**6
like_count = 10**6

sport_ids = [row[0] for row in
             db.execute("SELECT id FROM classes WHERE title = 'Laji'")]
intensity_ids = [row[0] for row in
                 db.execute("SELECT id FROM classes WHERE title = 'Intensiteetti'")]

# All test users have the password "salasana"
password_hash = generate_password_hash("salasana")
for i in range(1, user_count + 1):
    db.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
               ["user" + str(i), password_hash])

for i in range(1, workout_count + 1):
    user_id = random.randint(1, user_count)
    duration = random.randint(10, 180)
    distance = round(random.uniform(1, 30), 2)
    sent_at = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    db.execute("""INSERT INTO workouts (user_id, title, description, duration,
                                        distance, sent_at)
                  VALUES (?, ?, ?, ?, ?, ?)""",
               [user_id, "workout" + str(i), "description" + str(i), duration,
                distance, sent_at])
    db.execute("INSERT INTO workout_classes (workout_id, class_id) VALUES (?, ?)",
               [i, random.choice(sport_ids)])
    db.execute("INSERT INTO workout_classes (workout_id, class_id) VALUES (?, ?)",
               [i, random.choice(intensity_ids)])

for i in range(1, comment_count + 1):
    user_id = random.randint(1, user_count)
    workout_id = random.randint(1, workout_count)
    db.execute("""INSERT INTO comments (workout_id, user_id, content, sent_at)
                  VALUES (?, ?, ?, datetime('now'))""",
               [workout_id, user_id, "comment" + str(i)])

for i in range(1, like_count + 1):
    user_id = random.randint(1, user_count)
    workout_id = random.randint(1, workout_count)
    db.execute("INSERT OR IGNORE INTO likes (workout_id, user_id) VALUES (?, ?)",
               [workout_id, user_id])

db.commit()
db.close()
