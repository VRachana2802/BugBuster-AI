import os

os.environ["DATABASE_URL"] = "sqlite:///./test_bugbuster.db"
os.environ["EXECUTION_BACKEND"] = "simulate"
os.environ["OPENAI_API_KEY"] = ""

import pytest
from fastapi.testclient import TestClient

from app.db.base import Base
from app.db.session import engine
from app.main import app


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    with TestClient(app) as c:  # lifespan creates tables
        yield c
    Base.metadata.drop_all(bind=engine)


def auth_headers(client):
    client.post("/api/v1/auth/register", json={"email": "qa@example.com", "password": "password123"})
    token = client.post("/api/v1/auth/login", json={"email": "qa@example.com", "password": "password123"}).json()
    return {"Authorization": f"Bearer {token['access_token']}"}


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_register_duplicate_and_bad_login(client):
    body = {"email": "a@b.com", "password": "password123"}
    assert client.post("/api/v1/auth/register", json=body).status_code == 201
    assert client.post("/api/v1/auth/register", json=body).status_code == 409
    assert client.post("/api/v1/auth/login", json={**body, "password": "wrongwrong"}).status_code == 401


def test_requires_auth(client):
    assert client.get("/api/v1/tests").status_code == 401


def test_generate_run_analyze_report(client):
    h = auth_headers(client)
    tc = client.post("/api/v1/tests/generate", headers=h,
                     json={"requirement": "User can log in with valid credentials",
                           "target_url": "https://example.com"}).json()
    assert "def test_" in tc["script"]
    assert len(client.get("/api/v1/tests", headers=h).json()) == 1

    ex = client.post("/api/v1/executions/run", headers=h, json={"test_case_id": tc["id"]})
    assert ex.status_code == 202
    done = client.get(f"/api/v1/executions/{ex.json()['id']}", headers=h).json()
    assert done["status"] == "passed"  # background task has run by now in TestClient

    summary = client.get("/api/v1/analytics/summary", headers=h).json()
    assert summary["total_executions"] == 1 and summary["pass_rate"] == 100.0

    rep = client.post("/api/v1/reports/generate", headers=h,
                      json={"execution_id": done["id"], "format": "allure"})
    assert rep.status_code == 200


def test_cannot_access_other_users_tests(client):
    h1 = auth_headers(client)
    tc = client.post("/api/v1/tests/generate", headers=h1, json={"requirement": "Check homepage loads"}).json()
    client.post("/api/v1/auth/register", json={"email": "other@example.com", "password": "password123"})
    t = client.post("/api/v1/auth/login", json={"email": "other@example.com", "password": "password123"}).json()
    h2 = {"Authorization": f"Bearer {t['access_token']}"}
    assert client.get(f"/api/v1/tests/{tc['id']}", headers=h2).status_code == 404
