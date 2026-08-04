#!/bin/bash
echo "Building Gwalia Sweets for Vercel..."

# Install dependencies
pip install -r requirements.txt

# Make migrations
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Collect static files
python manage.py collectstatic --noinput

echo "Build complete."
