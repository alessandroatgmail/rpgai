# RPG Backend

Event-driven microservices backend for a single-player text RPG.
The player types free text; an LLM agent interprets the intent, calls authoritative
game services, and streams a narrative description back over WebSocket.

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-async-green)

## Architecture overview

| Layer | Technology |
|---|---|
| Web framework | FastAPI (async) |
| Event bus | RabbitMQ via FastStream |
| Database | PostgreSQL (one instance per service) |
| Cache / session state | Redis |
| LLM agent | Pydantic AI + Anthropic Claude |
| Containerisation | Docker Compose |

Twelve services: `player`, `inventory`, `combat`, `world`, `economy`, `quest`,
`progression`, `session`, `npc`, `world-clock`, `npc-scheduler`, `gm-agent`.

See [docs/architecture.md](docs/architecture.md) for the full design and
[docs/events.md](docs/events.md) for the complete event catalogue.

## Prerequisites

- Docker Desktop (or Docker Engine + Compose plugin) >= 24
- Python 3.12 (only needed to run linters/tests locally outside Docker)
- An Anthropic API key

## Quick start

### 1. Clone and scaffold

```bash
git clone <repo-url> rpg-backend
cd rpg-backend
bash scaffold.sh        # creates the full folder structure
```

### 2. Configure environment variables

```bash
cp .env.example .env
# Edit .env and set at minimum:
#   ANTHROPIC_API_KEY=your-key-here
```

### 3. Populate licensed content

The `content/` folder is **not included in this repository** because it contains
proprietary game data. You must provide it before starting the services.

Expected structure:

```
content/
├── world/
│   └── rooms.yaml
├── items/
│   └── items.yaml
├── npcs/
│   └── npcs.yaml
└── economy/
    └── shops.yaml
```

See [content/README.md](content/README.md) for the expected format of each file.
The services that need content (`world-service`, `npc-service`) will refuse to start
with a clear error if the files are missing.

### 4. Start the stack

```bash
# Production-like (no hot reload)
docker compose up --build

# Development (hot reload + content volume mounted)
docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build
```

All services are healthy when you see no restart loops in `docker compose ps`.

### 5. Connect a client

Open a WebSocket connection to the GM agent:

```
ws://localhost:8000/ws/<player_id>
```

Send plain text messages. The server streams narrative prose back token by token.

## Running linters and type checks locally

```bash
pip install ruff mypy

# Lint
ruff check .

# Type check
mypy .
```

## Running tests

```bash
pip install pytest pytest-asyncio testcontainers

# Unit tests only (no Docker needed)
pytest services/ shared/ -m "not integration"

# All tests including integration (requires Docker)
pytest services/ shared/
```

## Project structure

```
rpg-backend/
├── services/          # One folder per microservice
├── shared/            # Shared event schemas, DB helpers, content loader
├── infrastructure/    # docker-compose.yml, nginx config
├── content/           # Licensed game data — NOT in Git, mounted at runtime
└── docs/              # Architecture decisions and event catalogue
```

## License

Source code: [Apache License 2.0](LICENSE).

The game content in `content/` is proprietary and subject to a separate
third-party license. It is not distributed with this repository.