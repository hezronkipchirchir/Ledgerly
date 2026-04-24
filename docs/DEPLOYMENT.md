# Deployment

Planned deployment model:
- Frontend build served from static hosting
- Django backend hosted with Gunicorn
- Supabase-hosted PostgreSQL database
- Environment variables via platform secrets

Use separate environments for dev, staging, and production.
