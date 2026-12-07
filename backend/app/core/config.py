from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_NAME: str = "BugBuster AI"
    APP_ENV: str = "development"
    DEBUG: bool = True

    DATABASE_URL: str = "sqlite:///./bugbuster.db"

    JWT_SECRET_KEY: str = "change-me"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60

    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o"

    SELENIUM_GRID_URL: str = "http://localhost:4444/wd/hub"
    # "pytest" runs generated scripts for real; "simulate" is used in tests/demos.
    EXECUTION_BACKEND: str = "pytest"

    SLACK_WEBHOOK_URL: str = ""
    EMAIL_SMTP_HOST: str = ""
    EMAIL_SMTP_PORT: int = 587
    EMAIL_USERNAME: str = ""
    EMAIL_PASSWORD: str = ""

    ALLURE_RESULTS_DIR: str = "./reports/allure-results"
    PDF_REPORTS_DIR: str = "./reports/pdf"

    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:5173"


settings = Settings()
