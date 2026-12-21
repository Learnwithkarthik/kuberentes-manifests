# 11 High Availability

This folder has **2 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`poddisruptionbudget.yaml`](poddisruptionbudget.yaml) | `PodDisruptionBudget` | **LAB** |
| [`pod-graceful-termination.yaml`](pod-graceful-termination.yaml) | `Pod` | **LAB** |

### `poddisruptionbudget.yaml` — PodDisruptionBudget

**What:** PDB protects minimum available replicas during voluntary disruptions.

**When to use:** Drain/upgrade workers while preserving application availability.

**Prerequisites:** 02-workloads/deployment.yaml (2 replicas).

**Field-by-field highlight:** PDB influences voluntary evictions, not involuntary failures; 2 replicas and minAvailable 1 allows one eviction.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 11-high-availability/poddisruptionbudget.yaml
kubectl get poddisruptionbudget web-pdb -n k8s-lab
kubectl delete -f 11-high-availability/poddisruptionbudget.yaml
```

### `pod-graceful-termination.yaml` — Pod

**What:** Graceful shutdown timing and preStop hook.

**When to use:** Allow load balancers and clients time to stop using a Pod.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** preStop occurs during termination grace period; shutdown app correctly rather than always sleeping.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 11-high-availability/pod-graceful-termination.yaml
kubectl get pod graceful-shutdown-demo -n k8s-lab
kubectl delete -f 11-high-availability/pod-graceful-termination.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
