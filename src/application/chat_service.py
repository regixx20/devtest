from __future__ import annotations

from dataclasses import asdict
from typing import Dict, List

from src.domain.models import Conversation
from src.domain.ports import ChatModelGateway, ConversationRepository


class ConversationNotFoundError(Exception):
    pass


class ChatService:
    def __init__(self, repository: ConversationRepository, model: ChatModelGateway) -> None:
        self.repository = repository
        self.model = model

    def create_conversation(self) -> Dict:
        conversation = self.repository.create()
        return self._serialize_conversation(conversation)

    def send_message(self, conversation_id: str, content: str) -> Dict:
        try:
            conversation = self.repository.get(conversation_id)
        except KeyError as exc:
            raise ConversationNotFoundError(conversation_id) from exc

        conversation.add_user_message(content)
        assistant_reply = self.model.generate_reply(conversation, content)
        conversation.add_assistant_message(assistant_reply)
        self.repository.save(conversation)
        return {"reply": assistant_reply, "conversation": self._serialize_conversation(conversation)}

    def get_history(self, conversation_id: str) -> Dict:
        try:
            conversation = self.repository.get(conversation_id)
        except KeyError as exc:
            raise ConversationNotFoundError(conversation_id) from exc

        return self._serialize_conversation(conversation)

    def list_conversations(self) -> List[Dict]:
        return [self._serialize_conversation(c) for c in self.repository.list_all()]

    def reset_conversation(self, conversation_id: str) -> Dict:
        try:
            conversation = self.repository.reset(conversation_id)
        except KeyError as exc:
            raise ConversationNotFoundError(conversation_id) from exc

        return self._serialize_conversation(conversation)

    @staticmethod
    def _serialize_conversation(conversation: Conversation) -> Dict:
        return {
            "id": conversation.id,
            "messages": [asdict(msg) for msg in conversation.messages],
        }
