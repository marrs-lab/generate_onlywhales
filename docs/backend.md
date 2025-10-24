# Backend Documentation

## Overview

The backend is a FastAPI application that provides:

-   RESTful API for whale images
-   image generation
-   User management and authentication
-   Integration with Supabase database
-   Image storage with S3 compatibility

## Tech Stack

-   **FastAPI 0.119.1** - Modern Python web framework
-   **Uvicorn 0.38.0** - ASGI server for production
-   **Pydantic 2.12.3** - Data validation and settings
-   **Supabase 2.22.1** - Database client
-   **Replicate 1.0.7** - AI model integration
-   **Pytest 8.4.2** - Testing framework

## Setup

### Quick Start

```bash
cd backend
sh initial_setup.sh
```

After the inital setup for troubleshooting

```bash
sh setup.sh
```

Although these scripts need refinement

### Manual Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=.
```

### Environment Configuration

Create a `.env` file in the backend directory:

You obtain the values by using the supabase CLI and local development with their container

[Tutorial](https://supabase.com/docs/guides/local-development?queryGroups=package-manager&package-manager=brew#quickstart)

```env
# App Settings
PROJECT_NAME=ecoLoop
DEBUG=true
ENVIRONMENT=development

# Database
DATABASE_URL=local_database_url

# Supabase
SUPABASE_URL=local_supabase_url
SUPABASE_ANON_KEY=your_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key

# S3 Storage
S3_ACCESS_KEY=your_access_key
S3_SECRET_KEY=your_secret_key
S3_REGION=local
S3_ENDPOINT=local_s3_endpoint

# API Settings
API_V1_PREFIX=/api/v1

# CORS
ALLOWED_ORIGINS=["http://localhost:3000"]
```

## Running the Application

### Development

```bash
supabase start
#...
supabase stop
```

### Production

To be implemented

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Base configuration
│   ├── dependencies.py      # Dependency injection
│   │
│   ├── api/                 # API layer
│   │   └── v1/
│   │       ├── router.py    # API router
│   │       ├── endpoints/   # API endpoints
│   │       └── schemas/     # Pydantic models
│   │
│   ├── core/                # Core functionality
│   │   └── settings.py      # Application settings
│   │
│   ├── db/                  # Database layer
│   │   ├── base.py          # Database base classes
│   │   ├── session.py       # Database session management
│   │   └── repositories/    # Data access layer
│   │
│   ├── models/              # Domain models
│   │   └── whale.py         # Whale species models
│   │
│   └── utils/               # Utility functions
│
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
└── pytest.ini               # Pytest configuration
```

## Database Integration

### Supabase Configuration

The app uses Supabase for:

-   PostgreSQL database hosting
-   Real-time subscriptions
-   Authentication

### Session Management

Database sessions are handled through:

```python
from app.db.session import supabase

# Example usage
result = supabase.table('whale_species').select('*').execute()
```

## Testing

### Running Tests

```bash
# Run all tests
python -m pytest
```

see pytest docs for more options

## Formatting

```bash
# Format code with Black
black app/ tests/

# Lint with Pylint
pylint app/
```
