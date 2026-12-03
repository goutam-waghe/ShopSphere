from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "SHOPSPHERE"
    APP_ENV: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str
    SECRET_KEY: str 

    model_config = SettingsConfigDict(
    env_file=".env",
    case_sensitive=True
)


settings = Settings()