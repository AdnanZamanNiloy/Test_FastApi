from fastapi import FastAPI
import models
from database import engine
from routers import auth, todos

# FastAPI application instance
app = FastAPI()

# This line creates all tables defined in your SQLAlchemy models
models.Base.metadata.create_all(bind=engine)

# Include routers for different functionalities
app.include_router(auth.router)
app.include_router(todos.router)


