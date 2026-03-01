# Hexagonal Chatbot Kata

Application web de chatbot IA construite avec une architecture hexagonale (clean architecture).

## Architecture

- **Domaine (`src/domain`)**: entités et ports.
- **Application (`src/application`)**: cas d'usage (`ChatService`).
- **Adapters (`src/adapters`)**:
  - `api`: REST FastAPI
  - `persistence`: persistance JSON
  - `ai`: intégration Cohere (ou mode démo sans clé API)
  - `ui`: interface web HTML/JS

## Lancer l'application

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

Puis ouvrir `http://localhost:8000`.

## Endpoints REST

- `POST /conversations` : créer une conversation
- `POST /conversations/{id}/messages` : envoyer un message
- `GET /conversations/{id}` : récupérer l'historique
- `GET /conversations` : lister les conversations
- `DELETE /conversations/{id}` : réinitialiser l'historique

## Variables d'environnement

- `COHERE_API_KEY` : active les réponses réelles via Cohere
- `COHERE_MODEL` (optionnel): modèle Cohere à utiliser

Sans clé API, l'application fonctionne en mode démo avec réponse simulée.

## Tests

```bash
pytest
```
