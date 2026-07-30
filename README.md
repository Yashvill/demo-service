# demo-service

Intentionally buggy Flask service used as the target for the
[self-healing-prod](https://github.com/Yashvill/self-healing-prod) hackathon demo.

## Seeded bugs

| Bug | Endpoint | Error |
|-----|----------|-------|
| #1 | `POST /billing/charge` | `KeyError: 'discount_code'` when field is absent |
| #2 | `GET /users/<id>` | `TypeError: 'NoneType'` when user doesn't exist |

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

## Trigger the bugs

```bash
# Bug #1
curl -X POST localhost:5001/billing/charge \
  -H 'Content-Type: application/json' \
  -d '{"amount_cents": 2000}'

# Bug #2
curl localhost:5001/users/999
```

## CI

GitHub Actions runs `pytest test_app.py` on every push. The self-healing agent's
fix is only valid if these tests pass.
