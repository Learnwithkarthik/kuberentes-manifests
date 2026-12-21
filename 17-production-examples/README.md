# 17 Production Examples

This folder has **6 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`frontend-deployment.yaml`](frontend-deployment.yaml) | `Deployment` | **LAB** |
| [`frontend-service.yaml`](frontend-service.yaml) | `Service` | **LAB** |
| [`frontend-pdb.yaml`](frontend-pdb.yaml) | `PodDisruptionBudget` | **LAB** |
| [`backend-deployment.yaml`](backend-deployment.yaml) | `Deployment` | **LAB** |
| [`backend-service.yaml`](backend-service.yaml) | `Service` | **LAB** |
| [`backend-networkpolicy.yaml`](backend-networkpolicy.yaml) | `NetworkPolicy` | **LAB** |

### `frontend-deployment.yaml` — Deployment

**What:** Production-oriented stateless frontend with replicas and probes.

**When to use:** Baseline resilience, resource management, rollout safety.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Security, requests/limits and startup/readiness/liveness probes create a useful production review template.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/frontend-deployment.yaml
kubectl get deployment portal-frontend -n k8s-lab
kubectl delete -f 17-production-examples/frontend-deployment.yaml
```

### `frontend-service.yaml` — Service

**What:** Stable in-cluster DNS for portal frontend.

**When to use:** Expose frontend internally to ingress or other services.

**Prerequisites:** frontend-deployment.yaml.

**Field-by-field highlight:** Service selector matches Pod labels.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/frontend-service.yaml
kubectl get service portal-frontend -n k8s-lab
kubectl delete -f 17-production-examples/frontend-service.yaml
```

### `frontend-pdb.yaml` — PodDisruptionBudget

**What:** PDB for portal frontend.

**When to use:** Allow one voluntary disruption while preserving one ready frontend replica.

**Prerequisites:** frontend-deployment.yaml.

**Field-by-field highlight:** A PDB is not a guarantee against involuntary outages.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/frontend-pdb.yaml
kubectl get poddisruptionbudget portal-frontend-pdb -n k8s-lab
kubectl delete -f 17-production-examples/frontend-pdb.yaml
```

### `backend-deployment.yaml` — Deployment

**What:** Example backend service that returns a greeting.

**When to use:** Practice frontend/backend tiers and service communication.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** This is a demo echo server, not an application API; replace with actual backend for production.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/backend-deployment.yaml
kubectl get deployment portal-backend -n k8s-lab
kubectl delete -f 17-production-examples/backend-deployment.yaml
```

### `backend-service.yaml` — Service

**What:** Service for internal backend endpoint.

**When to use:** Use portal-backend.k8s-lab.svc.cluster.local:8080 from frontend namespace.

**Prerequisites:** backend-deployment.yaml.

**Field-by-field highlight:** Kubernetes DNS resolves Service; nginx frontend demo has no proxy rules for the backend by default.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/backend-service.yaml
kubectl get service portal-backend -n k8s-lab
kubectl delete -f 17-production-examples/backend-service.yaml
```

### `backend-networkpolicy.yaml` — NetworkPolicy

**What:** Allow only frontend-tier Pods to contact backend-tier Pods.

**When to use:** Microsegmentation in production microservices.

**Prerequisites:** frontend-deployment.yaml; backend-deployment.yaml; CNI supporting NetworkPolicy.

**Field-by-field highlight:** NetworkPolicy port refers to container listening port 5678, not Service port 8080.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 17-production-examples/backend-networkpolicy.yaml
kubectl get networkpolicy backend-only-from-frontend -n k8s-lab
kubectl delete -f 17-production-examples/backend-networkpolicy.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
