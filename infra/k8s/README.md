Kubernetes deployment
=====================

This folder contains simple manifests and templates to deploy the backend into a Kubernetes cluster.

Files
- `namespace.yaml` - creates the `backend` namespace
- `backend-secret.template.yaml` - template for environment secrets (do NOT commit secrets)

Quick deploy (CI / local):

1. Ensure you have a kubeconfig with access to the target cluster.

2. Create namespace:

```bash
kubectl apply -f infra/k8s/namespace.yaml
```

3. Create secret from environment variables (example using local env):

```bash
kubectl create secret generic backend-env \
  --namespace backend \
  --from-literal=JWT_SECRET="$JWT_SECRET" \
  --from-literal=OPENAI_API_KEY="$OPENAI_API_KEY" \
  --from-literal=MONGO_URI="$MONGO_URI" \
  --dry-run=client -o yaml | kubectl apply -f -
```

4. Install Helm chart (example):

```bash
helm upgrade --install ai-english-tutor-backend infra/helm/backend \
  --namespace backend --create-namespace \
  --set image.repository=ghcr.io/OWNER/ai-english-tutor-backend \
  --set image.tag=latest
```

CI notes
- The GitHub Actions `deploy.yml` workflow writes the `KUBE_CONFIG` secret into `$HOME/.kube/config` and runs the same commands.
