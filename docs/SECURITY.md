# Security

Baseline controls:
- Environment-based secrets
- JWT authentication
- Role-based authorization
- Request validation and error handling
- Audit trail for critical actions
- Secure deployment defaults (HTTPS in production)

Supabase key handling:
- Do not expose `SUPABASE_SERVICE_ROLE_KEY` to frontend code or Vite variables.
- Frontend may use only public values (for example `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`) when needed.
