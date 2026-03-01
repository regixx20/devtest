from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from .models import Conversation


class ConversationRepository(ABC):
    @abstractmethod
    def create(self) -> Conversation:
        raise NotImplementedError

    @abstractmethod
    def get(self, conversation_id: str) -> Conversation:
        raise NotImplementedError

    @abstractmethod
    def save(self, conversation: Conversation) -> None:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> List[Conversation]:
        raise NotImplementedError

    @abstractmethod
    def reset(self, conversation_id: str) -> Conversation:
        raise NotImplementedError


class ChatModelGateway(ABC):
    @abstractmethod
    def generate_reply(self, conversation: Conversation, user_message: str) -> str:
        raise NotImplementedError
