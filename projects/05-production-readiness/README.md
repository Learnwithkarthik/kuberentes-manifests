# Project 05 — Production readiness walkthrough

**Goal:** Combine replicas, readiness, resource requests, security, voluntary-disruption resilience and autoscaling.

## Phase 1 — Baseline

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 17-production-examples/frontend-deployment.yaml
kubectl apply -f 17-production-examples/frontend-service.yaml
kubectl apply -f 17-production-examples/frontend-pdb.yaml
kubectl rollout status deploy/portal-frontend -n k8s-lab
kubectl describe pdb portal-frontend-pdb -n k8s-lab
kubectl get pods -n k8s-lab --show-labels
```

Discuss: availability during voluntary disruptions, startup/readiness/liveness health checks, requests/limits, container user and capabilities, securityContext, topology spread, Pod anti-affinity and backing Service endpoints.

## Phase 2 — HPA (separate `web-deployment` example)

```bash
kubectl apply -f 02-workloads/deployment.yaml
kubectl apply -f 09-autoscaling/hpa-cpu.yaml
kubectl get hpa web-hpa -n k8s-lab -w
```

The HPA targets `web-deployment`, not `portal-frontend`. It requires working CPU metrics, and scaling may not happen under no load. `kubectl top pods -n k8s-lab` checks Metrics Server.

## Phase 3 — Controlled network isolation

Add the backend Deployment and Service and apply `17-production-examples/backend-networkpolicy.yaml` only after checking CNI enforcement and required traffic paths. NetworkPolicy is additive and can break workloads when mis-scoped.

## Phase 4 — Production checklist

- Container images pinned by digest, vulnerability-scanned and signed where possible.
- Secrets delivered from a managed secret system, not committed to Git.
- Workload Identity / least-privilege Kubernetes RBAC applied.
- Readiness and startup probes reflect actual dependencies, not just open ports.
- CPU/memory requests are based on measurements; HPA and capacity planning tested.
- PDB works with at least two available replicas, plus multi-node/multi-zone placement.
- Backup/restore plan is demonstrated for databases; not only PVC existence.
- Pod logs, application metrics, alerts and network tracing are accessible.
- Release rollback, canary control and security scans are part of CI/CD.

## Cleanup

```bash
kubectl delete -f 09-autoscaling/hpa-cpu.yaml --ignore-not-found
kubectl delete -f 02-workloads/deployment.yaml --ignore-not-found
kubectl delete -f 17-production-examples/frontend-pdb.yaml --ignore-not-found
kubectl delete -f 17-production-examples/frontend-service.yaml --ignore-not-found
kubectl delete -f 17-production-examples/frontend-deployment.yaml --ignore-not-found
```
