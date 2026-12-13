import db

def add_workout(user_id, title, description, duration, distance, sent_at):
    sql = """INSERT INTO workouts (user_id, title, description, duration, distance, sent_at)
             VALUES (?, ?, ?, ?, ?, ?)"""
    db.execute(sql, [user_id, title, description, duration, distance, sent_at])
    return db.last_insert_id()

def workout_count():
    sql = "SELECT COUNT(*) FROM workouts"
    return db.query(sql)[0][0]

def get_workouts(page, page_size):
    sql = """SELECT w.id, w.title, w.duration, w.distance, w.sent_at,
                    u.id user_id, u.username
             FROM workouts w JOIN users u ON w.user_id = u.id
             ORDER BY w.sent_at DESC, w.id DESC
             LIMIT ? OFFSET ?"""
    limit = page_size
    offset = page_size * (page - 1)
    return db.query(sql, [limit, offset])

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
    # LIKE '%...%' has to scan all workouts anyway, so the date index is
    # not used here: going through it would only make the scan slower
    sql = """SELECT w.id, w.title, w.duration, w.distance, w.sent_at,
                    u.id user_id, u.username
             FROM workouts w NOT INDEXED JOIN users u ON w.user_id = u.id
             WHERE w.title LIKE ? OR w.description LIKE ?
             ORDER BY w.sent_at DESC, w.id DESC"""
    like = "%" + query + "%"
    return db.query(sql, [like, like])
