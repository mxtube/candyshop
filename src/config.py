from pydantic import PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):

    model_config = SettingsConfigDict(env_file=['.env', '.pg.env'], env_file_encoding='utf-8', env_prefix='')

    # APP
    APP_NAME: str = 'candyshop'
    APP_PORT: int = 8000

    # DATABASE
    POSTGRES_HOST: str = 'localhost'
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = 'candyshop'
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    DB_ECHO: bool = False

    JWT_PRIVATE_KEY: str
    JWT_PUBLIC_KEY: str
    ACCESS_TOKEN_LIFETIME_SECONDS: int = 600
    REFRESH_TOKEN_LIFETIME_SECONDS: int = 86400
    ALGORITHM: str = 'ES256'

    @computed_field()
    @property
    def postgres_dsn(self) -> PostgresDsn:
        return PostgresDsn(
            f'postgresql+asyncpg://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@'
            f'{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}'
        )


settings = AppSettings()
