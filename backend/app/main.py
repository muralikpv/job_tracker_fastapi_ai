from fastapi import FastAPI, Depends
from app.core.config import settings
from app.db.session import get_db
from sqlalchemy import text

from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession



async def get_time():
    return datetime.now().strftime("%H:%M:%S")

app = FastAPI(title=settings.app_name)

@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API"}

@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"states": "ok", "database": "ok"}

@app.get("/about")
async def about():
    return {"app": "Job Tracker", "version": "1.0"}

@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    
    return {"time": now}

@app.get("/greeting")
async def greeting(now: Annotated[str, Depends(get_time)]):
    return {"message": f"Hello, it is {now}"}

