# 02 Workloads

This folder has **8 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`replicaset.yaml`](replicaset.yaml) | `ReplicaSet` | **LAB** |
| [`deployment.yaml`](deployment.yaml) | `Deployment` | **LAB** |
| [`deployment-recreate.yaml`](deployment-recreate.yaml) | `Deployment` | **LAB** |
| [`statefulset.yaml`](statefulset.yaml) | `StatefulSet` | **LAB** |
| [`daemonset.yaml`](daemonset.yaml) | `DaemonSet` | **LAB** |
| [`job.yaml`](job.yaml) | `Job` | **LAB** |
| [`cronjob.yaml`](cronjob.yaml) | `CronJob` | **LAB** |
| [`replicationcontroller-legacy.yaml`](replicationcontroller-legacy.yaml) | `ReplicationController` | **LEGACY** |

### `replicaset.yaml` — ReplicaSet

**What:** ReplicaSet maintains a fixed Pod replica count.

**When to use:** Understand the controller beneath a Deployment.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** spec.selector must match spec.template.metadata.labels.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/replicaset.yaml
kubectl get replicaset web-replicaset -n k8s-lab
kubectl delete -f 02-workloads/replicaset.yaml
```

### `deployment.yaml` — Deployment

**What:** Deployment manages rolling updates, scaling, and Pod replacement.

**When to use:** Run stateless production applications.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** selector/template labels must match; strategy defines rolling update behavior; readinessProbe gates Service traffic.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/deployment.yaml
kubectl get deployment web-deployment -n k8s-lab
kubectl delete -f 02-workloads/deployment.yaml
```

### `deployment-recreate.yaml` — Deployment

**What:** Deployment strategy that terminates old Pods before replacements.

**When to use:** Applications that cannot run two versions simultaneously; downtime is possible.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** strategy.type: Recreate allows a gap in availability.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/deployment-recreate.yaml
kubectl get deployment recreate-demo -n k8s-lab
kubectl delete -f 02-workloads/deployment-recreate.yaml
```

### `statefulset.yaml` — StatefulSet

**What:** StatefulSet provides stable Pod IDs and per-Pod volume claims.

**When to use:** Databases, clusters, or apps needing identity and persistent disks.

**Prerequisites:** Headless Service `web-headless`; default StorageClass that provisions volumes.

**Field-by-field highlight:** serviceName points to Headless Service; volumeClaimTemplates makes a PVC per Pod; Pod names end in -0, -1.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/statefulset.yaml
kubectl get statefulset web-stateful -n k8s-lab
kubectl delete -f 02-workloads/statefulset.yaml
```

### `daemonset.yaml` — DaemonSet

**What:** DaemonSet runs one eligible Pod on each node.

**When to use:** Log collectors, monitoring agents, node networking components.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** A DaemonSet follows eligible Nodes; control-plane taints can prevent scheduling.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/daemonset.yaml
kubectl get daemonset node-logger-demo -n k8s-lab
kubectl delete -f 02-workloads/daemonset.yaml
```

### `job.yaml` — Job

**What:** Job creates Pods to finish a task once.

**When to use:** Data processing, migrations, scheduled one-off tasks.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** restartPolicy Never or OnFailure; backoffLimit retries failed work; TTL cleans up finished Job.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/job.yaml
kubectl get job pi-job -n k8s-lab
kubectl delete -f 02-workloads/job.yaml
```

### `cronjob.yaml` — CronJob

**What:** CronJob creates Jobs on a schedule.

**When to use:** Periodic reporting, cleanup, backups (with suitable storage).

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** schedule follows cron syntax; concurrencyPolicy Forbid prevents overlapping runs.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 02-workloads/cronjob.yaml
kubectl get cronjob clock-cronjob -n k8s-lab
kubectl delete -f 02-workloads/cronjob.yaml
```

### `replicationcontroller-legacy.yaml` — ReplicationController

**What:** Historical replica controller predating ReplicaSets.

**When to use:** Only to recognize/maintain legacy manifests.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Use apps/v1 Deployment for new stateless applications.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
