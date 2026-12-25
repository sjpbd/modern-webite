# Deployment Guide to DigitalOcean (Ubuntu + PostgreSQL)

## Quick One-Line Production Deployment (Recommended: Docker Compose)

On any server with Docker & Docker Compose v2 installed:

```bash
./docker-deploy.sh
```

Or directly via Docker Compose (after copying `.env.docker.example` to `.env.docker` and setting secrets):

```bash
docker compose --env-file .env.docker up -d --build --remove-orphans
```

This starts **PostgreSQL 16**, **Redis 7**, **Django + Gunicorn**, and **Nginx** (serving the Vue 3 production bundle, `/static/`, `/media/`, and proxying `/api/` + `/admin/`) with healthchecks and persistent volumes. To create a Django admin user on first deploy:

```bash
docker compose --env-file .env.docker exec backend python manage.py createsuperuser
```

---

## Manual Setup (Ubuntu + PostgreSQL + Systemd)

This guide explains how to deploy the St. Joseph Province website on a DigitalOcean Ubuntu server using the provided configurations.

## Prerequisites
- DigitalOcean Droplet (Ubuntu 22.04+ recommended)
- Domain `sjp.org.bd` pointing to the Droplet's IP
- SSH access to the server

---

## 1. Server Preparation

Update the system and install necessary packages:
```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv nginx postgresql postgresql-contrib git curl nodejs npm
```

## 2. PostgreSQL Setup

1. Switch to the postgres user:
   ```bash
   sudo -u postgres psql
   ```
2. Create database and user:
   ```sql
   CREATE DATABASE stjoseph_db;
   CREATE USER sjp_user WITH PASSWORD 'your_secure_password';
   ALTER ROLE sjp_user SET client_encoding TO 'utf8';
   ALTER ROLE sjp_user SET default_transaction_isolation TO 'read committed';
   ALTER ROLE sjp_user SET timezone TO 'UTC';
   GRANT ALL PRIVILEGES ON DATABASE stjoseph_db TO sjp_user;
   \q
   ```

## 3. Project Setup

1. Create a directory for the project:
   ```bash
   sudo mkdir -p /var/www/stjoseph
   sudo chown $USER:$USER /var/www/stjoseph
   cd /var/www/stjoseph
   ```
2. Clone your repository:
   ```bash
   git clone <your-repo-url> .
   ```
3. Setup Backend Environment:
   ```bash
   cd stjoseph-backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
4. Create `.env` file in `stjoseph-backend/` based on `.env.example`:
   ```bash
   cp .env.example .env
   nano .env
   ```
   *Set `DEBUG=False`, `SECRET_KEY`, `DATABASE_URL`, and `ALLOWED_HOSTS`.*
   *DATABASE_URL format:* `postgres://sjp_user:your_secure_password@localhost:5432/stjoseph_db`

5. Initialize Database & Static files:
   ```bash
   python manage.py migrate
   python manage.py collectstatic
   python manage.py createsuperuser
   ```

## 4. Frontend Build

1. Setup Node.js environment:
   ```bash
   cd ../stjoseph-frontend
   npm install
   ```
2. Build for production:
   ```bash
   npm run build
   ```
   *Make sure `stjoseph-frontend/.env.production` has `VITE_API_URL=https://sjp.org.bd/api`*

## 5. Service Configuration

### Gunicorn (Backend Daemon)
1. Copy service files from your `deployment/` directory:
   ```bash
   sudo cp ../deployment/stjoseph.socket /etc/systemd/system/
   sudo cp ../deployment/stjoseph.service /etc/systemd/system/
   ```
2. Start and enable Gunicorn:
   ```bash
   sudo systemctl start stjoseph.socket
   sudo systemctl enable stjoseph.socket
   sudo systemctl daemon-reload
   sudo systemctl restart stjoseph.service
   ```

### Nginx (Web Server)
1. Copy Nginx config:
   ```bash
   sudo cp ../deployment/nginx.conf /etc/nginx/sites-available/stjoseph
   sudo ln -s /etc/nginx/sites-available/stjoseph /etc/nginx/sites-enabled
   ```
2. Test Nginx and restart:
   ```bash
   sudo nginx -t
   sudo systemctl restart nginx
   ```

## 6. SSL Configuration (HTTPS)

1. Install Certbot:
   ```bash
   sudo apt install certbot python3-certbot-nginx -y
   ```
2. Obtain SSL Certificate:
   ```bash
   sudo certbot --nginx -d sjp.org.bd -d www.sjp.org.bd
   ```

## 7. Final Touches
- Ensure `www-data` has access to the `/var/www/stjoseph` directory:
  ```bash
  sudo chown -R www-data:www-data /var/www/stjoseph/stjoseph-backend/media
  sudo chmod -R 755 /var/www/stjoseph/stjoseph-backend/media
  ```

Your website should now be live at `https://sjp.org.bd`!
