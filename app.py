import math
import re
import secrets
import sqlite3
from datetime import date
from flask import Flask
from flask import abort, flash, redirect, render_template, request, session
import markupsafe
import classes
import comments
import config
import likes
import workouts
import users

app = Flask(__name__)
app.secret_key = config.secret_key


# Helpers

def require_login():
    if "user_id" not in session:
        abort(403)

def check_csrf():
    if "csrf_token" not in request.form or "csrf_token" not in session:
        abort(403)
    if request.form["csrf_token"] != session["csrf_token"]:
        abort(403)

def parse_number(text, number_type):
    try:
        return number_type(text)
    except ValueError:
        return None

def parse_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None

def read_workout_form():
    title = request.form["title"].strip()
    description = request.form["description"]
    duration = parse_number(request.form["duration"], int)
    distance = None
    if request.form["distance"]:
        distance = parse_number(request.form["distance"], float)
    sent_at = parse_date(request.form["sent_at"])

    errors = []
    if not title or len(title) > 100:
        errors.append("VIRHE: otsikossa tulee olla 1–100 merkkiä")
    if len(description) > 1000:
        errors.append("VIRHE: kuvauksessa saa olla enintään 1000 merkkiä")
    if duration is None or not 1 <= duration <= 10000:
        errors.append("VIRHE: keston tulee olla kokonaisluku väliltä 1–10000 minuuttia")
    if request.form["distance"] and (distance is None or not 0 <= distance <= 10000):
        errors.append("VIRHE: matkan tulee olla luku väliltä 0–10000 km")
    if sent_at is None:
        errors.append("VIRHE: päivämäärä puuttuu tai on virheellinen")
    elif sent_at > date.today():
        errors.append("VIRHE: päivämäärä ei voi olla tulevaisuudessa")

    if errors:
        for error in errors:
            flash(error)
        return None
    return title, description, duration, distance, sent_at.isoformat()

def read_classes():
    class_titles = {}
    for title, options in classes.get_all_classes().items():
        for option in options:
            class_titles[str(option["id"])] = title

    class_ids = set(request.form.getlist("classes"))
    for title in classes.SINGLE_CHOICE_TITLES:
        class_ids.update(request.form.getlist("class_" + title))
    class_ids.discard("")
    if not class_ids <= class_titles.keys():
        abort(403)
    for title in classes.SINGLE_CHOICE_TITLES:
        if [class_titles[class_id] for class_id in class_ids].count(title) > 1:
            abort(403)
    return [int(class_id) for class_id in class_ids]

def safe_next_page(next_page):
    if not next_page or not next_page.startswith("/") or "\\" in next_page:
        return "/"
    if next_page.startswith(("//", "/login", "/register")):
        return "/"
    return next_page

def get_own_workout(workout_id):
    workout = workouts.get_workout(workout_id)
    if not workout:
        abort(404)
    if workout["user_id"] != session["user_id"]:
        abort(403)
    return workout


# Template filters

@app.template_filter()
def show_lines(content):
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)


# Error handlers

@app.errorhandler(403)
def forbidden(_error):
    return render_template("error.html", title="Ei oikeutta",
                           message="Sinulla ei ole oikeutta tähän toimintoon."), 403

@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", title="Sivua ei löytynyt",
                           message="Etsimääsi sivua tai harjoitusta ei ole olemassa."), 404


# Front page and search

@app.route("/")
@app.route("/<int:page>")
def index(page=1):
    page_size = 10
    page_count = max(math.ceil(workouts.workout_count() / page_size), 1)
    if page < 1:
        return redirect("/1")
    if page > page_count:
        return redirect("/" + str(page_count))

    return render_template("index.html", page=page, page_count=page_count,
                           workouts=workouts.get_workouts(page, page_size))

@app.route("/search")
def search():
    query = request.args.get("query")
    if query:
        results = workouts.find_workouts(query)
    else:
        query = ""
        results = []
    return render_template("search.html", query=query, results=results)


# Users

@app.route("/register")
def register():
    return render_template("register.html", filled={})

@app.route("/create", methods=["POST"])
def create():
    username = request.form["username"]
    password1 = request.form["password1"]
    password2 = request.form["password2"]

    errors = []
    if not 3 <= len(username) <= 16:
        errors.append("VIRHE: tunnuksessa tulee olla 3–16 merkkiä")
    if not re.fullmatch(r"[\w-]*", username):
        errors.append("VIRHE: tunnuksessa saa olla vain kirjaimia, numeroita sekä merkkejä _ ja -")
    if not 8 <= len(password1) <= 100:
        errors.append("VIRHE: salasanassa tulee olla 8–100 merkkiä")
    if password1 != password2:
        errors.append("VIRHE: salasanat eivät ole samat")
    if errors:
        for error in errors:
            flash(error)
        return render_template("register.html", filled={"username": username})

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        flash("VIRHE: tunnus on jo varattu")
        return render_template("register.html", filled={"username": username})
    return render_template("registered.html", username=username)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        filled = {"username": request.args.get("username", "")}
        next_page = safe_next_page(request.args.get("next_page"))
        return render_template("login.html", filled=filled, next_page=next_page)

    username = request.form["username"]
    password = request.form["password"]
    next_page = safe_next_page(request.form.get("next_page"))

    user_id = users.check_login(username, password)
    if user_id:
        session["user_id"] = user_id
        session["username"] = username
        session["csrf_token"] = secrets.token_hex(16)
        return redirect(next_page)
    flash("VIRHE: väärä tunnus tai salasana")
    return render_template("login.html", filled={"username": username},
                           next_page=next_page)

