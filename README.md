# Ecoloop AI - Whale Image Generation and Database

## Project Purpose

We provide a user-friendly way to create new images of whales using advanced computer programs. We are building a scientific collection of both real and computer-generated whale images. This collection helps scientists and researchers improve systems that can automatically detect whales in the wild.

## Versions

v0.4 - Replicate Integration Complete

- Replicate integration for creating images
- Choice between different AI services (Replicate or HuggingFace)
- Better error checking and recording
- Easy-to-use setup files
- Improved code organization

v0.3 - Prototype Complete

- First version of the database
- Structured way to handle data
- Rules for how data is saved
- System to fetch and save information
- Connection between the visual part and the system logic
- rigorous design update

## Dependencies

This project relies on several key pieces of software to work

### For the Backend

- **FastAPI**: The main framework that runs the logic of the application.
- **Python**: The programming language used for the heavy lifting and data processing.
- **Supabase**: A service that handles our database and user accounts securely.

### For the Frontend

- **Next.js**: The tool used to build the website you see and interact with.
- **TypeScript**: A version of JavaScript that helps prevent errors in the code.
- **Tailwind CSS**: A tool for styling the website to make it look good.

### For the Image Generation

- **Replicate**: A service that runs the powerful AI models to generate images.
- **HuggingFace** (Optional): Another service that can be used for specific whale models.

## Deployment Overview

1. **Local Development (Standard)**: You install each part (Python, Node.js) on your own computer and run them one by one. This is best if you are a developer who wants to change the code.

2. **Docker (Containerized)**: This uses a tool called Docker to package everything up so you just have to press one button to start it. This is often easier if you just want to run the app without changing much.

## Quick Start

### Prerequisites

Before you start, you need these installed on your computer:

- Node.js (Version 18 or higher)
- Python (Version 3.8 or higher)
- Docker (Optional, only for the Containerized method)
- Supabase CLI (For connecting to the database)
- A Replicate API Token (To pay for and use the image generator)

### Local Development Setup

1. **Get to the project code:**

    ```bash
    cd app_whales
    ```

2. **Set up the configuration files:**

   Backend:

   ```bash
   cd backend
   cp .env.test .env
   # Modify .env to use actual values
   ```

   Frontend:

   ```.env
   NEXT_PUBLIC_API_URL=http://localhost:8000/api
   API_URL=http://backend:8000/api
   ```

3. **Start the Database:**

    ```bash
    cd backend
    supabase start
    # Copy the URL and keys provided in the output for .env
    cd ..
    ```

4. **Install and Run:**

    **Option A: Local Development (Best for editing code)**

    ```bash
    # Terminal 1: Start the Backend
    cd backend
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

    # Terminal 2: Start the Frontend
    cd frontend
    npm install
    npm run dev
    ```

    **Option B: Docker (Easier to just run)**

    ```bash
    # Start everything
    docker-compose up --build
    ```

5. **Open the App:**
    - Website: <http://localhost:3000>
    - System API: <http://localhost:8000>

## Detailed Documentation

### Frontend

Read the [Frontend Documentation](./doc/technical_docs/frontend.md) to learn about the website part.

### Backend

Read the [Backend Documentation](./doc/technical_docs/backend.md) to learn about the system logic.

### Database

Read the [Database Documentation](./doc/technical_docs/database/database.md) to learn about how data is stored.

## Configuration Details

### Backend Settings

The backend needs a few passwords and links to work.

- **MODEL_PROVIDER**: Choose "replicate" or "huggingface".
- **REPLICATE_API_TOKEN**: Your key from the Replicate website.
- **SUPABASE_URL** and **KEYS**: Your connection details for the database.

### Frontend Settings

The frontend just needs to know where to find the backend.

- **NEXT_PUBLIC_API_URL**: usually <http://localhost:8000/api>

## Project Folders

- **frontend/**: All the code for the website.
- **backend/**: All the code for the logic and data.
- **docs/**: More help files and guides.

## Common Development Commands

**Frontend (Website):**

- `npm run dev`: Start the site
- `npm run build`: Prepare the site for the public
- `npm run lint`: Check the code for lint errors

**Backend (Logic):**

- `./run_tests.sh`: Run automatic backend tests
