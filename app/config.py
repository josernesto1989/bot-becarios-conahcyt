from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./db.sqlite"
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str 
    SMTP_PASSWORD: str 
    EMAIL_FROM: str 
    SCRAPING_URL: str = "https://ejemplo.com/becarios"
    APP_NAME: str = "Bot Becarios CONAHCYT"

    JWT_SECRET_KEY: str = "tu-secret-key-cambiala-en-produccion"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"), 
        env_file_encoding="utf-8",
        extra="ignore" # Ignora variables extra en el .env si las hay
    )


settings = Settings()