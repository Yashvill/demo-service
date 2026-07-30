"""
demo-service — intentionally buggy billing + user service.

This is the TARGET repository that self-healing-prod monitors and fixes.
It contains two seeded bugs for the hackathon demo.

Bug #1 — POST /billing/charge
  body["discount_code"] raises KeyError when field is absent.
  Trigger: curl -X POST localhost:5001/billing/charge \
             -H 'Content-Type: application/json' \
             -d '{"amount_cents": 2000}'

Bug #2 — GET /users/<id>
  user["name"] raises TypeError when user is None (unknown id).
  Trigger: curl localhost:5001/users/999
"""
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {
    "1": {"name": "Alice", "email": "alice@example.com"},
    "2": {"name": "Bob",   "email": "bob@example.com"},
}


@app.post("/billing/charge")
def charge():
    body = request.get_json() or {}
    # Fixed: use .get() with default empty string for optional field
    discount_code = body.get("discount_code", "")
    amount_cents = body.get("amount_cents", 0)
    discount = 500 if discount_code == "SAVE5" else 0
    return jsonify({"charged_cents": max(0, amount_cents - discount)})


@app.get("/users/<user_id>")
def get_user(user_id: str):
    user = USERS.get(user_id)
    # BUG #2: raises TypeError when user_id doesn't exist (user is None)
    return jsonify({"id": user_id, "name": user["name"], "email": user["email"]})


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(port=5001, debug=True)
