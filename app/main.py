from fastapi import FastAPI
from app.routes import user, auth
from app.database import Base, engine
from app import models   # ✅ ADD THIS
from app.routes import auth

app = FastAPI()

@app.get("/")
def home():
    return {"message": "StudentOS Backend Running 🚀"}

# include routes
app.include_router(user.router, prefix="/api")
app.include_router(auth.router, prefix="/auth")

# create tables on startup
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)