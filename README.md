# Simple Flask API

This is a minimal Flask API with two endpoints:

- `GET /health` – returns `{"status": "ok"}`
- `GET /` – returns `Hello World`

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

The server will start on port 5000.

## Running with Docker

```bash
docker build -t flask-api .
docker run -p 5000:5000 flask-api
```

## Tests

```bash
pip install pytest
pytest
```
