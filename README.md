# SRE Take-Home HTTP Service

A small FastAPI service intended to run locally with Docker Compose. It uses no cloud services.

## Prerequisites

- Docker Engine or Docker Desktop with the Compose plugin
- Python 3.10 or newer and pip (only needed to run pytest on the host)

## Start the service

From this folder, build and start the service with one command:

```sh
docker compose up --build
```

The API listens on `http://localhost:8000`. Stop it with `Ctrl+C`; to start it in the background, add `-d` and stop it later with `docker compose down`.

## Endpoints

- `GET /health` returns HTTP 200 and `{"status":"ok"}` when the application can serve requests.
- `GET /` returns the service name, a short description, and the `/docs` path.
- `GET /docs` shows FastAPI's local interactive API documentation.

For example, with curl:

```sh
curl -i http://localhost:8000/health
curl -i http://localhost:8000/
```

## Run tests

Create and activate a virtual environment, then install the development dependencies and run pytest:

```sh
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The tests use FastAPI's in-process test client, so they do not need Docker or a running server.

## Runtime behavior

The image runs Uvicorn as the unprivileged `app` user (UID 10001), bound to `0.0.0.0:8000` so the published container port is reachable. Compose enables Docker's small init process to manage the application process inside the container. Docker checks `/health` every 10 seconds, allows 5 seconds for startup, uses a 2-second request timeout, and marks the container unhealthy after 3 consecutive failed checks. The healthcheck uses only Python's standard-library `urllib`.

Compose uses `restart: unless-stopped`: it restarts the container when its main process exits, unless you explicitly stop it. An unhealthy status is reported by Docker but does not, by itself, cause a restart.

## Troubleshooting

- **Port 8000 is already in use:** stop the other process or change the host side of `ports` in `compose.yaml` (for example, `8001:8000`) and open the matching host port.
- **Build cannot download packages:** check that Docker can reach the Python package index, then retry `docker compose build`.
- **Container is unhealthy:** inspect `docker compose ps` and `docker compose logs api`; confirm the app starts and `/health` returns HTTP 200.
- **Container keeps restarting:** inspect `docker compose logs --tail=100 api` for an application startup error. A persistent crash will cause repeated restarts under the configured policy.
- **Stop and remove the Compose container/network:** run `docker compose down`.
