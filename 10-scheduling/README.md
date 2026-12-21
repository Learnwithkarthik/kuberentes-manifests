# 10 Scheduling

This folder has **10 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`pod-nodeselector.yaml`](pod-nodeselector.yaml) | `Pod` | **LAB** |
| [`pod-node-affinity.yaml`](pod-node-affinity.yaml) | `Pod` | **LAB** |
| [`pod-tolerations.yaml`](pod-tolerations.yaml) | `Pod` | **LAB** |
| [`pod-affinity.yaml`](pod-affinity.yaml) | `Pod` | **LAB** |
| [`pod-anti-affinity.yaml`](pod-anti-affinity.yaml) | `Pod` | **LAB** |
| [`deployment-topology-spread.yaml`](deployment-topology-spread.yaml) | `Deployment` | **LAB** |
| [`priorityclass.yaml`](priorityclass.yaml) | `PriorityClass` | **ADMIN** |
| [`pod-priorityclass.yaml`](pod-priorityclass.yaml) | `Pod` | **LAB** |
| [`runtimeclass-reference.yaml`](runtimeclass-reference.yaml) | `RuntimeClass` | **REFERENCE** |
| [`pod-nodename-reference.yaml`](pod-nodename-reference.yaml) | `Pod` | **REFERENCE** |

### `pod-nodeselector.yaml` — Pod

**What:** nodeSelector requires matching node labels.

**When to use:** Keep workloads on a designated node pool.

**Prerequisites:** A real Node labeled workload=training.

**Field-by-field highlight:** nodeSelector is a required scheduling match; otherwise Pod stays Pending.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-nodeselector.yaml
kubectl get pod node-selector-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-nodeselector.yaml
```

### `pod-node-affinity.yaml` — Pod

**What:** Node affinity expresses preferred/required Node placement.

**When to use:** Prefer a training pool but allow fallback.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** preferred permits fallback; requiredDuringScheduling would block unmatched Nodes.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-node-affinity.yaml
kubectl get pod node-affinity-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-node-affinity.yaml
```

### `pod-tolerations.yaml` — Pod

**What:** Tolerations allow Pods onto Nodes with corresponding taints.

**When to use:** Dedicated or restricted worker pools.

**Prerequisites:** Node tainted dedicated=training:NoSchedule.

**Field-by-field highlight:** Effect NoSchedule rejects unmatched Pods but does not evict existing Pods.

**Important:** Tolerations do NOT force placement on tainted nodes; combine with nodeSelector/affinity.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-tolerations.yaml
kubectl get pod taint-toleration-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-tolerations.yaml
```

### `pod-affinity.yaml` — Pod

**What:** Pod affinity tries to place Pods near matching Pods.

**When to use:** Co-locate cache and apps for lower latency.

**Prerequisites:** 02-workloads/deployment.yaml for nginx-app Pods.

**Field-by-field highlight:** topologyKey hostname means a Node; preferred is a soft constraint.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-affinity.yaml
kubectl get pod pod-affinity-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-affinity.yaml
```

### `pod-anti-affinity.yaml` — Pod

**What:** Anti-affinity separates Pods from specified neighbors.

**When to use:** Reduce correlated failure of replicas.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** preferred softens spreading when clusters lack enough Nodes.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-anti-affinity.yaml
kubectl get pod pod-antiaffinity-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-anti-affinity.yaml
```

### `deployment-topology-spread.yaml` — Deployment

**What:** Spread replicas across nodes/topology zones.

**When to use:** High availability without strict anti-affinity.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** maxSkew and topologyKey guide placement; ScheduleAnyway is soft spreading.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/deployment-topology-spread.yaml
kubectl get deployment topology-spread-demo -n k8s-lab
kubectl delete -f 10-scheduling/deployment-topology-spread.yaml
```

### `priorityclass.yaml` — PriorityClass

**What:** PriorityClass sets relative importance for scheduler.

**When to use:** Prioritize critical work or mark low-priority batch work.

**Prerequisites:** Permission to create cluster-scoped PriorityClasses.

**Field-by-field highlight:** Higher value is scheduled first; preemptionPolicy Never avoids preempting lower-priority Pods.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 10-scheduling/priorityclass.yaml
kubectl apply -f 10-scheduling/priorityclass.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-priorityclass.yaml` — Pod

**What:** Reference a PriorityClass in a Pod.

**When to use:** Verify scheduling priority behavior.

**Prerequisites:** priorityclass.yaml applied by an admin.

**Field-by-field highlight:** priorityClassName must name an existing PriorityClass.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 10-scheduling/pod-priorityclass.yaml
kubectl get pod priority-demo -n k8s-lab
kubectl delete -f 10-scheduling/pod-priorityclass.yaml
```

### `runtimeclass-reference.yaml` — RuntimeClass

**What:** RuntimeClass selects a container runtime handler.

**When to use:** Sandboxed runtimes such as gVisor/Kata where nodes support them.

**Prerequisites:** Configured and available runtime handler on nodes.

**Field-by-field highlight:** handler must match a configured CRI runtime handler on Nodes.

**Important:** Creating RuntimeClass alone does NOT install the runtime.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `pod-nodename-reference.yaml` — Pod

**What:** nodeName binds directly to a Node, bypassing normal scheduler placement.

**When to use:** Learn manual scheduling/CKA edge cases.

**Prerequisites:** Actual Node name and capacity.

**Field-by-field highlight:** spec.nodeName is not nodeSelector; use only for intentional manual assignment.

**Important:** Direct nodeName bypasses scheduler checks; prefer scheduler constraints for normal apps.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
