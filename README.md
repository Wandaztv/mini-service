# Mini Service — Write-up

## Objective
Build a small web app with persistence, containerize it, provide IaC, a CI/CD pipeline, monitoring, and security considerations.

## Process & Design
1. **App**: I used **FastAPI** for a compact, async-capable web framework. Postgres stores submissions. The app exposes a simple HTML UI and a `/metrics` endpoint for Prometheus.
2. **Containerization**: The app has a Dockerfile; `docker-compose.yml` orchestrates app, Postgres, Prometheus, and Grafana for easy local testing.
3. **CI/CD**: GitHub Actions runs tests (pytest), lints (flake8), builds and pushes the app image to GHCR, and optionally deploys to a target server via SSH and `docker-compose`.
4. **IaC**: Terraform sample provisions an AWS EC2 instance and installs Docker + Docker Compose using `user_data`. This is enough to host the `docker-compose` stack in a simple infra-as-code manner.
5. **Monitoring & Logging**: Prometheus scrapes `/metrics`, Grafana can visualize the metrics. Docker logs are persisted to the host via volumes.

## Findings & What was tricky
- Making DB connectivity robust between CI test job and app requires starting Postgres as a service in the workflow; health checks help ensure readiness.
- Terraform requires valid AMI IDs and AWS credentials — this is left as user-configured variables for safety.
- CI CD deploying to remote machines via SSH is straightforward but requires managing secrets (private keys) and target host access.

## Learnings / Next steps (if more time)
- Add migrations (Alembic) and a proper DB migrations flow in CI.
- Harden containers (non-root, smaller base image like python:3.11-slim is used but could shrink more).
- Add authentication and rate-limiting for production.
- Add E2E tests and run UI smoke tests in the pipeline.

## Security & Compliance Considerations
1. **Container hardening**: run as non-root user, use minimal base images, scan images for vulnerabilities (Trivy/Clair).
2. **Secrets management**: do not store DB passwords in code — use secrets manager (AWS Secrets Manager, Vault, or GitHub Secrets for pipeline) and environment variables managed securely.
3. **Network segmentation**: restrict DB access to the app only via firewall rules (security groups on AWS), avoid exposing DB port publicly.
4. **RBAC & least privilege**: apply least privilege to cloud credentials and CI tokens; use scoped tokens and short-lived credentials.
5. **Compliance**: consider GDPR if storing personal data. Log retention and encryption at rest (EBS, Postgres data) and in transit (TLS) are important.
