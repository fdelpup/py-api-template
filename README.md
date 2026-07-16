# Python API Template

Minimal reusable REST API template built with FastAPI. It provides a single
`GET /ping` endpoint to verify that the application is running.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)

Python 3.14 and the project dependencies are managed by uv. Exact dependency
versions are recorded in `uv.lock`.

## Setup

```bash
uv sync
uv run pre-commit install --install-hooks
```

The second command installs a `commit-msg` hook that rejects commit messages
which do not follow [Conventional Commits](https://www.conventionalcommits.org/):

```text
type(optional-scope): description
```

For example: `feat: add users endpoint`.

## Run

```bash
./start-api
```

The command synchronizes dependencies and starts Uvicorn with automatic reload.

The API is available at `http://127.0.0.1:8000`. Interactive documentation is
available at `/docs` and `/redoc`.

## Ping

```bash
curl http://127.0.0.1:8000/ping
```

Response:

```json
{"message":"pong"}
```

## Test

```bash
uv run pytest
```

The example in `tests/test_ping.py` sends a request to the application and
checks the status code and response body.

## Structure

```text
app/
├── main.py
└── routes/
    └── ping.py
tests/
└── test_ping.py
```

`main.py` creates the application and registers routers. Endpoint definitions
live under `app/routes` so new domains can be added without growing the entry
point.

## Future additions

Docker, database integration, and an application configuration layer are
intentionally omitted. Add them when a project has concrete requirements for
them.
