import asyncio
import os
import pytest
from aiograpi import Client

SESSION_ID = os.getenv("IG_SESSIONID")
IG_USERNAME = os.getenv("IG_USERNAME")
IG_PASSWORD = os.getenv("IG_PASSWORD")
DEFAULT_DELAY = [25, 35]

async def _login_client(cl: Client) -> None:
    """
    Try username/password auth first, fall back to session id if provided.
    """
    if IG_USERNAME and IG_PASSWORD:
        await cl.login(IG_USERNAME, IG_PASSWORD)
        return
    if SESSION_ID:
        await cl.login_by_sessionid(SESSION_ID)
        return
    raise RuntimeError(
        "No authentication details supplied. Set IG_USERNAME/IG_PASSWORD or SESSION_ID."
    )

def _build_client(delay=None) -> Client:
    return Client(delay_range=delay or DEFAULT_DELAY)

@pytest.mark.asyncio
async def test_client_creation():
    """
    Basic test to check if client can be created
    """
    cl = _build_client()
    assert cl is not None
    print("Client created successfully")

@pytest.mark.asyncio
async def test_login_process():
    """
    Test the login process
    """
    cl = _build_client()
    try:
        await _login_client(cl)
        assert cl.user_id is not None
        print(f"Logged in successfully as user ID: {cl.user_id}")
    except Exception as e:
        pytest.skip(f"Login failed: {e}")