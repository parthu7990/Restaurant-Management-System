"""
WSGI config for gwalia_sweets project.

It exposes the WSGI callable as a module-level variable named ``application``.

Optimized for Vercel serverless deployment:
- Automatically applies database migrations on cold start (uses external DB).
- Static files are served by WhiteNoise (collected during build).
"""
import os
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gwalia_sweets.settings')

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()

# ── Serverless cold-start: apply pending migrations ──
# Vercel's runtime filesystem is read-only, so `collectstatic` MUST run during
# the build (see vercel.json / README). Migrations update the external database,
# so applying them lazily here is safe and idempotent.
def _run_migrations():
    from django.core.management import call_command
    try:
        call_command('migrate', '--noinput', verbosity=0)
    except Exception as exc:  # noqa: BLE001
        sys.stderr.write(f'[gwalia] Migration skipped during cold start: {exc}\n')

if os.environ.get('AUTO_MIGRATE', 'True').lower() in ('true', '1', 'yes'):
    if os.environ.get('VERCEL') or os.environ.get('DATABASE_URL'):
        _run_migrations()
