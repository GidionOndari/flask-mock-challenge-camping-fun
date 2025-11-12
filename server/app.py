from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///camp.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # Import models and routes
    from . import models
    from .routes import camper_routes, activity_routes, signup_routes

    # Register Blueprints
    app.register_blueprint(camper_routes)
    app.register_blueprint(activity_routes)
    app.register_blueprint(signup_routes)

    return app