@app.route("/logout")
def logout():
    session.pop("user_id", None)
    session.pop("username", None)
    session.pop("csrf_token", None)
    return redirect("/")

@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(404)
    stats = users.get_stats(user_id)
    favorite_sports = users.get_favorite_sports(user_id)
    user_workouts = users.get_workouts(user_id)
    return render_template("show_user.html", user=user, stats=stats,
                           favorite_sports=favorite_sports, workouts=user_workouts)


# Workouts

@app.route("/new_workout")
def new_workout():
    require_login()
    return render_template("new_workout.html", classes=classes.get_all_classes(),
                           single_choice=classes.SINGLE_CHOICE_TITLES,
                           filled={}, class_ids=[], today=date.today().isoformat())

@app.route("/create_workout", methods=["POST"])
def create_workout():
    require_login()
    check_csrf()
    class_ids = read_classes()
    workout_data = read_workout_form()
    if not workout_data:
        return render_template("new_workout.html", classes=classes.get_all_classes(),
                           single_choice=classes.SINGLE_CHOICE_TITLES,
                               filled=request.form, class_ids=class_ids,
                               today=date.today().isoformat())
    workout_id = workouts.add_workout(session["user_id"], *workout_data)
    classes.update_classes(workout_id, class_ids)
    flash("Harjoitus lisätty")
    return redirect("/workout/" + str(workout_id))

@app.route("/workout/<int:workout_id>")
def show_workout(workout_id):
    workout = workouts.get_workout(workout_id)
    if not workout:
        abort(404)
    workout_classes = classes.get_classes(workout_id)
    workout_comments = comments.get_comments(workout_id)
    workout_likes = likes.get_likes(workout_id)
    liked = likes.has_liked(workout_id, session.get("user_id"))
    return render_template("show_workout.html", workout=workout, classes=workout_classes,
                           comments=workout_comments, likes=workout_likes, liked=liked)

@app.route("/edit_workout/<int:workout_id>", methods=["GET", "POST"])
def edit_workout(workout_id):
    require_login()
    workout = get_own_workout(workout_id)

    if request.method == "GET":
        return render_template("edit_workout.html", workout=workout, filled=workout,
                               classes=classes.get_all_classes(),
                           single_choice=classes.SINGLE_CHOICE_TITLES,
                               class_ids=classes.get_class_ids(workout_id),
                               today=date.today().isoformat())

    check_csrf()
    class_ids = read_classes()
    workout_data = read_workout_form()
    if not workout_data:
        return render_template("edit_workout.html", workout=workout, filled=request.form,
                               classes=classes.get_all_classes(),
                           single_choice=classes.SINGLE_CHOICE_TITLES, class_ids=class_ids,
                               today=date.today().isoformat())
    workouts.update_workout(workout_id, *workout_data)
    classes.update_classes(workout_id, class_ids)
    flash("Muutokset tallennettu")
    return redirect("/workout/" + str(workout_id))

@app.route("/remove_workout/<int:workout_id>", methods=["GET", "POST"])
def remove_workout(workout_id):
    require_login()
    workout = get_own_workout(workout_id)

    if request.method == "GET":
        return render_template("remove_workout.html", workout=workout)

    check_csrf()
    if "remove" in request.form:
        workouts.remove_workout(workout_id)
        flash("Harjoitus poistettu")
        return redirect("/user/" + str(session["user_id"]))
    return redirect("/workout/" + str(workout_id))


# Comments

@app.route("/create_comment", methods=["POST"])
def create_comment():
    require_login()
    check_csrf()

    workout = workouts.get_workout(request.form["workout_id"])
    if not workout:
        abort(403)
    content = request.form["content"].strip()
    if not content or len(content) > 1000:
        flash("VIRHE: kommentissa tulee olla 1–1000 merkkiä")
        return redirect("/workout/" + str(workout["id"]))

    comments.add_comment(workout["id"], session["user_id"], content)
    return redirect("/workout/" + str(workout["id"]))


# Likes

@app.route("/like_workout", methods=["POST"])
def like_workout():
    require_login()
    check_csrf()

    workout = workouts.get_workout(request.form["workout_id"])
    if not workout:
        abort(403)
    if workout["user_id"] == session["user_id"]:
        abort(403)

    if "like" in request.form:
        likes.add_like(workout["id"], session["user_id"])
    elif "unlike" in request.form:
        likes.remove_like(workout["id"], session["user_id"])
    else:
        abort(403)
    return redirect("/workout/" + str(workout["id"]))
