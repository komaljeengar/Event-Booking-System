from sqlalchemy.exc import IntegrityError
from flask import Blueprint, redirect, url_for, flash, session, abort, render_template

from extensions import db
from models import Seat, Booking, Event, User


bookings_bp = Blueprint("bookings", __name__, url_prefix="/bookings")


def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return User.query.get(user_id)


@bookings_bp.route("/book/<int:seat_id>", methods=["POST"])
def book_seat(seat_id: int):
    user = get_current_user()
    if not user:
        flash("You must be logged in to book a seat.", "danger")
        return redirect(url_for("auth.login"))

    seat = Seat.query.get(seat_id)
    if not seat:
        abort(404, description="Seat not found")

    event = Event.query.get(seat.event_id)
    if not event:
        abort(404, description="Event not found")

    try:
        # Use a transaction to ensure concurrency-safe booking.
        booking = Booking(user_id=user.id, seat_id=seat.id)
        db.session.add(booking)
        db.session.commit()
        flash("Seat booked successfully.", "success")
    except IntegrityError:
        db.session.rollback()
        flash("This seat has already been booked.", "danger")

    return redirect(url_for("events.event_detail", event_id=event.id))


@bookings_bp.route("/dashboard")
def dashboard():
    user = get_current_user()
    if not user:
        flash("You must be logged in to view your dashboard.", "danger")
        return redirect(url_for("auth.login"))

    # Join bookings with seats and events for display.
    bookings = (
        db.session.query(Booking, Seat, Event)
        .join(Seat, Booking.seat_id == Seat.id)
        .join(Event, Seat.event_id == Event.id)
        .filter(Booking.user_id == user.id)
        .order_by(Booking.booking_time.desc())
        .all()
    )

    return render_template("dashboard.html", bookings=bookings)

