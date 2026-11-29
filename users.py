import db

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
                    MAX(sent_at) last_workout
             FROM workouts
             WHERE user_id = ?"""
    return db.query(sql, [user_id])[0]
