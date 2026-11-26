import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    bot_token: str
    owner_id: int
    database_url: str


def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    owner = os.getenv("OWNER_ID", "").strip()
    if not token or not owner.isdigit():
        raise SystemExit("Заполни BOT_TOKEN и OWNER_ID в файле .env")
    return Settings(
        bot_token=token,
        owner_id=int(owner),
        database_url=os.getenv("DATABASE_URL", "sqlite+aiosqlite:///data/scanner.db"),
    )
