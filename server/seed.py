from .app import create_app, db
from .models import Camper, Activity, Signup

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    campers = [
        Camper(name="Ashley Delgado", age=11),
        Camper(name="Caitlin", age=8),
        Camper(name="Lizzie", age=9),
        Camper(name="Nicholas Martinez", age=12)
    ]
    db.session.add_all(campers)

    activities = [
        Activity(name="Archery", difficulty=2),
        Activity(name="Swimming", difficulty=3),
        Activity(name="Hiking by the stream", difficulty=2),
        Activity(name="Listening to the birds chirp", difficulty=1)
    ]
    db.session.add_all(activities)
    db.session.commit()

    signups = [
        Signup(camper_id=1, activity_id=2, time=9),
        Signup(camper_id=1, activity_id=3, time=8)
    ]
    db.session.add_all(signups)
    db.session.commit()
    print("Database seeded successfully!")
