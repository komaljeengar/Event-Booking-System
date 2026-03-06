from datetime import datetime

from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    bookings = db.relationship("Booking", back_populates="user", lazy="dynamic")

    def set_password(self, password: str) -> None:
        # Explicitly use pbkdf2:sha256 to avoid relying on hashlib.scrypt,
        # which is not available in some Python builds (e.g. certain macOS
        # system Pythons). pbkdf2:sha256 is still a secure, salted hash.
        self.password_hash = generate_password_hash(password, method="pbkdf2:sha256")

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)


class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    location = db.Column(db.String(255), nullable=False)
    event_date = db.Column(db.DateTime, nullable=False)
    total_seats = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    seats = db.relationship(
        "Seat",
        back_populates="event",
        lazy="dynamic",
        cascade="all, delete-orphan",
    )

    def generate_seats(self):
        """
        Generate seats for this event from 1..total_seats.
        This function should be called after the event is created and before users can book.
        """
        existing_count = self.seats.count()
        if existing_count > 0:
            return
        for num in range(1, self.total_seats + 1):
            seat = Seat(event=self, seat_number=num)
            db.session.add(seat)


class Seat(db.Model):
    __tablename__ = "seats"

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("events.id", ondelete="CASCADE"), nullable=False
    )
    seat_number = db.Column(db.Integer, nullable=False)

    event = db.relationship("Event", back_populates="seats")
    booking = db.relationship(
        "Booking", back_populates="seat", uselist=False, cascade="all, delete-orphan"
    )

    __table_args__ = (
        db.UniqueConstraint("event_id", "seat_number", name="uq_event_seat_number"),
    )


class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    seat_id = db.Column(
        db.Integer, db.ForeignKey("seats.id", ondelete="CASCADE"), nullable=False
    )
    booking_time = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship("User", back_populates="bookings")
    seat = db.relationship("Seat", back_populates="booking")

    __table_args__ = (
        db.UniqueConstraint("seat_id", name="uq_booking_seat"),
    )

