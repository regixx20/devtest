from fastapi.testclient import TestClient

from src.adapters.api.app import app


client = TestClient(app)


def test_full_conversation_flow():
    create_res = client.post('/conversations')
    assert create_res.status_code == 200
    conversation_id = create_res.json()['id']

    send_res = client.post(f'/conversations/{conversation_id}/messages', json={'content': 'Salut'})
    assert send_res.status_code == 200
    assert 'reply' in send_res.json()

    history_res = client.get(f'/conversations/{conversation_id}')
    assert history_res.status_code == 200
    assert len(history_res.json()['messages']) == 2

    list_res = client.get('/conversations')
    assert list_res.status_code == 200
    assert any(c['id'] == conversation_id for c in list_res.json())

    reset_res = client.delete(f'/conversations/{conversation_id}')
    assert reset_res.status_code == 200
    assert reset_res.json()['messages'] == []
