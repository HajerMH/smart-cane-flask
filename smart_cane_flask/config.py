
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Create the instance directory if it does not exist
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)


class Config:
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-secret-change-before-deployment"
    )

    SQLALCHEMY_DATABASE_URI = (
        f"sqlite:///{INSTANCE_DIR / 'smart_cane.db'}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    LANGUAGES = ["en", "fr", "ar"]
    DEFAULT_LANGUAGE = "en"

    BABEL_DEFAULT_LOCALE = "en"
    BABEL_DEFAULT_TIMEZONE = "Africa/Tunis"
