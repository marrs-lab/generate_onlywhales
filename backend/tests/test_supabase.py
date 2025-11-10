# from app.db.session import SupabaseSession, supabase_session

# from supabase import Client
#
#
# class TestSupabaseSession:
#
#     def test_session_initialization(self):
#         """Test SupabaseSession initialization"""
#         session = SupabaseSession()
#         assert session._url is not None
#         assert session._key is not None
#
#     def test_global_session_instance(self):
#         """Test global session instance exists"""
#         assert supabase_session is not None
#         assert isinstance(supabase_session, SupabaseSession)
#
#     def test_get_client(self):
#         """Test get_client method returns a Client instance"""
#         client = supabase_session.get_client()
#         assert client is not None
#         assert isinstance(client, Client)
#
