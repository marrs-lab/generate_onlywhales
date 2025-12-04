# Ecoloop AI - Whale Image Generation and Database

We provide a user-friendly interface to generate new whale images with fine-tuned models. We grow a scientific database of real and generated images of various whale species that can be used for image detection and further fine-tuning models.

## Versions

v0.4 - **Replicate Integration Complete**

-   ✅ Replicate API integration for image generation
-   ✅ Configurable model provider (Replicate or HuggingFace)
-   ✅ Enhanced error handling and logging
-   ✅ Environment configuration templates
-   ✅ Improved code structure and validation

v0.3 - **Prototype Complete**

-   Completed first version of database
-   Repository layer design pattern
-   Pydantic models for database
-   Service layer for fetching and uploading data
-   API for communication with frontend
-   Frontend redesign

## Tech Stack

### AI Model Providers

-   **Replicate** (default) - Primary image generation service
-   **HuggingFace** (optional) - Alternative provider with fine-tuned whale LoRA

## Quick Start

### Prerequisites

-   Node.js 18+
-   Python 3.8+
-   Docker & Docker Compose (for containerized deployment)
-   Supabase CLI ([Installation Guide](https://supabase.com/docs/guides/local-development))
-   **Replicate API Token** ([Get it here](https://replicate.com/account/api-tokens))

### Local Development Setup

1. **Clone and navigate to the project:**
```bash
cd GitLab_EcoLoopAI/app_whales
```

2. **Set up environment files:**
```bash
# Backend
cp backend/.env.example backend/.env
# Edit backend/.env and add your API tokens

# Frontend
cp frontend/.env.example frontend/.env
# Edit frontend/.env if needed (defaults to localhost:8000)
```

3. **Start Supabase (required for database):**
```bash
cd backend
supabase start
# Save the API URL and keys shown in the output
cd ..
```

4. **Install dependencies and run:**

**Option A: Local Development (Recommended for development)**
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Frontend (in a new terminal)
cd frontend
npm install
npm run dev
```

**Option B: Docker Compose**
```bash
# Create Docker env files first
cp backend/.env.docker.example backend/.env.docker
cp frontend/.env.docker.example frontend/.env.docker
# Edit the .env.docker files with your configuration

# Start all services
docker-compose up --build
```

5. **Access the application:**
-   Frontend: [http://localhost:3000](http://localhost:3000)
-   Backend API: [http://localhost:8000](http://localhost:8000)
-   API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Frontend

Link to the [Frontend Documentation](./docs/frontend.md)

-   **Next.js 15.5.4** - React framework with App Router
-   **TypeScript** - Type-safe development
-   **Tailwind CSS 4** - Modern styling

### Backend

Link to the [Backend Documentation](./docs/backend.md)

-   **FastAPI 0.119.1** - Python web framework
-   **Pydantic 2.12.3** - Data validation
-   **Uvicorn 0.38.0** - ASGI server
-   **Supabase 2.22.1** - Database and auth
-   **Replicate 1.0.7** - AI model hosting

### Database

Link to the [Database Documentation](./docs/database/database.md)

-   **PostgreSQL** (via Supabase)
-   User management with role-based access
-   Whale species data with flexible JSONB characteristics
-   Image storage and metadata
-   Rating and scoring of images

## Getting Started

### Prerequisites

-   Node.js 18+
-   Python 3.8+
-   PostgreSQL database (or Supabase account)

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Visit [http://localhost:3000](http://localhost:3000)

### Backend Setup

```bash
cd backend
sh initial_setup.sh
```

API available at [http://0.0.0.0:8000](http://0.0.0.0:8000)

## Configuration

### Required Environment Variables

#### Backend Configuration

The backend requires several environment variables. Use `.env.example` as a template:

```bash
cp backend/.env.example backend/.env
```

**Key Configuration Options:**

1. **Model Provider Selection:**
```bash
MODEL_PROVIDER=replicate  # or "huggingface"
```

2. **Replicate Configuration (default):**
```bash
REPLICATE_API_TOKEN=r8_xxxxxxxxxxxxx  # Get from https://replicate.com/account/api-tokens
```

3. **HuggingFace Configuration (optional):**
```bash
HF_TOKEN=hf_xxxxxxxxxxxxx  # Get from https://huggingface.co/settings/tokens
```

4. **Supabase (from `supabase start` output):**
```bash
SUPABASE_URL=http://127.0.0.1:54321
SUPABASE_ANON_KEY=eyJ...  # Copy from supabase start output
SUPABASE_SERVICE_ROLE_KEY=eyJ...  # Copy from supabase start output
```

5. **Database:**
```bash
DATABASE_URL=postgresql://postgres:postgres@127.0.0.1:54322/postgres
```

6. **S3 Storage (for Supabase storage):**
```bash
S3_ACCESS_KEY=your_key_from_supabase
S3_SECRET_KEY=your_secret_from_supabase
S3_REGION=local
S3_ENDPOINT=http://127.0.0.1:54321/storage/v1/s3
```

#### Frontend Configuration

The frontend only needs the API URL:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

### Getting Your API Tokens

1. **Replicate API Token (Required for image generation):**
   - Sign up at [https://replicate.com](https://replicate.com)
   - Go to [Account Settings > API Tokens](https://replicate.com/account/api-tokens)
   - Create a new token and copy it to `REPLICATE_API_TOKEN` in your `.env`

2. **Supabase Credentials (Required for database):**
   - Run `supabase start` in the backend directory
   - Copy the `API URL`, `anon key`, and `service_role key` from the output
   - Paste them into your `.env` file

3. **HuggingFace Token (Optional, only if using HuggingFace provider):**
   - Sign up at [https://huggingface.co](https://huggingface.co)
   - Go to [Settings > Access Tokens](https://huggingface.co/settings/tokens)
   - Create a token and copy it to `HF_TOKEN`

## Project Structure

```
app_whales/
├── frontend/           # Next.js frontend application
│   ├── src/app/       # App router pages
│   ├── src/components/ # Reusable UI components
├── backend/           # FastAPI backend application
│   ├── app/          # Main application code
│   ├── tests/        # Test files
│   └── requirements.txt
└── docs/             # Documentation
```

## Development Commands

**Frontend:**

```bash
npm run dev      # Start development server
npm run build    # Build for production
npm run lint     # Run ESLint
npm run format   # Format with Prettier
```

**Backend:**

```bash
python -m pytest               # Run tests
black .                        # Format code
pylint app/                    # Lint code
uvicorn                        # api
```
