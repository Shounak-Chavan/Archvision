# Architecture Portfolio Backend

## Requirements

- Python 3.11+
- PostgreSQL database URL (Supabase works)

## Environment Variables

Create a `.env` file in the project root with:

```env
# Database Connection (Required)
DATABASE_URL=postgresql+asyncpg://USER:PASSWORD@HOST:5432/DB_NAME?ssl=require

# JWT Configuration (Required)
ACCESS_TOKEN_SECRET_KEY=your_super_secret_jwt_key_min_32_chars
ACCESS_TOKEN_EXPIRE_MINUTES=60
ALGORITHM=HS256

# Admin Account (Optional - has defaults below)
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=changeme123

# CORS Configuration (Optional for dev, Required for production)
CORS_ALLOWED_ORIGINS=["http://localhost:3000"]
FRONTEND_URL=http://localhost:3000

# Runtime Configuration (Optional - defaults shown)
LOG_LEVEL=INFO
ENVIRONMENT=development
```

### Environment Variable Details

| Variable | Required | Default | Purpose |
|----------|----------|---------|---------|
| `DATABASE_URL` | ✅ Yes | - | PostgreSQL connection string. Use `?ssl=require` for Supabase. |
| `ACCESS_TOKEN_SECRET_KEY` | ✅ Yes | - | Secret key for JWT signing. Use a long random string (32+ chars). |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | ❌ No | `60` | JWT token expiration time in minutes. |
| `ALGORITHM` | ❌ No | `HS256` | JWT algorithm (don't change unless you know what you're doing). |
| `ADMIN_EMAIL` | ❌ No | `admin@example.com` | Initial admin account email. |
| `ADMIN_PASSWORD` | ❌ No | `changeme123` | Initial admin account password (change in production!). |
| `CORS_ALLOWED_ORIGINS` | ❌ No | `[]` | List of allowed origins for CORS. Set to `["https://yoursite.vercel.app"]` in production. |
| `FRONTEND_URL` | ❌ No | `http://localhost:3000` | Frontend URL for redirect and CORS logic. |
| `LOG_LEVEL` | ❌ No | `INFO` | Logging level (DEBUG, INFO, WARNING, ERROR). |
| `ENVIRONMENT` | ❌ No | `development` | Environment identifier (development, staging, production). |

### Production Deployment (Render)

Set these in your Render environment variables dashboard:

```
DATABASE_URL=postgresql+asyncpg://user:password@db.xxxxx.supabase.co:5432/postgres?ssl=require
ACCESS_TOKEN_SECRET_KEY=<generate-random-32-char-string>
ADMIN_EMAIL=your-email@company.com
ADMIN_PASSWORD=<strong-password>
CORS_ALLOWED_ORIGINS=["https://your-site.vercel.app"]
FRONTEND_URL=https://your-site.vercel.app
ENVIRONMENT=production
LOG_LEVEL=INFO
```

## Install

```bash
pip install -r backend/requirements.txt
```

## Run

```bash
cd backend
uvicorn app.main:app --reload
```

API base path: `/api`

## Database Migrations

Run Alembic migrations:

```bash
alembic upgrade head
```

Generate new migration:

```bash
alembic revision --autogenerate -m "Description"
```
