Monitoring & Sentry
===================

This directory contains guidance for installing Prometheus/Grafana and configuring Sentry for error reporting.

Prometheus / Grafana (recommended via Helm)
-------------------------------------------

1. Add Helm repos:

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update
```

2. Install kube-prometheus-stack (Prometheus + Alertmanager + Grafana):

```bash
helm install monitoring prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace
```

3. Port-forward Grafana to access UI (local):

```bash
kubectl port-forward svc/monitoring-grafana -n monitoring 3000:80
```

Sentry (errors)
----------------

- Use a managed Sentry account or self-host Sentry.
- Set `SENTRY_DSN` in the backend Helm values or as a Kubernetes secret called `backend-env`.

To expose `SENTRY_DSN` via Helm values when deploying the backend chart, set:

```yaml
sentry:
  dsn: "https://<public_key>@sentry.io/<project_id>"
```

Then deploy the chart; the backend will read `SENTRY_DSN` from environment and initialize error reporting.
