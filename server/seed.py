from app import app
from models import db, Workout, Exercise, WorkoutExercise


with app.app_context():

    db.create_all()

    # Create exercises
    pushups = Exercise(
        name="Push Ups",
        muscle_group="Chest"
    )

    squats = Exercise(
        name="Squats",
        muscle_group="Legs"
    )

    planks = Exercise(
        name="Plank",
        muscle_group="Core"
    )

    db.session.add_all([pushups, squats, planks])
    db.session.commit()

    # Create a workout
    workout = Workout(
        name="Morning Workout",
        date="2026-12-23"
    )

    db.session.add(workout)
    db.session.commit()

    # Add exercises to the workout
    db.session.add_all([
        WorkoutExercise(
            workout_id=workout.id,
            exercise_id=pushups.id,
            sets=3,
            reps=15
        ),
        WorkoutExercise(
            workout_id=workout.id,
            exercise_id=squats.id,
            sets=3,
            reps=20
        ),
        WorkoutExercise(
            workout_id=workout.id,
            exercise_id=planks.id,
            sets=3,
            reps=1
        )
    ])

    db.session.commit()

    print("Database seeded successfully!")