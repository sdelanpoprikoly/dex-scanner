from aiogram import BaseMiddleware


class OwnerOnly(BaseMiddleware):
    """Пропускает только апдейты от владельца, остальным не отвечает вообще."""

    def __init__(self, owner_id: int):
        self.owner_id = owner_id

    async def __call__(self, handler, event, data):
        user = data.get("event_from_user")
        if user is None or user.id != self.owner_id:
            return None
        return await handler(event, data)
