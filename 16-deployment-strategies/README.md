# 16 Deployment Strategies

This folder has **6 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`bluegreen-blue-deployment.yaml`](bluegreen-blue-deployment.yaml) | `Deployment` | **LAB** |
| [`bluegreen-green-deployment.yaml`](bluegreen-green-deployment.yaml) | `Deployment` | **LAB** |
| [`bluegreen-service.yaml`](bluegreen-service.yaml) | `Service` | **LAB** |
| [`canary-stable-deployment.yaml`](canary-stable-deployment.yaml) | `Deployment` | **LAB** |
| [`canary-new-deployment.yaml`](canary-new-deployment.yaml) | `Deployment` | **LAB** |
| [`canary-service.yaml`](canary-service.yaml) | `Service` | **LAB** |

### `bluegreen-blue-deployment.yaml` — Deployment

**What:** Blue release Pods.

**When to use:** Maintain old live version during blue/green transition.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** version: blue separates old rollout from green Pods.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/bluegreen-blue-deployment.yaml
kubectl get deployment blue-app -n k8s-lab
kubectl delete -f 16-deployment-strategies/bluegreen-blue-deployment.yaml
```

### `bluegreen-green-deployment.yaml` — Deployment

**What:** Green candidate release Pods.

**When to use:** Validate new version before changing traffic.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Different image tag stands for new release; actual production releases should use immutable digests.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/bluegreen-green-deployment.yaml
kubectl get deployment green-app -n k8s-lab
kubectl delete -f 16-deployment-strategies/bluegreen-green-deployment.yaml
```

### `bluegreen-service.yaml` — Service

**What:** Service selects one blue/green version.

**When to use:** Cut over immediately by switching a Service selector.

**Prerequisites:** Apply blue and green deployments.

**Field-by-field highlight:** Patch version=green to switch; rollback to version=blue. Connections in flight are not guaranteed zero interruption.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/bluegreen-service.yaml
kubectl get service color-app -n k8s-lab
kubectl delete -f 16-deployment-strategies/bluegreen-service.yaml
```

### `canary-stable-deployment.yaml` — Deployment

**What:** Stable replicas for approximate canary split.

**When to use:** Demonstrate ratio-based Service endpoints.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Nine ready stable Pods plus one ready canary Pod means approximately a 90:10 endpoint share, not guaranteed request traffic split.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/canary-stable-deployment.yaml
kubectl get deployment canary-stable -n k8s-lab
kubectl delete -f 16-deployment-strategies/canary-stable-deployment.yaml
```

### `canary-new-deployment.yaml` — Deployment

**What:** One candidate Pod for canary release.

**When to use:** Roll out small test capacity alongside stable.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Label app=canary-app is shared, version distinguishes backend release.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/canary-new-deployment.yaml
kubectl get deployment canary-new -n k8s-lab
kubectl delete -f 16-deployment-strategies/canary-new-deployment.yaml
```

### `canary-service.yaml` — Service

**What:** Service directs traffic to stable and canary Pods.

**When to use:** Show approximate balancing by Pod count in kube-proxy/data-plane.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Kubernetes Service alone cannot guarantee per-request weights; use mesh/Gateway traffic weighting for true 90/10.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 16-deployment-strategies/canary-service.yaml
kubectl get service canary-service -n k8s-lab
kubectl delete -f 16-deployment-strategies/canary-service.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).

## Full hands-on walkthrough

[Blue/Green and Canary Lab](BLUEGREEN-CANARY-LAB.md)
