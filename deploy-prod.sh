#!/usr/bin/env bash
set -euo pipefail

# One-command production deployment for /var/www/test (sjp.org.bd)
# Leaves all other sites and services on the server untouched.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/stjoseph-backend"
FRONTEND_DIR="$ROOT_DIR/stjoseph-frontend"
SERVICE_NAME="${SERVICE_NAME:-test-gunicorn.service}"
NGINX_CACHE_DIR="${NGINX_CACHE_DIR:-/var/cache/nginx/test}"

if [ ! -d "$BACKEND_DIR" ] || [ ! -d "$FRONTEND_DIR" ]; then
  echo "Error: Run this script from the repository root (/var/www/test)." >&2
  exit 1
fi

echo "==> [1/5] Pulling latest changes from origin/main..."
cd "$ROOT_DIR"
git pull --ff-only origin main

echo "==> [2/5] Updating Django backend..."
cd "$BACKEND_DIR"
if [ -f "venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  source venv/bin/activate
elif [ -f ".venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
fi
pip install -r requirements.txt -q
python manage.py migrate --noinput
python manage.py optimize_media
python manage.py collectstatic --noinput

echo "==> [3/5] Building Vue frontend..."
cd "$FRONTEND_DIR"
npm install --no-audit --no-fund
npm run build

echo "==> [4/5] Restarting $SERVICE_NAME & reloading Nginx..."
systemctl restart "$SERVICE_NAME"
if [ -d "$NGINX_CACHE_DIR" ]; then
  rm -rf "${NGINX_CACHE_DIR:?}/"*
fi
systemctl reload nginx

echo "==> [5/5] Verifying service status..."
systemctl is-active --quiet "$SERVICE_NAME" && echo "Service $SERVICE_NAME is active."
echo "Production deployment complete!"
