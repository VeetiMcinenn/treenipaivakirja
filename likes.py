import db

def add_like(workout_id, user_id):
    sql = "INSERT OR IGNORE INTO likes (workout_id, user_id) VALUES (?, ?)"
    db.execute(sql, [workout_id, user_id])

def remove_like(workout_id, user_id):
    sql = "DELETE FROM likes WHERE workout_id = ? AND user_id = ?"
    db.execute(sql, [workout_id, user_id])

def get_likes(workout_id):
    sql = """SELECT u.id user_id, u.username
             FROM likes l, users u
             WHERE l.user_id = u.id AND l.workout_id = ?
             ORDER BY l.id"""
    return db.query(sql, [workout_id])

def has_liked(workout_id, user_id):
    sql = "SELECT id FROM likes WHERE workout_id = ? AND user_id = ?"
    return bool(db.query(sql, [workout_id, user_id]))
