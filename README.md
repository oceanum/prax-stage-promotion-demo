# PRAX Stage Promotion Demo

A minimal Python HTTP server used to demonstrate PRAX stage promotion workflows.

## About

This app serves a simple HTML page showing:
- Application version
- Current environment (dev, staging, prod)
- Request counter

It has three endpoints:
- `/` — HTML landing page
- `/healthz` — JSON health check
- `/version` — plaintext version string

## Branches

| Branch | Description |
|---|---|
| `main` | Base application with INFO-level logging |
| `feature/verbose-logging` | Adds DEBUG request logging to stdout |

## Tags

| Tag | Description |
|---|---|
| `v1.0.0` | Initial release (main branch) |
| `v1.1.0` | Second release (main branch, post-feature) |

## Building

```bash
docker build -t prax-stage-demo .
docker run -p 8080:8080 -e APP_VERSION=1.0.0 -e APP_ENV=dev prax-stage-demo
```

## PRAX Deployment

This repository is designed to be deployed via [PRAX](https://github.com/oceanum/prax) with
per-stage overlays that select different branches/tags for dev, staging, and prod.
