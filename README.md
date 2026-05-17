# Production CI/CD Platform

![GitLab CI](https://img.shields.io/badge/GitLab-CI/CD-FC6D26?logo=gitlab)
![Docker](https://img.shields.io/badge/Docker-29.4-2496ED?logo=docker)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql)

Production-grade CI/CD platform with Flask REST API, PostgreSQL, Docker, and GitLab CI/CD pipeline.

## Pipeline Stages

| Stage | Description |
|-------|-------------|
| lint | Flake8 code quality check |
| test | Pytest unit tests |
| build | Docker image build |
| security | Trivy vulnerability scan |
| push | Push versioned image to DockerHub |
| deploy | Branch-based environment deployment |
| healthcheck | Post-deployment validation |

## Branch Strategy

| Branch | Environment | Deployment |
|--------|-------------|------------|
| dev | Development | Automatic |
| staging | Staging | Automatic |
| main | Production | Manual approval |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| POST | /tasks | Create task |
| GET | /tasks/:id | Get task |
| PUT | /tasks/:id | Update task |
| DELETE | /tasks/:id | Delete task |

## Local Setup

Clone the repo, copy .env.example to .env, then run:

docker compose up --build -d

Test with: curl http://localhost/health

## Security

- Trivy scans for HIGH and CRITICAL vulnerabilities on every run
- Non-root user inside Docker container
- Secrets managed via GitLab CI/CD variables

## Tech Stack

GitLab CI/CD, Docker, Flask, PostgreSQL, Nginx, Trivy, Python, Gunicorn
