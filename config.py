import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET", SECRET_KEY)

    JWT_REFRESH_SECRET_KEY = os.getenv("JWT_REFRESH_SECRET", SECRET_KEY)

    MAIL_SERVER = os.getenv("SMTP_HOST") or os.getenv("MAIL_SERVER")

    MAIL_PORT = os.getenv("SMTP_PORT") or os.getenv("MAIL_PORT")

    MAIL_USERNAME = os.getenv("SMTP_USERNAME") or os.getenv("MAIL_USERNAME")

    MAIL_PASSWORD = os.getenv("SMTP_PASSWORD") or os.getenv("MAIL_PASSWORD")

    CACHE_TYPE = os.getenv("CACHE_TYPE", "SimpleCache")

    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")

    ENABLE_PWA = os.getenv("ENABLE_PWA", "True") == "True"

    DATABASE_ENGINE = (os.getenv("DATABASE_ENGINE") or os.getenv("DATABASE_TYPE") or "sqlite").lower()

    if DATABASE_ENGINE == "sqlite":
        SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI") or os.getenv("DATABASE_URL") or "sqlite:///school.db"
    else:
        SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL") or os.getenv("POSTGRES_URI")


class DevelopmentConfig(Config):

    DEBUG = True


class ProductionConfig(Config):

    DEBUG = False


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}