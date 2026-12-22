from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(50), nullable=False)

    exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Workout {self.name}>"


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    muscle_group = db.Column(db.String(100), nullable=False)

    workouts = db.relationship(
        "WorkoutExercise",
        back_populates="exercise"
    )

    def __repr__(self):
        return f"<Exercise {self.name}>"


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )
    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )
    sets = db.Column(db.Integer, nullable=False)
    reps = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("sets > 0", name="check_positive_sets"),
        CheckConstraint("reps > 0", name="check_positive_reps"),
    )

    workout = db.relationship(
        "Workout",
        back_populates="exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workouts"
    )

    def __repr__(self):
        return f"<WorkoutExercise {self.id}>"