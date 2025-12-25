# Installation & Maintenance Guide

## Deployment Environment Requirements

### General Requirements

- **Operating System**: Linux (Ubuntu 20.04+ recommended), macOS, or Windows 10+ (WSL2)
- **Network**: Outbound access to:
  - Supabase Cloud (HTTPS)
  - Replicate API (HTTPS)
  - Docker Hub (for container images)

### Option 1: Docker Deployment (Recommended for Production)

This method ensures the most consistent environment.

**Prerequisites:**

- Docker Engine
- Docker Compose

**Installation Steps:**

1. **Clone Source Code:**
    Ensure you have the latest stable release tagged in git.
2. **Configuration:**
    See README
3. **Launch:**
    Run `docker-compose up --build`
4. **Verification:**
    Check logs: `docker-compose logs -f`
    Frontend should be accessible at port 3000.
    Backend health check at port 8000.

### Option 2: Local Deployment

Best for environments where containerization is not available.

**Prerequisites:**

- **Node.js**: Version 18 LTS
- **Python**: Version 3.8 to 3.11
- **PostgreSQL**: Version 14+ (if not using Supabase cloud)

**Installation Steps:**

1. **Backend Setup:**
    - Navigate to `backend/`
    - Create venv: `python -m venv .venv`
    - Activate: `source .venv/bin/activate`
    - Install libs: `pip install -r requirements.txt`
    - Run: `uvicorn app.main:app --host 0.0.0.0 --port 8000`

2. **Frontend Setup:**
    - Navigate to `frontend/`
    - Install: `npm install`
    - Build: `npm run build`
    - Start: `npm start`
