import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from config import settings
from database.connection import engine, Base
from routers import auth, users, expenses, income, receipts, budgets, analytics, admin

try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    print(f"Database table creation failed: {e}. Ensure database server is running.")

app = FastAPI(
    title=settings.APP_NAME,
    description="Backend API for AI Expense Tracker with Receipt Scanner",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(expenses.router)
app.include_router(income.router)
app.include_router(receipts.router)
app.include_router(budgets.router)
app.include_router(analytics.router)
app.include_router(admin.router)

@app.get("/", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "environment": settings.ENV,
        "debug_mode": settings.DEBUG
    }