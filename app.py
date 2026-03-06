from dotenv import load_dotenv
import os

load_dotenv()

from flask import Flask
from config import get_config
from extensions import db
from routes.auth import auth_bp
from routes.events import events_bp
from routes.bookings import bookings_bp
from models import User, Event, Seat, Booking  # noqa: F401  # ensure models are imported


def create_app():
    app = Flask(__name__)
    app.config.from_object(get_config())

    # Initialize extensions
    db.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(bookings_bp)

    # Ensure all tables exist once the app is created.
    # This works both for the web server and for scripts like seed.py.
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5001)

