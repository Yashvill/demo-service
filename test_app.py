"""
Tests for demo-service.
These are the tests that CI will run against the auto-generated fix.
A fix is only valid if these pass.
"""
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# ── /billing/charge ──────────────────────────────────────────────────────────

def test_charge_with_discount_code(client):
    resp = client.post("/billing/charge", json={"amount_cents": 2000, "discount_code": "SAVE5"})
    assert resp.status_code == 200
    assert resp.json["charged_cents"] == 1500


def test_charge_without_discount_code(client):
    """This test catches Bug #1 — must not raise KeyError."""
    resp = client.post("/billing/charge", json={"amount_cents": 2000})
    assert resp.status_code == 200
    assert resp.json["charged_cents"] == 2000


def test_charge_unknown_discount_code(client):
    resp = client.post("/billing/charge", json={"amount_cents": 1000, "discount_code": "BOGUS"})
    assert resp.status_code == 200
    assert resp.json["charged_cents"] == 1000


def test_charge_no_body(client):
    resp = client.post("/billing/charge", json={})
    assert resp.status_code == 200


# ── /users ────────────────────────────────────────────────────────────────────

def test_get_known_user(client):
    resp = client.get("/users/1")
    assert resp.status_code == 200
    assert resp.json["name"] == "Alice"


def test_get_unknown_user(client):
    """This test catches Bug #2 — must not raise TypeError/500."""
    resp = client.get("/users/999")
    assert resp.status_code == 404


# ── /health ───────────────────────────────────────────────────────────────────

def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
