from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    plot_dpi: int = 200

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8" 