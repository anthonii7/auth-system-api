# Auth System

Module 5 exercise: register, log in to get a JWT, and use it to reach protected endpoints.

```
auth-system-api/
├── app/
│   ├── main.py            ← includes the auth router at /auth
│   ├── auth.py            ← password hashing, create_access_token, get_current_user
│   ├── database.py
│   ├── models/user.py     ← User table (stores hashed_password, never the real one)
│   ├── schemas/user.py    ← UserCreate, UserResponse, TokenResponse
│   └── routers/auth.py    ← /register, /token, /me, /dashboard
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

| Method | Path | Protected? | Does |
|---|---|---|---|
| POST | `/auth/register` | No | Create a user (201), 409 if username/email taken |
| POST | `/auth/token` | No | Log in with username + password, get a token |
| GET | `/auth/me` | Yes | Your profile |
| GET | `/auth/dashboard` | Yes | A welcome message |

## Trying it in /docs

1. POST `/auth/register` with a username, email, and password (8+ characters)
2. Click **Authorize** (lock icon), type the same username and password, click Authorize
3. GET `/auth/me` returns your profile
4. Click Authorize → Logout, then GET `/auth/me` again and you get 401

`bcrypt` is pinned to 4.0.1 because newer versions don't work with passlib.
