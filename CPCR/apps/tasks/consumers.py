from __future__ import annotations

import json

from channels.generic.websocket import AsyncJsonWebsocketConsumer


class TaskStatusConsumer(AsyncJsonWebsocketConsumer):
    """Publishes task status updates to subscribed desktop clients."""

    group_name = "task_status_updates"

    async def connect(self) -> None:  # type: ignore[override]
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, code: int) -> None:  # type: ignore[override]
        await self.channel_layer.group_discard(self.group_name, self.channel_name)
        await super().disconnect(code)

    async def task_status(self, event):
        await self.send_json(event["data"])

    async def receive(self, text_data=None, bytes_data=None):  # type: ignore[override]
        if text_data:
            payload = json.loads(text_data)
            await self.send_json({"echo": payload})
