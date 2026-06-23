#!/usr/bin/env bash
# Creates the full monorepo folder structure.
# Run once from the repo root: bash scaffold.sh
# Safe to re-run — mkdir -p and touch never overwrite existing files.

set -euo pipefail

SERVICES=(
  player-service
  inventory-service
  combat-service
  world-service
  economy-service
  quest-service
  progression-service
  session-service
  npc-service
  world-clock-service
  npc-scheduler-service
  gm-agent-service
)

# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
for svc in "${SERVICES[@]}"; do
  base="services/$svc/app"

  # Core folders present in every service
  mkdir -p "$base/api"
  mkdir -p "$base/domain"
  mkdir -p "$base/events"
  mkdir -p "$base/repository"
  mkdir -p "services/$svc/tests/unit"
  mkdir -p "services/$svc/tests/integration"

  # Placeholder files so Git tracks the folders
  touch "$base/api/.gitkeep"
  touch "$base/domain/.gitkeep"
  touch "$base/events/.gitkeep"
  touch "$base/repository/.gitkeep"
  touch "services/$svc/tests/unit/.gitkeep"
  touch "services/$svc/tests/integration/.gitkeep"
done

# world-clock-service has no api/ or repository/ — remove and add clock.py placeholder
rm -rf services/world-clock-service/app/api
rm -rf services/world-clock-service/app/repository
touch services/world-clock-service/app/clock.py

# session-service has no repository/ (uses Redis directly)
rm -rf services/session-service/app/repository

# gm-agent-service has a different internal structure
rm -rf services/gm-agent-service/app/repository
mkdir -p services/gm-agent-service/app/agent/tools
touch services/gm-agent-service/app/agent/.gitkeep
touch services/gm-agent-service/app/agent/tools/.gitkeep

# ---------------------------------------------------------------------------
# Shared
# ---------------------------------------------------------------------------
mkdir -p shared/events
mkdir -p shared/messaging
mkdir -p shared/db
mkdir -p shared/content

touch shared/events/.gitkeep
touch shared/messaging/.gitkeep
touch shared/db/.gitkeep
touch shared/content/.gitkeep

# shared/__init__.py files so Python treats them as packages
touch shared/__init__.py
touch shared/events/__init__.py
touch shared/messaging/__init__.py
touch shared/db/__init__.py
touch shared/content/__init__.py

# ---------------------------------------------------------------------------
# Infrastructure
# ---------------------------------------------------------------------------
mkdir -p infrastructure/nginx

touch infrastructure/nginx/.gitkeep

# ---------------------------------------------------------------------------
# Content (licensed data — gitignored, only structure documented)
# ---------------------------------------------------------------------------
mkdir -p content/world
mkdir -p content/items
mkdir -p content/npcs
mkdir -p content/economy

# ---------------------------------------------------------------------------
# Docs
# ---------------------------------------------------------------------------
mkdir -p docs

touch docs/.gitkeep

echo ""
echo "Scaffold complete. Folder structure created."
echo ""
echo "Next steps:"
echo "  1. Copy .env.example to .env and fill in your values"
echo "  2. Populate content/ with your licensed YAML files (not tracked by Git)"
echo "  3. Run: docker compose up --build"