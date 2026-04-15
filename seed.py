from app import app
from models import *

with app.app_context():

    db.session.query(WorkoutExercise).delete()
    db.session.query(Workout).delete()
    db.session.query(Exercise).delete()

    ex1 = Exercise(
        name="Pushups",
        category="Strength",
        equipment_needed=False
    )

    w1 = Workout(
        date="2026-04-15",
        duration_minutes=30,
        notes="Morning session"
    )

    db.session.add_all([ex1, w1])
    db.session.commit()