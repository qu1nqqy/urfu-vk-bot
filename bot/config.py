from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    vk_token: str

    # VK ID первого администратора — добавляется в БД автоматически при запуске
    admin_vk_id: int | None = None

    # SMTP для отправки уведомлений сотрудникам
    smtp_host: str = "smtp.yandex.ru"
    smtp_port: int = 465
    smtp_user: str = ""
    smtp_password: str = ""

    database_url: str = "sqlite+aiosqlite:///./data/bot.db"


settings = Settings()
