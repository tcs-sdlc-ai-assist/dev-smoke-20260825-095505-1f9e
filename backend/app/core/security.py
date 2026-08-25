"""Resolve trusted local request identities."""

from typing import Annotated

from fastapi import Header

from app.core.config import get_settings


async def get_current_user_id(
    x_user_id: Annotated[str | None, Header()] = None,
    authorization: Annotated[str | None, Header()] = None,
) -> str:
    """Resolve the request identity from local or bearer credentials.

    Args:
        x_user_id: Explicit development identity supplied by a trusted BFF.
        authorization: Optional bearer identity for local JWT-compatible flows.

    Returns:
        A non-empty user identifier, defaulting to the configured demo user.
    """
    if x_user_id and x_user_id.strip():
        return x_user_id.strip()
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization[7:].strip()
        if token:
            return token
    return get_settings().default_user_id
