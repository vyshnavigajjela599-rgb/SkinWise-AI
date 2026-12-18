
from fastapi import FastAPI
from app.database_config import engine, Base
from app.models.user import User
from app.routers.auth import router as auth_router
from app.models.skin_profile import SkinProfile
from app.routers.profile import router as profile_router
from app.routers.image import router as image_router
from app.routers.ingredients import router as ingredients_router
from app.routers.products import router as products_router
from app.routers.routine import router as routine_router
from app.models.progress import SkinProgress
from app.routers.progress import router as progress_router
from fastapi.middleware.cors import CORSMiddleware

# Creating our FastAPI application
app = FastAPI(
    title="SkinWise AI",
    description="AI-powered skincare analysis and personalized product recommendations",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Create database tables
Base.metadata.create_all(bind=engine)
app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(image_router)
app.include_router(ingredients_router)
app.include_router(products_router)
app.include_router(routine_router)
app.include_router(progress_router)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to SkinWise AI",
        "status": "Running Successfully"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "SkinWise AI"
    }


# About API
@app.get("/about")
def about():
    return {
        "project_name": "SkinWise AI",
        "purpose": "Personalized skincare recommendations",
        "version": "1.0"
    }
