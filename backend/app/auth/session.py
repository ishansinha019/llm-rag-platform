import uuid
from fastapi import Response

SESSIONS = {}

def create_session(user_id: str, response: Response):
    session_id = str(uuid.uuid4())
    SESSIONS[session_id] = user_id

    response.set_cookie(
        key="session",
        value=session_id,
        httponly=True,
        secure=False,     # true in production
        samesite="lax"
    )
