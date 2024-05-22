#!/bin/sh
set -e

#echo "Collecting static files"
#python src/manage.py collectstatic --noinput

echo "Running app with gunicorn"

gunicorn --pythonpath src --log-level debug --env DJANGO_SETTINGS_MODULE="core.settings.prod" --user api --bind 0.0.0.0:8000  core.wsgi

exec "$@"
