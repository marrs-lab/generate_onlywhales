# Ecoloop AI - Whale Image generation and Database

We provide a user friendly interface to generate new whale iages with fine tuned Lora models. We grow a scientific database of real and generated images of various whale species that can be used for image detection and further fine tuning models.

## Tech Stack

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

API available at [http://localhost:8000](http://localhost:8000)

### Environment Setup

Download the supabase CLI [Tutorial](https://supabase.com/docs/guides/local-development?queryGroups=package-manager&package-manager=brew#quickstart)

Create `.env` files in both frontend and backend with:

**Backend `.env`:**

```
# Supabase Configuration
SUPABASE_URL=http://127.0.0.1:54321
SUPABASE_ANON_KEY=your_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key

# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@127.0.0.1:54322/postgres

# S3 Storage Configuration (for file uploads)
S3_ACCESS_KEY=your_s3_access
S3_SECRET_KEY=your_s3_secret
S3_REGION=local
S3_ENDPOINT=http://127.0.0.1:54321/storage/v1/s3

# App Configuration
PROJECT_NAME=ecoLoop
DEBUG=True
ENVIRONMENT=development
```

## Project Structure

```
app_whales/
├── frontend/           # Next.js frontend application
│   ├── src/app/       # App router pages
│   ├── src/components/ # Reusable UI components
│   └── public/        # Static assets including species images
├── backend/           # FastAPI backend application
│   ├── app/          # Main application code
│   ├── tests/        # Test files
│   └── requirements.txt
└── docs/             # Documentation
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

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
uvicorn app.main:app --reload  # Start development server
pytest                         # Run tests
black .                        # Format code
pylint app/                    # Lint code
```

## License

This project is part of CompSci 408 coursework.
