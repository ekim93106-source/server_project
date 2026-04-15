from flask import Flask, request, jsonify
from flask_migrate import Migrate

from models import *
from schemas import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

@app.route('/workouts')
def get_workouts():
    workouts = Workout.query.all()
    return workouts_schema.dump(workouts)

@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    errors = workout_schema.validate(data)

    if errors:
        return jsonify(errors), 400

    workout = Workout(**data)

    db.session.add(workout)
    db.session.commit()

    return workout_schema.dump(workout)

@app.route('/exercises')
def get_exercises():
    exercises = Exercise.query.all()
    return exercises_schema.dump(exercises)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    errors = exercise_schema.validate(data)

    if errors:
        return jsonify(errors), 400

    exercise = Exercise(**data)

    db.session.add(exercise)
    db.session.commit()

    return exercise_schema.dump(exercise)

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>', methods=['POST'])
def add_exercise(workout_id, exercise_id):

    data = request.get_json()

    link = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data['reps'],
        sets=data['sets'],
        duration_seconds=data['duration_seconds']
    )

    db.session.add(link)
    db.session.commit()

    return jsonify({"message": "Added successfully"})

if __name__ == '__main__':
    app.run(port=5555, debug=True)