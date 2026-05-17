import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/appdb"
    )

class DevelopmentConfig(Config):
    DEBUG = True

class StagingConfig(Config):
    DEBUG = False

class ProductionConfig(Config):
    DEBUG = False

config = {
    "dev":        DevelopmentConfig,
    "staging":    StagingConfig,
    "production": ProductionConfig,
    "default":    DevelopmentConfig
}
