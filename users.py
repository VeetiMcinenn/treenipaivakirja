from werkzeug.security import check_password_hash, generate_password_hash

import db

def create_user(username, password):
    password_hash = generate_password_hash(password)
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    db.execute(sql, [username, password_hash])

def check_login(username, password):
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if not result:
        return None

    user_id = result[0]["id"]
    password_hash = result[0]["password_hash"]
    if check_password_hash(password_hash, password):
        return user_id
    return None

def get_user(user_id):
    sql = "SELECT id, username FROM users WHERE id = ?"
    result = db.query(sql, [user_id])
    return result[0] if result else None

def get_workouts(user_id):
    sql = """SELECT id, title, duration, distance, sent_at
             FROM workouts
             WHERE user_id = ?
             ORDER BY sent_at DESC, id DESC"""
    return db.query(sql, [user_id])

def get_stats(user_id):
    sql = """SELECT COUNT(id) workout_count,
                    SUM(duration) total_duration,
                    ROUND(SUM(distance), 2) total_distance,
                    MIN(sent_at) first_workout,
                    MAX(sent_at) last_workout,
                    (SELECT COUNT(*)
                     FROM likes l, workouts w
                     WHERE l.workout_id = w.id AND w.user_id = ?) like_count
             FROM workouts
             WHERE user_id = ?"""
    return db.query(sql, [user_id, user_id])[0]

def get_favorite_sports(user_id):
    sql = """SELECT c.value, COUNT(*) workout_count
             FROM workouts w, workout_classes wc, classes c
             WHERE w.id = wc.workout_id AND
                   wc.class_id = c.id AND
                   c.title = 'Laji' AND
                   w.user_id = ?
             GROUP BY c.id, c.value
             ORDER BY workout_count DESC, c.id
             LIMIT 3"""
    return db.query(sql, [user_id])
