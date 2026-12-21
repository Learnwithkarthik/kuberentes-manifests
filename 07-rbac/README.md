# 07 Rbac

This folder has **6 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`serviceaccount.yaml`](serviceaccount.yaml) | `ServiceAccount` | **LAB** |
| [`role.yaml`](role.yaml) | `Role` | **LAB** |
| [`rolebinding.yaml`](rolebinding.yaml) | `RoleBinding` | **LAB** |
| [`clusterrole.yaml`](clusterrole.yaml) | `ClusterRole` | **ADMIN** |
| [`clusterrolebinding.yaml`](clusterrolebinding.yaml) | `ClusterRoleBinding` | **ADMIN** |
| [`pod-serviceaccount.yaml`](pod-serviceaccount.yaml) | `Pod` | **LAB** |

### `serviceaccount.yaml` — ServiceAccount

**What:** ServiceAccount identity for a Kubernetes workload.

**When to use:** Control an app Pod identity and API access.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** automountServiceAccountToken false avoids auto-mount; enable a projected token only for apps that need API auth.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 07-rbac/serviceaccount.yaml
kubectl get serviceaccount app-reader -n k8s-lab
kubectl delete -f 07-rbac/serviceaccount.yaml
```

### `role.yaml` — Role

**What:** Namespaced RBAC permission set.

**When to use:** Grant only the required operations on namespace resources.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Role rules cover API groups, resource names and permitted verbs.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 07-rbac/role.yaml
kubectl get role configmap-reader -n k8s-lab
kubectl delete -f 07-rbac/role.yaml
```

### `rolebinding.yaml` — RoleBinding

**What:** Bind a Role to a ServiceAccount in a namespace.

**When to use:** Allow an application to read selected namespace resources.

**Prerequisites:** serviceaccount.yaml and role.yaml.

**Field-by-field highlight:** subjects identify principals; roleRef points to Role or ClusterRole and is immutable.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 07-rbac/rolebinding.yaml
kubectl get rolebinding bind-configmap-reader -n k8s-lab
kubectl delete -f 07-rbac/rolebinding.yaml
```

### `clusterrole.yaml` — ClusterRole

**What:** ClusterRole defines reusable or cluster-scope permissions.

**When to use:** Read cluster-scoped Node information with least privilege.

**Prerequisites:** Permission to manage cluster RBAC.

**Field-by-field highlight:** ClusterRole by itself grants no user access until bound.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 07-rbac/clusterrole.yaml
kubectl apply -f 07-rbac/clusterrole.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `clusterrolebinding.yaml` — ClusterRoleBinding

**What:** Grant ClusterRole permissions cluster-wide.

**When to use:** Authorize carefully scoped cluster-scoped reads.

**Prerequisites:** clusterrole.yaml and serviceaccount.yaml; admin permission.

**Field-by-field highlight:** ClusterRoleBinding applies to whole cluster; review privileges before creating.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 07-rbac/clusterrolebinding.yaml
kubectl apply -f 07-rbac/clusterrolebinding.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-serviceaccount.yaml` — Pod

**What:** Run a Pod under a specified ServiceAccount.

**When to use:** Associate a workload with an identity.

**Prerequisites:** serviceaccount.yaml.

**Field-by-field highlight:** This demo intentionally does not mount a token; a real Kubernetes API client needs an appropriate token.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 07-rbac/pod-serviceaccount.yaml
kubectl get pod pod-with-sa -n k8s-lab
kubectl delete -f 07-rbac/pod-serviceaccount.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
