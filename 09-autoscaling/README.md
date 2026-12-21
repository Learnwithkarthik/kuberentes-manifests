# 09 Autoscaling

This folder has **3 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`hpa-cpu.yaml`](hpa-cpu.yaml) | `HorizontalPodAutoscaler` | **LAB** |
| [`vpa-optional.yaml`](vpa-optional.yaml) | `VerticalPodAutoscaler` | **OPTIONAL** |
| [`keda-scaledobject-optional.yaml`](keda-scaledobject-optional.yaml) | `ScaledObject` | **OPTIONAL** |

### `hpa-cpu.yaml` — HorizontalPodAutoscaler

**What:** HPA changes replica counts based on metrics.

**When to use:** Stateless apps needing CPU-based scaling.

**Prerequisites:** Metrics Server/working metrics pipeline; deployment.yaml with CPU requests.

**Field-by-field highlight:** scaleTargetRef points to Deployment; averageUtilization uses CPU requests as its baseline.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 09-autoscaling/hpa-cpu.yaml
kubectl get horizontalpodautoscaler web-hpa -n k8s-lab
kubectl delete -f 09-autoscaling/hpa-cpu.yaml
```

### `vpa-optional.yaml` — VerticalPodAutoscaler

**What:** VPA recommends or updates container resource requests.

**When to use:** Right-size CPU/memory; use Off mode to observe recommendations.

**Prerequisites:** Install VPA controller and CRDs; 02-workloads/deployment.yaml.

**Field-by-field highlight:** updateMode Off supplies recommendations without changing the Pods.

**Important:** Running HPA and VPA on same CPU metric with automatic VPA updates can cause conflicts.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 09-autoscaling/vpa-optional.yaml
kubectl get verticalpodautoscaler web-vpa -n k8s-lab
kubectl delete -f 09-autoscaling/vpa-optional.yaml
```

### `keda-scaledobject-optional.yaml` — ScaledObject

**What:** KEDA ScaledObject makes event/metric driven scaling possible.

**When to use:** Learn an ecosystem CRD for autoscaling queues and applications.

**Prerequisites:** KEDA controller + CRD; 02-workloads/deployment.yaml.

**Field-by-field highlight:** scaleTargetRef and triggers define scaling target and input metric.

**Important:** Do not deploy alongside hpa-cpu.yaml on the same Deployment; both would manage its replica count.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 09-autoscaling/keda-scaledobject-optional.yaml
kubectl get scaledobject web-keda-example -n k8s-lab
kubectl delete -f 09-autoscaling/keda-scaledobject-optional.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
