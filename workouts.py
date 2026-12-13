import db

def add_workout(user_id, title, description, duration, distance, sent_at):
    sql = """INSERT INTO workouts (user_id, title, description, duration, distance, sent_at)
             VALUES (?, ?, ?, ?, ?, ?)"""
    db.execute(sql, [user_id, title, description, duration, distance, sent_at])
    return db.last_insert_id()

def add_comment(workout_id, user_id, content):
    sql = """INSERT INTO comments (workout_id, user_id, content, sent_at)
             VALUES (?, ?, ?, datetime('now'))"""
    db.execute(sql, [workout_id, user_id, content])

def get_comments(workout_id):
    sql = """SELECT c.content, c.sent_at, u.id user_id, u.username
             FROM comments c, users u
             WHERE c.user_id = u.id AND c.workout_id = ?
             ORDER BY c.id"""
    return db.query(sql, [workout_id])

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

def get_workouts():
    sql = """SELECT w.id, w.title, w.duration, w.distance, w.sent_at,
                    u.id user_id, u.username
             FROM workouts w JOIN users u ON w.user_id = u.id
             ORDER BY w.sent_at DESC, w.id DESC"""
    return db.query(sql)

def get_workout(workout_id):
    sql = """SELECT w.id, w.title, w.description, w.duration, w.distance, w.sent_at,
                    u.id user_id, u.username
             FROM workouts w JOIN users u ON w.user_id = u.id
             WHERE w.id = ?"""
    result = db.query(sql, [workout_id])
    return result[0] if result else None

def update_workout(workout_id, title, description, duration, distance, sent_at):
    sql = """UPDATE workouts SET title = ?, description = ?, duration = ?,
                                 distance = ?, sent_at = ?
             WHERE id = ?"""
    db.execute(sql, [title, description, duration, distance, sent_at, workout_id])

def remove_workout(workout_id):
    sql = "DELETE FROM likes WHERE workout_id = ?"
    db.execute(sql, [workout_id])
    sql = "DELETE FROM comments WHERE workout_id = ?"
    db.execute(sql, [workout_id])
    sql = "DELETE FROM workout_classes WHERE workout_id = ?"
    db.execute(sql, [workout_id])
    sql = "DELETE FROM workouts WHERE id = ?"
    db.execute(sql, [workout_id])

def find_workouts(query):
    sql = """SELECT w.id, w.title, w.duration, w.distance, w.sent_at,
                    u.id user_id, u.username
             FROM workouts w JOIN users u ON w.user_id = u.id
             WHERE w.title LIKE ? OR w.description LIKE ?
             ORDER BY w.sent_at DESC, w.id DESC"""
    like = "%" + query + "%"
    return db.query(sql, [like, like])
