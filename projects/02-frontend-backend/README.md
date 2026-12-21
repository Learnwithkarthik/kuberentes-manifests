# Project 02 — Frontend, Backend and NetworkPolicy

**Goal:** Build two separate services, test in-cluster DNS, and limit network access to the backend.

## Steps (repo root)

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 17-production-examples/frontend-deployment.yaml
kubectl apply -f 17-production-examples/frontend-service.yaml
kubectl apply -f 17-production-examples/backend-deployment.yaml
kubectl apply -f 17-production-examples/backend-service.yaml
kubectl rollout status deploy/portal-frontend -n k8s-lab
kubectl rollout status deploy/portal-backend -n k8s-lab
kubectl exec -n k8s-lab deployment/portal-frontend -- wget -qO- http://portal-backend:8080
```

Expected output from the last command: `hello-from-backend`. The sample Nginx frontend serves its own static welcome page; it **does not** automatically proxy `/api` to the backend. For a real frontend app, add an Nginx reverse proxy or a backend-aware frontend.

## Optional network segmentation

```bash
kubectl apply -f 17-production-examples/backend-networkpolicy.yaml
kubectl get networkpolicy -n k8s-lab
kubectl exec -n k8s-lab deployment/portal-frontend -- wget -qO- http://portal-backend:8080
```

A compatible CNI must enforce NetworkPolicy for the restriction to work. Run a Pod lacking `tier: frontend` and test that its backend connection is blocked; the effect may be a connection timeout.

## Cleanup

```bash
kubectl delete -f 17-production-examples/backend-networkpolicy.yaml --ignore-not-found
kubectl delete -f 17-production-examples/backend-service.yaml
kubectl delete -f 17-production-examples/backend-deployment.yaml
kubectl delete -f 17-production-examples/frontend-service.yaml
kubectl delete -f 17-production-examples/frontend-deployment.yaml
```
