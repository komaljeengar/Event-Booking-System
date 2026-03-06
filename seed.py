from datetime import datetime, timedelta

from app import create_app
from extensions import db
from models import Event


def create_sample_events():
    """
    Create a few sample events with generated seats.
    Safe to run multiple times: it will not duplicate events with the same title.
    """
    app = create_app()

    with app.app_context():
        sample_events = [
            {
                "title": "Tech Conference 2026",
                "description": "A full-day conference on modern software engineering and cloud-native architectures.",
                "location": "San Francisco, CA",
                "days_from_now": 7,
                "total_seats": 50,
            },
            {
                "title": "Music Festival Night",
                "description": "Live performances by top bands and DJs.",
                "location": "Los Angeles, CA",
                "days_from_now": 14,
                "total_seats": 120,
            },
            {
                "title": "Startup Pitch Day",
                "description": "Early-stage startups pitching to investors and mentors.",
                "location": "New York, NY",
                "days_from_now": 21,
                "total_seats": 80,
            },
        ]

        created = 0
        for data in sample_events:
            existing = Event.query.filter_by(title=data["title"]).first()
            if existing:
                # Ensure seats exist for existing events.
                existing.generate_seats()
                continue

            event_date = datetime.utcnow() + timedelta(days=data["days_from_now"])
            event = Event(
                title=data["title"],
                description=data["description"],
                location=data["location"],
                event_date=event_date,
                total_seats=data["total_seats"],
            )
            db.session.add(event)
            db.session.flush()  # get event.id
            event.generate_seats()
            created += 1

        db.session.commit()
        print(f"Sample events created (if missing): {created}")


if __name__ == "__main__":
    create_sample_events()

