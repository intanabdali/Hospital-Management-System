from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Local PostgreSQL connection
    DATABASE_URL: str

    # Auth (Level 5 এ ব্যবহার হবে)
    SECRET_KEY: str = "change-this-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"

# পুরো app জুড়ে এই একটা object ব্যবহার হবে
settings = Settings()