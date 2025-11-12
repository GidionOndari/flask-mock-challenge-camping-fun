from flask import Blueprint, request, jsonify
from .app import db
from .models import Camper, Activity, Signup

camper_routes = Blueprint("campers", __name__)
activity_routes = Blueprint("activities", __name__)
signup_routes = Blueprint("signups", __name__)

# ---------- CAMPERS ----------
@camper_routes.route("/campers", methods=["GET"])
def get_campers():
    campers = Camper.query.all()
    return jsonify([c.to_dict() for c in campers]), 200

@camper_routes.route("/campers/<int:id>", methods=["GET"])
def get_camper(id):
    camper = Camper.query.get(id)
    if not camper:
        return jsonify({"error": "Camper not found"}), 404
    signups = [s.to_dict() for s in camper.signups]
    result = camper.to_dict()
    result["signups"] = signups
    return jsonify(result), 200

@camper_routes.route("/campers", methods=["POST"])
def create_camper():
    data = request.get_json()
    errors = []
    name = data.get("name")
    age = data.get("age")

    if not name:
        errors.append("Name is required")
    if not isinstance(age, int) or age < 8 or age > 18:
        errors.append("Age must be an integer between 8 and 18")
    if errors:
        return jsonify({"errors": errors}), 400

    camper = Camper(name=name, age=age)
    db.session.add(camper)
    db.session.commit()
    return jsonify(camper.to_dict()), 201

@camper_routes.route("/campers/<int:id>", methods=["PATCH"])
def update_camper(id):
    camper = Camper.query.get(id)
    if not camper:
        return jsonify({"error": "Camper not found"}), 404

    data = request.get_json()
    name = data.get("name", camper.name)
    age = data.get("age", camper.age)
    errors = []

    if not name:
        errors.append("Name is required")
    if not isinstance(age, int) or age < 8 or age > 18:
        errors.append("Age must be an integer between 8 and 18")
    if errors:
        return jsonify({"errors": errors}), 400

    camper.name = name
    camper.age = age
    db.session.commit()
    return jsonify(camper.to_dict()), 202

# ---------- ACTIVITIES ----------
@activity_routes.route("/activities", methods=["GET"])
def get_activities():
    activities = Activity.query.all()
    return jsonify([a.to_dict() for a in activities]), 200

@activity_routes.route("/activities/<int:id>", methods=["DELETE"])
def delete_activity(id):
    activity = Activity.query.get(id)
    if not activity:
        return jsonify({"error": "Activity not found"}), 404
    db.session.delete(activity)
    db.session.commit()
    return "", 204

# ---------- SIGNUPS ----------
@signup_routes.route("/signups", methods=["POST"])
def create_signup():
    data = request.get_json()
    camper_id = data.get("camper_id")
    activity_id = data.get("activity_id")
    time = data.get("time")
    errors = []

    camper = Camper.query.get(camper_id)
    activity = Activity.query.get(activity_id)

    if not camper:
        errors.append("Camper not found")
    if not activity:
        errors.append("Activity not found")
    if not isinstance(time, int) or time < 0 or time > 23:
        errors.append("Time must be an integer between 0 and 23")

    if errors:
        return jsonify({"errors": errors}), 400

    signup = Signup(camper_id=camper_id, activity_id=activity_id, time=time)
    db.session.add(signup)
    db.session.commit()
    return jsonify(signup.to_dict()), 201
