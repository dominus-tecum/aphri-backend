import os
from typing import List
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings loaded from environment variables"""
    
    # ============================================================
    # APP SETTINGS
    # ============================================================
    APP_NAME: str = os.getenv("APP_NAME", "Aphri")
    APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
    APP_DESCRIPTION: str = "Dating App - Match, Chat, Connect"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-this-in-production")
    BASE_URL: str = os.getenv("BASE_URL", "http://localhost:8000")
    DATA_DIR: str = os.getenv("DATA_DIR", "./data")
    FIREBASE_SERVICE_ACCOUNT: str = os.getenv("FIREBASE_SERVICE_ACCOUNT", "./firebase-service-account.json")
    
    # ============================================================
    # DATABASE
    # ============================================================
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")

    if not DATABASE_URL:
        raise RuntimeError(
            "DATABASE_URL environment variable is not set. "
            "Add it in AletCloud app environment variables."
        )

    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
    
    # ============================================================
    # JWT AUTHENTICATION
    # ============================================================
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # ============================================================
    # OPENAI - AI COMPATIBILITY FEATURE
    # ============================================================
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")  # or gpt-3.5-turbo for testing
    
    # ============================================================
    # CHAPA PAYMENT
    # ============================================================
    CHAPA_PUBLIC_KEY: str = os.getenv("CHAPA_PUBLIC_KEY", "")
    CHAPA_SECRET_KEY: str = os.getenv("CHAPA_SECRET_KEY", "")
    CHAPA_WEBHOOK_SECRET: str = os.getenv("CHAPA_WEBHOOK_SECRET", "")
    CHAPA_API_URL: str = "https://api.chapa.co/v1"
    
    # ============================================================
    # AWS S3 - PHOTO STORAGE
    # ============================================================
    AWS_ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    AWS_BUCKET_NAME: str = os.getenv("AWS_BUCKET_NAME", "aphri-photos")

    # ============================================================
    # CLOUDFLARE R2 - MEDIA STORAGE (chat attachments)
    # ============================================================
    R2_ACCESS_KEY_ID: str = os.getenv("R2_ACCESS_KEY_ID", "")
    R2_SECRET_ACCESS_KEY: str = os.getenv("R2_SECRET_ACCESS_KEY", "")
    R2_ENDPOINT: str = os.getenv("R2_ENDPOINT", "")
    R2_BUCKET: str = os.getenv("R2_BUCKET", "aphri-media")
    R2_PUBLIC_URL: str = os.getenv("R2_PUBLIC_URL", "")
    
    # ============================================================
    # PUSH NOTIFICATIONS
    # ============================================================
    FCM_SERVER_KEY: str = os.getenv("FCM_SERVER_KEY", "")
    APNS_KEY_ID: str = os.getenv("APNS_KEY_ID", "")
    APNS_TEAM_ID: str = os.getenv("APNS_TEAM_ID", "")
    APNS_AUTH_KEY: str = os.getenv("APNS_AUTH_KEY", "")

    # ============================================================
    # ADMIN DASHBOARD
    # ============================================================
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "change-me-now")
    ADMIN_JWT_SECRET: str = os.getenv("ADMIN_JWT_SECRET", "admin-secret-change-me")
    ADMIN_JWT_EXPIRE_HOURS: int = int(os.getenv("ADMIN_JWT_EXPIRE_HOURS", "8"))


    # ============================================================
    # EMAIL (SMTP)
    # ============================================================
    SMTP_HOST: str = os.getenv("SMTP_HOST", "")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SMTP_FROM: str = os.getenv("SMTP_FROM", "")
    TRANSLATION_INBOX: str = os.getenv("TRANSLATION_INBOX", "pearlcenter01@gmail.com")

    # ============================================================
    # CREDIT COSTS (cont.)
    # ============================================================
    CREDIT_COST_AMHARIC_TRANSLATION = 10
    
    # ============================================================
    # CORS
    # ============================================================
    ALLOWED_ORIGINS: List[str] = os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:19000,http://localhost:19006,https://4285-196-189-154-125.ngrok-free.app,https://*.ngrok-free.app"
    ).split(",")
    
    # ============================================================
    # RATE LIMITING
    # ============================================================
    RATE_LIMIT_REQUESTS: int = int(os.getenv("RATE_LIMIT_REQUESTS", "300"))
    RATE_LIMIT_PERIOD: int = int(os.getenv("RATE_LIMIT_PERIOD", "60"))
    
    # ============================================================
    # SUBSCRIPTION PLANS (in ETB)
    # ============================================================
    PLANS = {
        "starter": {
            "price": 300,
            "usd_display": 2.30,
            "name": "Starter",
            "duration_days": 30,
            "credits": 300,
            "description": "300 credits valid for 30 days"
        },
        "standard": {
            "price": 500,
            "usd_display": 3.85,
            "name": "Standard",
            "duration_days": 30,
            "credits": 500,
            "description": "500 credits valid for 30 days"
        },
        "premium": {
            "price": 1500,
            "usd_display": 11.50,
            "name": "Premium",
            "duration_days": 180,
            "credits": -1,  # -1 = unlimited
            "description": "Unlimited credits for 6 months"
        },
    }

    # ============================================================
    # CREDIT COSTS  (1 ETB = 1 credit)
    # ============================================================
    CREDIT_COST_ANSWER_QUESTIONS = 2
    CREDIT_COST_RATE_ANSWERS = 2

    # ============================================================
    # FEATURE TIERS
    # ============================================================
    FREE_TIER = {
        "max_photos": 999,  # Effectively unlimited
        "max_swipes_per_day": 10,
        "can_message": True,
        "see_who_liked_you": False,
        "read_receipts": False,
        "advanced_filters": False,
        "unlimited_swipes": False,
    }
    
    PREMIUM_TIER = {
        "max_photos": 999,  # Effectively unlimited
        "max_swipes_per_day": None,  # Unlimited
        "can_message": True,
        "see_who_liked_you": True,
        "read_receipts": True,
        "advanced_filters": True,
        "unlimited_swipes": True,
    }


settings = Settings()