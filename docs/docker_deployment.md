# Docker deployment (local research prototype)

Run `python scripts/configure_docker_frontend.py` once from the repository root
before building. It changes only the API base declaration in both React files.
Local Vite development retains its original API URL. The Docker frontend build
sets `VITE_API_BASE_URL` to an empty string, so requests use the same origin via Nginx.

## CI without local Docker

Push the Docker configuration and frontend changes. The `Serendib Sense Docker CI`
workflow builds both images on Linux and checks frontend assets, API metadata,
research reports and invalid-input handling. No private model weights or dataset
are uploaded. The health endpoint confirms service availability, not model readiness.

## Run on a supported Docker host

Restore trusted model artifacts under `models/`, including `best_model.joblib`,
`optimized_model.joblib`, and the complete saved transformer directory `transformer/`.
The models directory is mounted read-only. Use compatible Python/model dependencies.

```sh
docker compose up --build -d --wait
python scripts/docker_smoke_test.py
```

Open http://127.0.0.1:8080. To test real predictions, use the dashboard with the
restored artifacts. The smoke tests do not verify trained model inference.

```sh
docker compose logs
docker compose down
```

The stack exposes only loopback port 8080. It is not a hardened public service;
public deployment requires authentication, TLS, rate limiting, monitoring and
resource limits. Docker image builds and Linux model compatibility must be verified.
