# Dev

This folder has **2 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`namespace.yaml`](namespace.yaml) | `Namespace` | **LAB** |
| [`kustomization.yaml`](kustomization.yaml) | `Kustomization` | **LAB** |

### `namespace.yaml` — Namespace

**What:** Dev namespace for Kustomize overlay.

**When to use:** Create dev environment via kubectl apply -k.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Namespaces are cluster-scoped.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 19-kustomize/overlays/dev/namespace.yaml
kubectl get namespace dev
kubectl delete -f 19-kustomize/overlays/dev/namespace.yaml
```

### `kustomization.yaml` — Kustomization

**What:** Dev overlay with 1 replica.

**When to use:** kubectl apply -k 19-kustomize/overlays/dev.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Kustomize builds manifests, not Helm charts; no templating syntax is required.

**How to inspect:** `kubectl kustomize 19-kustomize/overlays/dev` or use its overlay; never `kubectl apply -f` to a Kustomization file.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../../../docs/TROUBLESHOOTING.md).
