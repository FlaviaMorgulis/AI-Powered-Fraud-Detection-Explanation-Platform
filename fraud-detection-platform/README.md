# AI-Powered Fraud Detection & Explanation Platform

Professional portfolio-ready MVP simulating a fintech fraud detection system.

Features

- REST API (Flask) with `/health`, `/transactions`, `/predict`
- ML pipeline (Scikit-learn) for training and inference
- Rule-based explainability with OpenAI-compatible structure
- Simple dashboard UI (HTML/CSS/JS)
- Dockerized and AWS-ready architecture

Quick start (local)

1. Create virtualenv and install:

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Train the model (writes `ml/models/model.pkl`):

```bash
python ml/training/train_model.py
```

3. Run the Flask app:

```bash
export FLASK_APP=app
export FLASK_ENV=development
python -m flask run
```

Or with Docker Compose:

```bash
docker-compose up --build
```

Docker-based training, seeding and tests (recommended on Windows)

Build the images once:

```bash
docker compose build
```

Train the model inside a container (writes `ml/models/model.pkl`):

```bash
docker compose run --rm trainer
```

Seed the database from sample CSV:

```bash
docker compose run --rm seeder
```

Run the test suite inside the container:

```bash
docker compose run --rm tester
```

These commands avoid Windows build-tool issues by using Linux wheels inside the container.

API examples

POST /predict
Request JSON: `{"transaction_id":"TXN001","step":10,"type":"PAYMENT","amount":1250.0,"nameOrig":"C123","nameDest":"M456"}`
Response example:

```
{
  "transaction_id": "TXN001",
  "fraud_probability": 0.91,
  "prediction": "Fraud",
  "explanation":"This transaction was flagged because the amount was unusually high..."
}
```

See `docs/architecture.md` for architecture notes and deployment suggestions.
