from datetime import datetime
from pathlib import Path

from sqlalchemy import DateTime, Float, String, func
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class RouteHistory(Base):
    """История найденных маршрутов (заполняется с Этапа 6-7)."""

    __tablename__ = "route_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    network: Mapped[str] = mapped_column(String(32))
    token: Mapped[str] = mapped_column(String(64))
    buy_dex: Mapped[str] = mapped_column(String(32))
    sell_dex: Mapped[str] = mapped_column(String(32))
    max_volume_usd: Mapped[float] = mapped_column(Float)
    gross_spread_pct: Mapped[float] = mapped_column(Float)
    costs_usd: Mapped[float] = mapped_column(Float)
    net_profit_usd: Mapped[float] = mapped_column(Float)


class Database:
    def __init__(self, url: str):
        if url.startswith("sqlite"):
            Path("data").mkdir(exist_ok=True)
        self.engine = create_async_engine(url)
        self.session: async_sessionmaker[AsyncSession] = async_sessionmaker(
            self.engine, expire_on_commit=False
        )

    async def init(self) -> None:
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def close(self) -> None:
        await self.engine.dispose()
