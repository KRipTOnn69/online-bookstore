import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "bookstore-secret-key-change-in-production")
    # SQLite — no setup needed, database file stored in project folder
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "bookstore.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
