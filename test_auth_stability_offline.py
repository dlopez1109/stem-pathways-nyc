"""Guards against the bugs that signed students out and crashed the server.

Run: python3 -m pytest -q test_auth_stability_offline.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = (ROOT / "app.py").read_text(encoding="utf-8")
ASGI = (ROOT / "asgi_app.py").read_text(encoding="utf-8")
PERSIST = (ROOT / "auth_persist.py").read_text(encoding="utf-8")


def _function_source(source, name):
    start = source.index(f"def {name}(")
    end = source.find("\ndef ", start + 1)
    return source[start:end if end != -1 else len(source)]


def test_auth_clients_never_start_background_refresh_timers():
    # A background timer per throwaway client used up refresh tokens (sign-outs)
    # and kept clients alive for an hour (memory on Render).
    body = _function_source(APP, "create_supabase_auth_client")
    assert body.count("auto_refresh_token=False") == 2


def test_session_check_does_not_start_a_session_in_a_throwaway_client():
    body = _function_source(APP, "restore_email_auth_user")
    assert "client.auth.get_user(access_token)" in body
    assert "client.auth.set_session(" not in body
    assert "client.auth.refresh_session(refresh_token)" in body


def test_refresh_uses_newest_tokens_and_only_ends_dead_logins():
    body = _function_source(APP, "restore_email_auth_user")
    assert "auth_persist.load_server_session(session_id)" in body
    assert "_auth_error_is_definitive(refresh_error)" in body
    # A failed save of new tokens must not sign the student out.
    assert 'raise RuntimeError("server session token update failed")' not in body


def test_sign_out_only_ends_this_device():
    body = _function_source(APP, "sign_out_current_user")
    assert '{"scope": "local"}' in body


def test_cookie_routes_do_not_block_the_server():
    assert "async def persist_session" not in ASGI
    assert "async def clear_session" not in ASGI
    assert "def persist_session(request: Request):" in ASGI


def test_cookie_routes_reuse_one_database_client():
    assert "_env_client_cache" in PERSIST
    assert "auto_refresh_token=False" in PERSIST
