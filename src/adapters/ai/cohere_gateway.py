from __future__ import annotations

import os
from typing import List

from src.domain.models import Conversation
from src.domain.ports import ChatModelGateway


class CohereGateway(ChatModelGateway):
    def __init__(self) -> None:
        self.api_key = os.getenv("COHERE_API_KEY")
        self.model_name = os.getenv("COHERE_MODEL", "command-r-plus")

    def generate_reply(self, conversation: Conversation, user_message: str) -> str:
        if not self.api_key:
            return f"[Mode démo] Réponse simulée à: {user_message}"

        import cohere

        client = cohere.ClientV2(api_key=self.api_key)
        messages = self._to_cohere_messages(conversation)
        response = client.chat(model=self.model_name, messages=messages)
        return response.message.content[0].text

    @staticmethod
    def _to_cohere_messages(conversation: Conversation) -> List[dict]:
        return [
            {"role": message.role, "content": message.content}
            for message in conversation.messages
        ]
