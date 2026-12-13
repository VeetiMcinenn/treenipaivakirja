import db

SINGLE_CHOICE_TITLES = ["Intensiteetti"]

def get_all_classes():
    sql = "SELECT id, title, value FROM classes ORDER BY id"
    result = db.query(sql)

    classes = {}
    for row in result:
        if row["title"] not in classes:
            classes[row["title"]] = []
        classes[row["title"]].append(row)
    return classes

def get_classes(workout_id):
    sql = """SELECT c.title, GROUP_CONCAT(c.value, ', ') class_values
             FROM classes c, workout_classes wc
             WHERE c.id = wc.class_id AND wc.workout_id = ?
             GROUP BY c.title
             ORDER BY MIN(c.id)"""
    return db.query(sql, [workout_id])

def get_class_ids(workout_id):
    sql = "SELECT class_id FROM workout_classes WHERE workout_id = ?"
    return [row["class_id"] for row in db.query(sql, [workout_id])]

def update_classes(workout_id, class_ids):
    sql = "DELETE FROM workout_classes WHERE workout_id = ?"
    db.execute(sql, [workout_id])

    sql = "INSERT INTO workout_classes (workout_id, class_id) VALUES (?, ?)"
    for class_id in class_ids:
        db.execute(sql, [workout_id, class_id])
