#!/bin/bash

# Exit on error
set -e

echo "Installing dependencies..."
python -m pip install -r requirements.txt --break-system-packages

echo "Collecting static files..."
python manage.py collectstatic --noinput --clear

echo "Running makemigrations..."
python manage.py makemigrations

echo "Running migrate..."
python manage.py migrate

echo "Build complete."