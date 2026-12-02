import os
import secrets
import logging
from dataclasses import dataclass

from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

load_dotenv()

bearer = HTTPBearer(auto_error=False)
logger = logging.getLogger("uvicorn.error")


@dataclass(frozen=True)
class User:
    user_id: str
    tenant_id: str
    scopes: frozenset[str]


USERS = {
    "ALICE_TOKEN": User(
        "alice", "tenant-a", frozenset({"documents:read"})
    ),
    "BOB_TOKEN": User(
        "bob", "tenant-b", frozenset({"documents:read"})
    ),
    "GUEST_TOKEN": User(
        "guest", "tenant-a", frozenset()
    ),
}


def authenticate(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> User:

    if credentials:
        for env_name, user in USERS.items():
            token = os.getenv(env_name)

            if token and secrets.compare_digest(
                credentials.credentials.encode(),
                token.encode(),
            ):
                return user

    raise HTTPException(
        status_code=401,
        detail="Invalid or missing credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def authorize(user: User, tenant_id: str) -> None:

    allowed = (
        user.tenant_id == tenant_id
        and "documents:read" in user.scopes
    )

    logger.info(
        "user=%s tenant=%s action=documents:read allowed=%s",
        user.user_id,
        tenant_id,
        allowed,
    )

    if not allowed:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )
