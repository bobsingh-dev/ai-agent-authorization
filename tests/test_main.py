import asyncio
from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.agent import fetch_document
from app.security import USERS

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup(monkeypatch):
    monkeypatch.setenv("ALICE_TOKEN", "test-alice")
    monkeypatch.setenv("BOB_TOKEN", "test-bob")
    monkeypatch.setenv("GUEST_TOKEN", "test-guest")

    monkeypatch.setattr(
        "app.main.run_agent",
        AsyncMock(return_value="Document summary"),
    )


def test_health():
    assert client.get("/health").status_code == 200


def test_authorized_access():
    response = client.post(
        "/agent/tenant-a",
        headers={"Authorization": "Bearer test-alice"},
    )

    assert response.status_code == 200
    assert response.json()["user"] == "alice"


def test_missing_credentials():
    response = client.post("/agent/tenant-a")

    assert response.status_code == 401


def test_invalid_credentials():
    response = client.post(
        "/agent/tenant-a",
        headers={"Authorization": "Bearer invalid"},
    )

    assert response.status_code == 401


def test_cross_tenant_access():
    response = client.post(
        "/agent/tenant-b",
        headers={"Authorization": "Bearer test-alice"},
    )

    assert response.status_code == 403


def test_missing_permission():
    response = client.post(
        "/agent/tenant-a",
        headers={"Authorization": "Bearer test-guest"},
    )

    assert response.status_code == 403


def test_mcp_document():
    result = asyncio.run(
        fetch_document(USERS["ALICE_TOKEN"])
    )

    assert result == "Tenant A's sample project report."
