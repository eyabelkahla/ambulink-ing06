# AmbuLink - Cloud-Native Ambulance Platform

## 1. Project Overview

AmbuLink is a prototype of a cloud-native platform designed to manage ambulance information.

The project uses:
- **FastAPI** for the REST API.
- **PostgreSQL** for persistent data storage.
- **Docker** and **Docker Compose** for containerization and deployment.

All data used in this prototype is fictitious.

## 2. Architecture

The application contains two main services:
- API: handles ambulance registration, listing and health checks.
- Database: stores ambulance records in PostgreSQL.

Docker Compose manages the services and their communication.

## 3. Project Structure

```text
ambulink-ing06/
├── api/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── database/
│   └── init.sql
├── docs/
│   └── deployment-plan.md
├── docker-compose.yml
├── .env.example
└── .gitignore
```

## 4. Run Locally

1. Clone the repository:

```bash
git clone https://github.com/eyabelkahla/ambulink-ing06.git
cd ambulink-ing06
```

2. Create a `.env` file using `.env.example` as a template and set a strong password.

3. Start the services:

```bash
docker compose up -d --build
```

4. Check service status:

```bash
docker compose ps
```

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |
| GET | `/db-health` | Database connectivity check |
| GET | `/ambulances` | List ambulances |
| POST | `/ambulances` | Register an ambulance |

Interactive API documentation:

http://localhost:8000/docs

## 6. Deployment Strategy

The proposed production deployment strategy covers:
- Separate development, staging and production environments.
- Horizontal API scaling behind a load balancer.
- PostgreSQL high availability and backups.
- Prometheus and Grafana monitoring.
- Security controls and recovery procedures.

See [Deployment Plan](docs/deployment-plan.md) for details.

## 7. Scope

This repository contains a functional local prototype and a proposed production architecture. Supporting more than 500 ambulances in production requires load testing and the deployment measures described in the deployment plan.
