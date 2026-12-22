from marshmallow import Schema, fields, validate


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    muscle_group = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=100)
    )


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)

    exercise_id = fields.Int(required=True)

    sets = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    reps = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    date = fields.Str(required=True)

    exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )