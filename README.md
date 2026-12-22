# Workout Backend API

## Description
A Flask REST API for managing workouts and exercises. The application uses Flask-SQLAlchemy for database management and Marshmallow for data validation and serialization.

## Technologies Used
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Project Structure
```text
workout-backend/
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   └── seed.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Run the application using:

```bash
python server/app.py
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API status |
| GET | /workouts | Get all workouts |
| POST | /workouts | Create a workout |
| GET | /workouts/ID | Get one workout |
| DELETE | /workouts/ID | Delete a workout |
| GET | /exercises | Get all exercises |
| POST | /exercises | Create an exercise |
| GET | /exercises/ID | Get one exercise |
| DELETE | /exercises/ID | Delete an exercise |
| POST | /workouts/ID/exercises | Add an exercise to a workout |

## Database
The application uses SQLite and SQLAlchemy relationships to connect workouts, exercises, and workout exercises.

## Validation
Marshmallow validates incoming data, while database constraints ensure that sets and reps are positive values.