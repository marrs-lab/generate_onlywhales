# Backend Technical Design

## Overview

The backend is a **FastAPI** application designed to serve as the orchestration layer between the frontend client, the data store (Supabase), and external AI services (Replicate).

**Key Responsibilities:**

* Validating user requests (Pydantic).
* Managing state interactions (PostgreSQL).
* Proxying long-running jobs to AI providers.

## Design Decisions & Justifications

### Only REST, No GraphQL

**Decision**: We chose standard REST endpoints over GraphQL.
**Justification**: The data model is relatively flat (Whales, Images, Ratings) and does not require complex nested queries. REST provides simpler caching, predictable performance, and easier debugging for this scale of application.

### Repository Pattern

**Decision**: Database logic is isolated in `app/db/repositories/`.
**Justification**: This decouples the business logic (in `services/` or endpoints) from the specific database implementation. If we ever switch from Supabase/Postgres to another provider, we only need to update the repository layer, not the entire API logic.

### Pydantic Models

**Decision**: Extensive use of Pydantic for both request/response models and internal data schemas.
**Justification**: This ensures strong type safety at runtime

## Tech Stack Deep Dive

* **FastAPI**: Selected for its high performance (async support) and automatic documentation generation.
* **Supabase (Python Client)**: Chosen to accelerate development by providing a ready-to-use Auth and Database layer without needing to manage raw connection pools manually in the early stages. Also chose to abstract in a way that doesnt make us dependent on the supabase api.

## Project Structure (In-Code)

The codebase follows a "Feature-Group" structure within `api/endpoints`:

    ```bash
    backend/app/
    ├── api/
    │   └── v1/
    │       ├── endpoints/   # Grouped by resource (whales, ratings)
    │       └── schemas/     # Data shape definitions
    ├── core/                # Global configs (Settings, Logging)
    ├── db/                  # Data Access Layer (Repositories)
    └── services/            # Business Logic (Complex calculations)
    ```

**Note**: Main files contain header commenst explaining their specific purpose. Please refer to inline comments for function-level documentation.
