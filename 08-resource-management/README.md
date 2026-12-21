# 08 Resource Management

This folder has **5 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`resourcequota.yaml`](resourcequota.yaml) | `ResourceQuota` | **ADMIN** |
| [`limitrange.yaml`](limitrange.yaml) | `LimitRange` | **ADMIN** |
| [`pod-requests-limits.yaml`](pod-requests-limits.yaml) | `Pod` | **LAB** |
| [`pod-qos-guaranteed.yaml`](pod-qos-guaranteed.yaml) | `Pod` | **LAB** |
| [`pod-qos-besteffort.yaml`](pod-qos-besteffort.yaml) | `Pod` | **LAB** |

### `resourcequota.yaml` — ResourceQuota

**What:** ResourceQuota caps namespace aggregate consumption.

**When to use:** Multi-team clusters and tenant resource allocation.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Quota is enforced by API admission and may block subsequent examples lacking requests/limits.

**Important:** Once resource quota enforces compute requests/limits, Pods without these may be rejected.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 08-resource-management/resourcequota.yaml
kubectl apply -f 08-resource-management/resourcequota.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `limitrange.yaml` — LimitRange

**What:** LimitRange defaults and bounds individual container resources.

**When to use:** Prevent unbounded resources and supply defaults.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** default / defaultRequest apply to new containers, max/min constrain allowable requests and limits.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 08-resource-management/limitrange.yaml
kubectl apply -f 08-resource-management/limitrange.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-requests-limits.yaml` — Pod

**What:** CPU/memory requests and limits on a container.

**When to use:** Understand scheduler resource reservations and cgroup limits.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** CPU requests: scheduling shares; CPU limits: throttling; memory limits can cause OOMKill.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 08-resource-management/pod-requests-limits.yaml
kubectl get pod resource-demo -n k8s-lab
kubectl delete -f 08-resource-management/pod-requests-limits.yaml
```

### `pod-qos-guaranteed.yaml` — Pod

**What:** Pod with Guaranteed QoS class.

**When to use:** Understand eviction priority and exact CPU/memory resource guarantees.

**Prerequisites:** Enough allocatable CPU and memory.

**Field-by-field highlight:** Guaranteed requires every container CPU/memory requests and limits set, and equal, for each resource.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 08-resource-management/pod-qos-guaranteed.yaml
kubectl get pod qos-guaranteed-demo -n k8s-lab
kubectl delete -f 08-resource-management/pod-qos-guaranteed.yaml
```

### `pod-qos-besteffort.yaml` — Pod

**What:** Pod with BestEffort QoS (no CPU/memory requests or limits).

**When to use:** Demonstrate QoS classification under resource pressure.

**Prerequisites:** Namespace without enforcing default requests/limits or compute quota.

**Field-by-field highlight:** After creating, check kubectl get pod qos-besteffort-demo -n k8s-lab -o jsonpath={.status.qosClass}.

**Important:** LimitRange defaulting can turn this into Burstable; resource quotas can reject it.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 08-resource-management/pod-qos-besteffort.yaml
kubectl get pod qos-besteffort-demo -n k8s-lab
kubectl delete -f 08-resource-management/pod-qos-besteffort.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
