# Social App (Flask)

A small Flask-based backend for a toy social application. It provides user signup/login, simple follow/unfollow relationships, and a few JSON API endpoints to inspect users and their followers/following. The app uses SQLite for storage and is intended as a learning / internship project.

## Features

- User signup, login and logout (session-based using Flask-Login)
- Persistent user storage with SQLite (via Flask-SQLAlchemy)
- Follow / unfollow relationships between users
- Simple JSON REST endpoints for clients
- CORS configured for a frontend served from `http://localhost:8080`

## Tech stack

- Python 3.8+ (recommended)
- Flask
- Flask-Login
- Flask-SQLAlchemy
- Flask-CORS
- Werkzeug (for password hashing)

## Quick start

1. Clone the repository and change directory:

```powershell
cd "social-app"
```

2. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

3. Install dependencies. If you don't have a `requirements.txt`, install the minimal set directly:

```powershell
pip install flask flask-login flask-sqlalchemy flask-cors werkzeug
```

4. Run the app:

```powershell
python main.py
```

The server will start in development mode and listen on http://127.0.0.1:5000 by default.

## API overview

All endpoints are JSON-friendly and located under the root URL. The app uses server-side sessions (Flask-Login).

- POST /signup
	- Create a new user. JSON body: { "email": string, "password": string, "username": string }
	- Returns 201 with created user object on success.

- POST /login
	- Login existing user. JSON body: { "email": string, "password": string }
	- Returns 200 and user object on success.

- GET /logout
	- Logs out the currently authenticated user.

- GET /users
	- Returns a list of users. Each user object includes id, username, email, followers, following.

- GET /users/<id>
	- Get a single user by id.

- POST /users/<user_id>/follow/<target_id>
	- Make user with id `user_id` follow user `target_id`.

- POST /users/<user_id>/unfollow/<target_id>
	- Make user with id `user_id` unfollow user `target_id`.

User object shape (example):

```json
{
	"id": 1,
	"username": "alice",
	"email": "alice@example.com",
	"followers": ["bob"],
	"following": ["charlie"]
}
```

Notes:
- The app currently returns simple messages and user objects; there is no pagination or rate limiting.
- Follow/unfollow endpoints expect integer IDs and will return 404 if users are not found.

## Configuration & data

- The app uses an SQLite file `database.db` in the project root. The database is created automatically on first run.
- Secret key is set in `website/__init__.py` as a constant for convenience.

