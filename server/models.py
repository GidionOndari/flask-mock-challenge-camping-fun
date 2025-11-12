from .app import db
#camper
class Camper(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer, nullable=False)

    signups = db.relationship("Signup", back_populates="camper", cascade="all, delete-orphan")

    def to_dict(self):
        return {"id": self.id, "name": self.name, "age": self.age}

#activities
class Activity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    difficulty = db.Column(db.Integer, nullable=False)

    signups = db.relationship("Signup", back_populates="activity", cascade="all, delete-orphan")

    def to_dict(self):
        return {"id": self.id, "name": self.name, "difficulty": self.difficulty}

#sign ups
class Signup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    camper_id = db.Column(db.Integer, db.ForeignKey("camper.id"), nullable=False)
    activity_id = db.Column(db.Integer, db.ForeignKey("activity.id"), nullable=False)
    time = db.Column(db.Integer, nullable=False)

    camper = db.relationship("Camper", back_populates="signups")
    activity = db.relationship("Activity", back_populates="signups")

    def to_dict(self):
        return {
            "id": self.id,
            "camper_id": self.camper_id,
            "activity_id": self.activity_id,
            "time": self.time,
            "camper": self.camper.to_dict(),
            "activity": self.activity.to_dict()
        }
