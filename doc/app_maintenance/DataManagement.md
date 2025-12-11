# Data & Configuration Management

## Database Management

This application relies on **Supabase** (PostgreSQL) for all persistent data storage.

### Connection Information

The application connects via standard PostgreSQL protocols.

* **Host/Port**: Managed by Supabase (or see `DATABASE_URL` env var).
* **Superuser**: `postgres` (Only needed for major schema migrations).
* **App User**: `postgres` (or dedicated service role).

### Backup & Recovery

* **Backups**: Are managed automatically by the Supabase platform (for cloud) or must be configured via `pg_dump` jobs for local/docker instances.
* **Data Restoration**: Use `psql` or Supabase CLI to restore from SQL dumps.

## External Services

### Image Generation Provider (Replicate)

* **Account Required**: Yes, a valid Replicate account with billing enabled.
* **Credential Rotation**: The `REPLICATE_API_TOKEN` can be rotated in the Replicate dashboard.
* **Update Procedure**:
    1. Generate new token in Replicate dashboard.
    2. Update `REPLICATE_API_TOKEN` in `backend/.env` (or Docker secrets).
    3. Restart backend service.

## Configuration Secrets

The following environment variables contain sensitive information and must be protected:

| Variable | Description | Sensitivity |
| :--- | :--- | :--- |
| `SUPABASE_SERVICE_ROLE_KEY` | Bypasses Row Level Security. Full admin access. | **CRITICAL** |
| `REPLICATE_API_TOKEN` | Generates billing charges. | **HIGH** |
| `S3_SECRET_KEY` | Access to object storage/files. | **HIGH** |
| `SUPABASE_ANON_KEY` | Public key for client-side queries. | Low (Public) |

**Important**: Never commit values for Critical/High sensitivity variables to version control.
