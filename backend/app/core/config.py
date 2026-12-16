from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    google_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash-lite"
    chroma_path: str = "./chroma_data"
    upload_dir: str = "./uploads"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()