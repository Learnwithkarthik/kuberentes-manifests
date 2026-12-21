# Base

This folder has **3 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`deployment.yaml`](deployment.yaml) | `Deployment` | **LAB** |
| [`service.yaml`](service.yaml) | `Service` | **LAB** |
| [`kustomization.yaml`](kustomization.yaml) | `Kustomization` | **LAB** |

### `deployment.yaml` — Deployment

**What:** Base Deployment shared between environments.

**When to use:** Avoid duplicating manifests for dev and staging.

**Prerequisites:** Kustomize integrated in kubectl; namespace injected by overlay.

**Field-by-field highlight:** Base has no namespace; overlay sets namespace for environment.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 19-kustomize/base/deployment.yaml
kubectl get deployment kustomize-nginx
kubectl delete -f 19-kustomize/base/deployment.yaml
```

### `service.yaml` — Service

**What:** Base Service shared between environments.

**When to use:** Expose the application consistently in both overlays.

**Prerequisites:** Kustomize overlay chooses namespace.

**Field-by-field highlight:** Service targetPort http maps to the named container port.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 19-kustomize/base/service.yaml
kubectl get service kustomize-nginx
kubectl delete -f 19-kustomize/base/service.yaml
```

### `kustomization.yaml` — Kustomization

**What:** Base Kustomization references shared resources.

**When to use:** Create reusable bases for overlays.

**Prerequisites:** Kustomize CLI or kubectl -k.

**Field-by-field highlight:** Kustomization is Kustomize configuration, not an API object applied to cluster.

**How to inspect:** `kubectl kustomize 19-kustomize/base` or use its overlay; never `kubectl apply -f` to a Kustomization file.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../../docs/TROUBLESHOOTING.md).
