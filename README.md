# FastAPI ML Prediction API

A simple and scalable Machine Learning API built with FastAPI.  
It provides prediction, health check, and metrics endpoints with automatic API documentation.

---

## Features

- FastAPI REST API
- ML prediction endpoint
- Health monitoring
- Metrics tracking
- Swagger & OpenAPI documentation

---

## Installation

```bash
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn app:app --reload
```

API will start at:

```bash
http://127.0.0.1:8000
```

---

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home endpoint |
| GET | `/health` | Health check |
| POST | `/predict` | Get model prediction |
| GET | `/metrics` | Prediction metrics |

---

## Example Request

```json
{
  "features": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
               0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
}
```

---

## API Docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

---

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
