#!/bin/bash

# St. Joseph Province Website Deployment Script

echo "=================================="
echo "St. Joseph Province Deployment"
echo "=================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if we're in the right directory
if [ ! -d "stjoseph-backend" ] || [ ! -d "stjoseph-frontend" ]; then
    print_error "Please run this script from the project root directory"
    exit 1
fi

# Backend Deployment
print_status "Setting up Django Backend..."
cd stjoseph-backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    print_status "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
print_status "Installing Python dependencies..."
pip install -r requirements.txt

# Run migrations
print_status "Running database migrations..."
python manage.py migrate

# Collect static files
print_status "Collecting static files..."
python manage.py collectstatic --noinput

# Create superuser if needed
print_status "Creating superuser (if needed)..."
echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@stjosephprovince.org', 'admin123') if not User.objects.filter(username='admin').exists() else print('Superuser already exists')" | python manage.py shell

# Create sample data
print_status "Creating sample data..."
python create_sample_data.py

print_status "Backend setup complete!"

# Frontend Deployment
print_status "Setting up Vue.js Frontend..."
cd ../stjoseph-frontend

# Install dependencies
print_status "Installing Node.js dependencies..."
npm install

# Build for production
print_status "Building frontend for production..."
npm run build

print_status "Frontend build complete!"

# Summary
print_status "=================================="
print_status "Deployment Complete!"
print_status "=================================="
echo ""
echo "Backend: http://localhost:8000"
echo "  - API: http://localhost:8000/api/"
echo "  - Admin: http://localhost:8000/admin/"
echo ""
echo "Frontend: http://localhost:5173 (dev) or serve dist/ folder"
echo ""
echo "Default Admin Credentials:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
print_status "To start the backend server:"
echo "  cd stjoseph-backend && source venv/bin/activate && python manage.py runserver"
echo ""
print_status "To start the frontend dev server:"
echo "  cd stjoseph-frontend && npm run dev"
echo ""
