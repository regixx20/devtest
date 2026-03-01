from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from src.domain.models import Conversation, Message
from src.domain.ports import ConversationRepository


class JsonConversationRepository(ConversationRepository):
    def __init__(self, filepath: str = "data/conversations.json") -> None:
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        if not self.filepath.exists():
            self._write_all({})

    def create(self) -> Conversation:
        conversation = Conversation()
        data = self._read_all()
        data[conversation.id] = self._conversation_to_dict(conversation)
        self._write_all(data)
        return conversation

    def get(self, conversation_id: str) -> Conversation:
        data = self._read_all()
        if conversation_id not in data:
            raise KeyError(conversation_id)
        return self._dict_to_conversation(data[conversation_id])

    def save(self, conversation: Conversation) -> None:
        data = self._read_all()
        data[conversation.id] = self._conversation_to_dict(conversation)
        self._write_all(data)

    def list_all(self) -> List[Conversation]:
        data = self._read_all()
        return [self._dict_to_conversation(raw) for raw in data.values()]

    def reset(self, conversation_id: str) -> Conversation:
        data = self._read_all()
        if conversation_id not in data:
            raise KeyError(conversation_id)
        data[conversation_id]["messages"] = []
        self._write_all(data)
        return self._dict_to_conversation(data[conversation_id])

    def _read_all(self) -> Dict:
        with self.filepath.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write_all(self, data: Dict) -> None:
        with self.filepath.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @staticmethod
    def _conversation_to_dict(conversation: Conversation) -> Dict:
        return {
            "id": conversation.id,
            "messages": [
                {"role": m.role, "content": m.content, "created_at": m.created_at}
                for m in conversation.messages
            ],
        }

    @staticmethod
    def _dict_to_conversation(raw: Dict) -> Conversation:
        messages = [
            Message(
                role=m["role"],
                content=m["content"],
                created_at=m.get("created_at", ""),
            )
            for m in raw.get("messages", [])
        ]
        return Conversation(id=raw["id"], messages=messages)
