from src.application.chat_service import ChatService
from src.domain.models import Conversation
from src.domain.ports import ChatModelGateway, ConversationRepository


class InMemoryRepo(ConversationRepository):
    def __init__(self):
        self.items = {}

    def create(self):
        conv = Conversation()
        self.items[conv.id] = conv
        return conv

    def get(self, conversation_id: str):
        if conversation_id not in self.items:
            raise KeyError
        return self.items[conversation_id]

    def save(self, conversation: Conversation) -> None:
        self.items[conversation.id] = conversation

    def list_all(self):
        return list(self.items.values())

    def reset(self, conversation_id: str):
        if conversation_id not in self.items:
            raise KeyError
        self.items[conversation_id].messages = []
        return self.items[conversation_id]


class FakeModel(ChatModelGateway):
    def generate_reply(self, conversation: Conversation, user_message: str) -> str:
        return f"echo:{user_message}"


def test_send_message_persists_history():
    service = ChatService(repository=InMemoryRepo(), model=FakeModel())
    conversation = service.create_conversation()

    response = service.send_message(conversation["id"], "bonjour")

    assert response["reply"] == "echo:bonjour"
    messages = response["conversation"]["messages"]
    assert len(messages) == 2
    assert messages[0]["role"] == "user"
    assert messages[1]["role"] == "assistant"


def test_reset_conversation_clears_messages():
    service = ChatService(repository=InMemoryRepo(), model=FakeModel())
    conversation = service.create_conversation()
    service.send_message(conversation["id"], "hello")

    reset = service.reset_conversation(conversation["id"])

    assert reset["messages"] == []
