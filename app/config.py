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

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"), 
        env_file_encoding="utf-8",
        extra="ignore" # Ignora variables extra en el .env si las hay
    )


settings = Settings()