# Dependency Manifest

## Overview

This document lists the primary open-source libraries and tools used in the **Ecoloop AI** application.

*Note: For a precise, machine-readable list of all transitive dependencies and exact versions, please refer to `frontend/package.json` for the web layer and `backend/requirements.txt` for the API layer.*

## Backend (Python)

| Library | Version Ref* | License | Purpose |
| :--- | :--- | :--- | :--- |
| **FastAPI** | `0.119.1` | MIT | Primary web framework for the API. |
| **Uvicorn** | `0.38.0` | BSD-3-Clause | ASGI web server implementation. |
| **Pydantic** | `2.12.3` | MIT | Data validation and settings management. |
| **Supabase** | `2.24.0` | MIT | Client library for Supabase database/auth integration. |
| **Replicate** | `1.0.7` | Apache 2.0 | Client for communicating with Replicate AI API. |
| **Transformers** | `4.57.1` | Apache 2.0 | HuggingFace models (if using local inference). |
| **Torch** | `2.9.1` | BSD-3-Clause | PyTorch machine learning framework. |
| **Python-Dotenv** | `1.1.0` | BSD | Loading environment variables from .env files. |

*\*Versions listed are major/minor targets at time of writing. See `backend/requirements.txt` for exact lock versions.*

## Frontend (Node.js/React)

| Library | Version Ref* | License | Purpose |
| :--- | :--- | :--- | :--- |
| **Next.js** | `15.5.4` | MIT | React framework for server-side rendering and routing. |
| **React** | `19.1.0` | MIT | UI component library. |
| **Tailwind CSS** | `4.x` | MIT | Utility-first CSS framework. |
| **Framer Motion** | `12.x` | MIT | Animation library (if used). |
| **@huggingface/inference** | `4.11.0` | MIT | Client for HuggingFace Inference API. |

*\*See `frontend/package.json` for the complete dependency tree.*

## Licenses Links

* [MIT License Definition](https://opensource.org/licenses/MIT)
* [Apache 2.0 License Definition](https://opensource.org/licenses/Apache-2.0)
* [BSD 3-Clause Definition](https://opensource.org/licenses/BSD-3-Clause)
