# CloudPulse — Cloud Telemetry & Incident Engine

*CloudPulse* is a containerized cloud infrastructure monitoring and automated incident detection engine built with *Python (FastAPI)* and *Docker, featuring automated **CI/CD pipelines via GitHub Actions*.

## System Architecture
text
[ Cloud Nodes / Agents ] 
        │  (POST /api/v1/telemetry + X-API-Key)
        ▼
[ FastAPI Ingestion Engine ] ──► [ Automated Threshold Analyzer (CPU/RAM > 85%) ]
        │                                       │
        ▼                                       ▼
[ Live Telemetry Dashboard ]         [ Critical Incident Alerting ]


## Key Cloud Engineering Features
* *Containerized Deployment:* Packaged with a lightweight python:3.11-slim Docker image for portable cloud execution.
* *API Security:* Protected telemetry ingestion endpoints using Header-based X-API-Key authentication.
* *Automated CI/CD Pipeline:* Every push triggers *GitHub Actions* to run pytest unit tests and validate the Docker image build.
* *Interactive OpenAPI Docs:* Built-in Swagger UI available at /docs for real-time endpoint testing.
* *Health Monitoring:* Dedicated /health endpoint for cloud load balancers and uptime probes.

## Tech Stack
* *Backend:* Python 3.11, FastAPI, Uvicorn, Pydantic
* *DevOps & Cloud:* Docker, GitHub Actions (CI/CD), Render Cloud
* *Testing:* Pytest, HTTPX
