import db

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
