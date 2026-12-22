
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from marshmallow import ValidationError

from models import db, Workout, Exercise, WorkoutExercise
from schemas import WorkoutSchema, ExerciseSchema, WorkoutExerciseSchema

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workouts.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()


@app.route("/")
def home():
    return jsonify({"message": "Workout API is running!"})


@app.route("/workouts", methods=["GET", "POST"])
def workouts():
    if request.method == "GET":
        return jsonify(workouts_schema.dump(Workout.query.all())), 200

    try:
        data = workout_schema.load(request.get_json() or {})
        workout = Workout(**data)
        db.session.add(workout)
        db.session.commit()
        return jsonify(workout_schema.dump(workout)), 201
    except ValidationError as error:
        return jsonify(error.messages), 400


@app.route("/workouts/<int:id>", methods=["GET", "DELETE"])
def workout_details(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    if request.method == "GET":
        return jsonify(workout_schema.dump(workout)), 200

    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted successfully"}), 200


@app.route("/exercises", methods=["GET", "POST"])
def exercises():
    if request.method == "GET":
        return jsonify(exercises_schema.dump(Exercise.query.all())), 200

    try:
        data = exercise_schema.load(request.get_json() or {})
        exercise = Exercise(**data)
        db.session.add(exercise)
        db.session.commit()
        return jsonify(exercise_schema.dump(exercise)), 201
    except ValidationError as error:
        return jsonify(error.messages), 400


@app.route("/exercises/<int:id>", methods=["GET", "DELETE"])
def exercise_details(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    if request.method == "GET":
        return jsonify(exercise_schema.dump(exercise)), 200

    WorkoutExercise.query.filter_by(exercise_id=id).delete()
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": "Exercise deleted successfully"}), 200


@app.route("/workouts/<int:id>/exercises", methods=["POST"])
def add_exercise(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    try:
        data = workout_exercise_schema.load(request.get_json() or {})
        exercise = db.session.get(Exercise, data["exercise_id"])

        if not exercise:
            return jsonify({"error": "Exercise not found"}), 404

        entry = WorkoutExercise(
            workout_id=id,
            exercise_id=exercise.id,
            sets=data["sets"],
            reps=data["reps"]
        )

        db.session.add(entry)
        db.session.commit()

        return jsonify({
            "message": "Exercise added successfully",
            "exercise": exercise_schema.dump(exercise),
            "sets": entry.sets,
            "reps": entry.reps
        }), 201

    except ValidationError as error:
        return jsonify(error.messages), 400


if __name__ == "__main__":
    app.run(debug=True)
