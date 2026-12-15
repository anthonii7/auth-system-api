from fastapi import FastAPI

from app.database import Base, engine
from app.models import user  # imported so Base knows about the users table
from app.routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth System", description="Register, log in, and use a JWT for protected routes")

app.include_router(auth.router, prefix="/auth", tags=["auth"])


@app.get("/")
def root():
    return {"app": "Auth System", "docs": "/docs"}
