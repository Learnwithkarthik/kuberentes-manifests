# 01 Namespace And Pods

This folder has **10 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`namespace.yaml`](namespace.yaml) | `Namespace` | **LAB** |
| [`pod-basic.yaml`](pod-basic.yaml) | `Pod` | **LAB** |
| [`pod-multicontainer.yaml`](pod-multicontainer.yaml) | `Pod` | **LAB** |
| [`pod-init-container.yaml`](pod-init-container.yaml) | `Pod` | **LAB** |
| [`pod-native-sidecar.yaml`](pod-native-sidecar.yaml) | `Pod` | **LAB** |
| [`pod-probes.yaml`](pod-probes.yaml) | `Pod` | **LAB** |
| [`pod-security-context.yaml`](pod-security-context.yaml) | `Pod` | **LAB** |
| [`node-reference.yaml`](node-reference.yaml) | `Node` | **REFERENCE** |
| [`namespace-podsecurity-restricted.yaml`](namespace-podsecurity-restricted.yaml) | `Namespace` | **ADMIN** |
| [`pod-static-reference.yaml`](pod-static-reference.yaml) | `Pod` | **REFERENCE** |

### `namespace.yaml` — Namespace

**What:** Namespace groups resources and applies policy boundaries.

**When to use:** Create an isolated practice area.

**Prerequisites:** Cluster access with permission to create namespaces.

**Field-by-field highlight:** metadata.name is the namespace; labels help identify its owner.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl get namespace k8s-lab
kubectl delete -f 01-namespace-and-pods/namespace.yaml
```

### `pod-basic.yaml` — Pod

**What:** Smallest deployable execution unit.

**When to use:** Learn Pod anatomy; normally use a Deployment for a managed application.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** spec.containers holds containers; resources.requests affect scheduling; limits cap usage.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-basic.yaml
kubectl get pod nginx-basic -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-basic.yaml
```

### `pod-multicontainer.yaml` — Pod

**What:** Two containers share network and an emptyDir volume.

**When to use:** Demonstrate cooperating containers inside one Pod.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** emptyDir lifecycle is tied to Pod; volumeMounts connect containers to the shared filesystem.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-multicontainer.yaml
kubectl get pod multi-container -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-multicontainer.yaml
```

### `pod-init-container.yaml` — Pod

**What:** Init container runs to completion before app container starts.

**When to use:** Prepare files or wait for dependencies before startup.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** initContainers run sequentially; the shared emptyDir transfers prepared data.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-init-container.yaml
kubectl get pod nginx-with-init -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-init-container.yaml
```

### `pod-native-sidecar.yaml` — Pod

**What:** Kubernetes native sidecar (restartable init container).

**When to use:** Start a long-running helper before the application.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** restartPolicy: Always is on the init container, not the Pod. Requires a cluster supporting native sidecars.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-native-sidecar.yaml
kubectl get pod native-sidecar-example -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-native-sidecar.yaml
```

### `pod-probes.yaml` — Pod

**What:** Startup, readiness, and liveness checks.

**When to use:** Prevent traffic before ready; restart failed containers.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** readiness removes unhealthy endpoints; liveness triggers container restarts; startup guards slow initialization.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-probes.yaml
kubectl get pod nginx-probes -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-probes.yaml
```

### `pod-security-context.yaml` — Pod

**What:** Pod and container securityContext.

**When to use:** Apply least privilege and restrict container behavior.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** runAsNonRoot, seccompProfile, capabilities.drop and readOnlyRootFilesystem harden containers.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 01-namespace-and-pods/pod-security-context.yaml
kubectl get pod secure-pod -n k8s-lab
kubectl delete -f 01-namespace-and-pods/pod-security-context.yaml
```

### `node-reference.yaml` — Node

**What:** Node API representation of a worker/control-plane machine.

**When to use:** Inspect labels, allocatable resources, taints, conditions; never provision nodes with this file.

**Prerequisites:** Existing Kubernetes cluster.

**Field-by-field highlight:** kubectl get nodes -o wide; kubectl describe node NODE_NAME; use cloud provider/kubeadm to add real nodes.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `namespace-podsecurity-restricted.yaml` — Namespace

**What:** Pod Security Admission labels on a Namespace enforce Restricted profile.

**When to use:** Teach PSA/Pod Security Standards and how namespace admission affects Pods.

**Prerequisites:** Cluster with Pod Security Admission enabled.

**Field-by-field highlight:** enforce rejects violations; audit records; warn produces warnings; namespace labels are settings, not a PodSecurityPolicy resource.

**Important:** In this separate namespace, ordinary Nginx manifests may be rejected unless security settings comply. Never change prod namespace PSA labels without testing.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 01-namespace-and-pods/namespace-podsecurity-restricted.yaml
kubectl apply -f 01-namespace-and-pods/namespace-podsecurity-restricted.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-static-reference.yaml` — Pod

**What:** Static Pod manifest read from a Node local filesystem by kubelet.

**When to use:** CKA-style understanding of self-managed control plane/static Pods.

**Prerequisites:** Self-managed cluster with node access to kubelet staticPodPath.

**Field-by-field highlight:** Kubelet watches a directory; API mirror Pod is not a controller-managed workload.

**Important:** GKE Autopilot/managed control-plane does not expose kubelet static manifest path. A file alone does nothing until placed in kubelet path.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
