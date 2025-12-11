# System Architecture

## High-Level Overview

The system follows a classic **3-Tier Architecture**:

1. **Presentation Tier** (Frontend): Next.js Application.
2. **Application Tier** (Backend): FastAPI Service.
3. **Data Tier**: PostgreSQL (Supabase) and S3 Storage.

## Data Flow Diagram (Conceptual)

```mermaid
graph TD
    User[End User] -->|HTTP/Browser| Frontend[Next.js Frontend]
    
    Frontend -->|REST API| Backend[FastAPI Backend]
    
    subgraph "External Services"
        Backend -->|Generate Request| Replicate[Replicate AI API]
        Replicate -->|Image URL| Backend
    end
    
    subgraph "Persistence Layer (Supabase)"
        Backend -->|SQL Read/Write| DB[(PostgreSQL DB)]
        Backend -->|File Upload| Storage[S3 Compatible Storage]
    end
```

## System Components

### 1. The Client (Next.js)

* **Role**: Renders UI, handles user interactions, manages auth tokens.
* **Connectivity**: talks *mostly* to our Backend. For some real-time features, it may subscribe directly to Supabase headers.

### 2. The API Gateway (FastAPI)

* **Role**: "The Brain". It enforces business rules (e.g., "User can only rate 5 times per minute").
* **Security**: Validates incoming data. Doesnt trust the client.
* **Orchestration**: It knows *how* to talk to Replicate. The frontend just says "Make a Whale"; the backend handles the complex API keys and webhook callbacks from Replicate and persistance.

### 3. The Database (PostgreSQL)

* **Schema**:
  * `whales`: Definitions of species.
  * `generated_images`: Links image URL (Storage) to metadata (Prompts).
  * `ratings`: Links Users to Images with a score.
* **Security**: Row Level Security (RLS) is enabled to provide a last line of defense, though the API handles most logic.
