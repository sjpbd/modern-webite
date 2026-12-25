#!/usr/bin/env bash
set -euo pipefail

# One-command production deployment using Docker Compose v2
if ! command -v docker >/dev/null 2>&1; then
  echo "Error: docker is not installed." >&2
  exit 1
fi

if ! docker compose version >/dev/null 2>&1; then
  echo "Error: docker compose v2 is required." >&2
  exit 1
fi

ENV_FILE=".env.docker"

if [ ! -f "$ENV_FILE" ]; then
  echo "Creating $ENV_FILE from .env.docker.example with generated secrets..."
  cp .env.docker.example "$ENV_FILE"

  GEN_SECRET=$(openssl rand -hex 32)
  GEN_DB_PASS=$(openssl rand -hex 20)

  if [ "$(uname -s)" = "Darwin" ]; then
    sed -i '' "s/CHANGE_ME_TO_A_LONG_RANDOM_SECRET/${GEN_SECRET}/" "$ENV_FILE"
    sed -i '' "s/CHANGE_ME_TO_A_STRONG_PASSWORD/${GEN_DB_PASS}/" "$ENV_FILE"
  else
    sed -i "s/CHANGE_ME_TO_A_LONG_RANDOM_SECRET/${GEN_SECRET}/" "$ENV_FILE"
    sed -i "s/CHANGE_ME_TO_A_STRONG_PASSWORD/${GEN_DB_PASS}/" "$ENV_FILE"
  fi
fi

if grep -q "CHANGE_ME" "$ENV_FILE"; then
  echo "Error: Please replace placeholder CHANGE_ME values in $ENV_FILE before deploying." >&2
  exit 1
fi

echo "Building and starting production stack..."
docker compose --env-file "$ENV_FILE" up -d --build --remove-orphans

echo ""
echo "Deployment complete. Container status:"
docker compose --env-file "$ENV_FILE" ps
