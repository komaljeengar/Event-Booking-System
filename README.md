# Event Booking System

## Overview

The **Event Booking System** is a backend-focused Flask application built with:

- Python
- Flask
- PostgreSQL
- SQLAlchemy ORM
- Jinja2 templates
- Bootstrap for styling

Users can register, log in, browse events, and book seats. The backend enforces seat availability and prevents double booking using database constraints and transactional booking logic.

## Features

- User registration and login with secure password hashing
- Session-based authentication
- Event listing with available seat counts
- Event detail view with a seat grid (available vs booked)
- Concurrency-safe seat booking using database transactions
- Unique booking constraint per seat
- User dashboard showing their bookings

## Requirements

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root with:

```bash
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/event_booking_db
```

Replace `username`, `password`, and database name as appropriate for your local PostgreSQL setup.

## Database Setup

1. Create a PostgreSQL database:

```bash
createdb event_booking_db
```

2. Run the application once to let SQLAlchemy create the tables, or later use migration tooling if you extend the project.

## Running the Application

From the project root:

```bash
python app.py
```

The server will start on `http://localhost:5000`.

## Screenshots (examples)

- Home page listing events
- Event detail page with seat grid
- Booking success message
- User dashboard with bookings

You can capture and add screenshots here after running the app locally.

