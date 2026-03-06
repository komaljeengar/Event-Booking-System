from flask import Blueprint, render_template, abort

from extensions import db
from models import Event, Seat, Booking


events_bp = Blueprint("events", __name__)


@events_bp.route("/")
def index():
    events = (
        db.session.query(Event)
        .order_by(Event.event_date.asc())
        .all()
    )

    event_data = []
    for event in events:
        total_seats = event.total_seats
        booked_count = (
            db.session.query(Booking)
            .join(Seat, Booking.seat_id == Seat.id)
            .filter(Seat.event_id == event.id)
            .count()
        )
        available_seats = total_seats - booked_count
        event_data.append(
            {
                "event": event,
                "available_seats": available_seats,
            }
        )

    return render_template("index.html", events=event_data)


@events_bp.route("/events/<int:event_id>")
def event_detail(event_id: int):
    event = Event.query.get(event_id)
    if not event:
        abort(404, description="Event not found")

    seats = (
        Seat.query.filter_by(event_id=event.id)
        .order_by(Seat.seat_number.asc())
        .all()
    )

    booked_seat_ids = {b.seat_id for b in Booking.query.join(Seat).filter(Seat.event_id == event.id)}

    return render_template(
        "event_detail.html",
        event=event,
        seats=seats,
        booked_seat_ids=booked_seat_ids,
    )

