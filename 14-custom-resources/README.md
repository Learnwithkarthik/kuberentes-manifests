# 14 Custom Resources

This folder has **3 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`crd-widget.yaml`](crd-widget.yaml) | `CustomResourceDefinition` | **ADMIN** |
| [`widget-instance.yaml`](widget-instance.yaml) | `Widget` | **OPTIONAL** |
| [`apiservice-reference.yaml`](apiservice-reference.yaml) | `APIService` | **REFERENCE** |

### `crd-widget.yaml` — CustomResourceDefinition

**What:** CRD extends Kubernetes with a new custom resource kind.

**When to use:** Operators and platform APIs with declarative configuration.

**Prerequisites:** Admin permission to create CRDs.

**Field-by-field highlight:** names.kind and versions.schema define the REST resource schema.

**Important:** A CRD stores custom objects but does NOT automatically create Deployments/Pods; needs a controller for reconciliation.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 14-custom-resources/crd-widget.yaml
kubectl apply -f 14-custom-resources/crd-widget.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `widget-instance.yaml` — Widget

**What:** Custom resource instance of Widget kind.

**When to use:** Practice kubectl get widgets after installing a CRD.

**Prerequisites:** crd-widget.yaml installed and Established.

**Field-by-field highlight:** spec is validated against CRD OpenAPI schema.

**Important:** The Widget will be stored only; its spec.replicas does not scale any Pods without a controller.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 14-custom-resources/widget-instance.yaml
kubectl get widget hello-widget -n k8s-lab
kubectl delete -f 14-custom-resources/widget-instance.yaml
```

### `apiservice-reference.yaml` — APIService

**What:** APIService registers an aggregated Kubernetes API server.

**When to use:** Understanding metrics servers and Kubernetes API aggregation.

**Prerequisites:** Real extension API server with TLS endpoint.

**Field-by-field highlight:** APIService forwards discovery and REST requests to registered extension server.

**Important:** insecureSkipTLSVerify is insecure and for illustrating the API shape only; do NOT apply as-is.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
