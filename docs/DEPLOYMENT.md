# Deployment Guide

This document describes how to run the AI English Tutor locally with Docker and deploy to production.

## Local with Docker Compose

1. Ensure Docker and Docker Compose are installed.
2. Create backend `.env` file at `backend/.env` with at minimum:

```
MONGO_URI=mongodb://mongo:27017
JWT_SECRET=replace_with_secure_secret
OPENAI_API_KEY=sk-...  # optional but required for LLM features
```


3. From repository root run (development):

```bash
docker compose up --build
```

This will build and start `mongo`, `backend` (Gunicorn + Uvicorn using `requirements-prod.txt`), and `frontend` (Next.js production server).

Note: The backend Dockerfile uses `requirements-prod.txt` for production builds. For local development inside the container you can install `requirements.txt` instead.

## Production considerations

- Use a managed MongoDB (Atlas) and set `MONGO_URI` accordingly.
- Use an HTTPS reverse proxy (NGINX, Traefik, or cloud load balancer) and obtain TLS certificates.
- Use an artifact registry for Docker images and CI/CD to build images on push.
- Secure secrets using your cloud provider's secret manager (do not store secrets in git).
- Configure TURN/STUN servers if your users are behind restrictive NATs for WebRTC.
- Enable logging, monitoring, and autoscaling for backend services.

## Running backend with systemd (example)

Create a systemd unit that runs the Docker container or uses native venv and gunicorn.

## OpenAI Realtime and ephemeral keys

- The backend endpoint `POST /api/realtime/session` mints ephemeral Realtime sessions by calling OpenAI with your server-side `OPENAI_API_KEY`. The frontend then uses the returned ephemeral client secret to connect directly to OpenAI Realtime endpoint.
- Ensure you keep the main `OPENAI_API_KEY` server-side and audit session creation calls.
