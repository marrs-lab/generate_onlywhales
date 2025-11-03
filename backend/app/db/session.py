import os
from supabase import create_client, Client
from app.core.settings import settings


class SupabaseSession:
    def __init__(self):
        self._url = settings.supabase_url
        self._key = settings.supabase_service_role_key
        self.client: Client = create_client(self._url, self._key)

    def get_client(self) -> Client:
        return self.client


supabase_session = SupabaseSession()
supabase = supabase_session.get_client()

# consider storage service here? idk
