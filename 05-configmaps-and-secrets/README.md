# 05 Configmaps And Secrets

This folder has **7 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`configmap.yaml`](configmap.yaml) | `ConfigMap` | **LAB** |
| [`secret-opaque.yaml`](secret-opaque.yaml) | `Secret` | **LAB** |
| [`pod-envfrom.yaml`](pod-envfrom.yaml) | `Pod` | **LAB** |
| [`pod-configmap-volume.yaml`](pod-configmap-volume.yaml) | `Pod` | **LAB** |
| [`configmap-immutable.yaml`](configmap-immutable.yaml) | `ConfigMap` | **LAB** |
| [`secret-tls-reference.yaml`](secret-tls-reference.yaml) | `Secret` | **REFERENCE** |
| [`secret-dockerconfig-reference.yaml`](secret-dockerconfig-reference.yaml) | `Secret` | **REFERENCE** |

### `configmap.yaml` — ConfigMap

**What:** ConfigMap holds non-sensitive configuration as strings/files.

**When to use:** Share application settings without rebuilding images.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** data contains UTF-8 strings; edit or mount it through env/valueFrom or volumes.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 05-configmaps-and-secrets/configmap.yaml
kubectl get configmap app-config -n k8s-lab
kubectl delete -f 05-configmaps-and-secrets/configmap.yaml
```

### `secret-opaque.yaml` — Secret

**What:** Opaque Secret holds sensitive configuration in API storage.

**When to use:** Inject passwords and tokens (use external secrets in production).

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** stringData accepts literal strings on write; API stores encoded data, not securely encrypted unless encryption-at-rest configured.

**Important:** This file intentionally uses dummy values. Kubernetes Secrets need encryption at rest, RBAC and safe delivery.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 05-configmaps-and-secrets/secret-opaque.yaml
kubectl get secret app-secret-demo -n k8s-lab
kubectl delete -f 05-configmaps-and-secrets/secret-opaque.yaml
```

### `pod-envfrom.yaml` — Pod

**What:** Read ConfigMap and Secret data as environment variables.

**When to use:** Applications expecting environment-based configuration.

**Prerequisites:** configmap.yaml and secret-opaque.yaml first.

**Field-by-field highlight:** envFrom imports valid key names; env.valueFrom selects one Secret key; changed env values need a Pod restart.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 05-configmaps-and-secrets/pod-envfrom.yaml
kubectl get pod config-env-demo -n k8s-lab
kubectl delete -f 05-configmaps-and-secrets/pod-envfrom.yaml
```

### `pod-configmap-volume.yaml` — Pod

**What:** Mount ConfigMap keys as files inside a Pod.

**When to use:** File-based app configuration.

**Prerequisites:** configmap.yaml first.

**Field-by-field highlight:** Keys become files; mounted ConfigMap updates can propagate eventually unless mounted via subPath.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 05-configmaps-and-secrets/pod-configmap-volume.yaml
kubectl get pod config-volume-demo -n k8s-lab
kubectl delete -f 05-configmaps-and-secrets/pod-configmap-volume.yaml
```

### `configmap-immutable.yaml` — ConfigMap

**What:** Immutable ConfigMap prevents in-place changes to its data.

**When to use:** Versioned, stable configuration for rollouts.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** immutable: true disallows future data modifications.

**Important:** To change immutable data, create a new ConfigMap name and update workloads.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 05-configmaps-and-secrets/configmap-immutable.yaml
kubectl get configmap immutable-settings -n k8s-lab
kubectl delete -f 05-configmaps-and-secrets/configmap-immutable.yaml
```

### `secret-tls-reference.yaml` — Secret

**What:** TLS Secret stores certificate and private key.

**When to use:** Ingress/Gateway HTTPS termination.

**Prerequisites:** Real TLS certificate and matching private key.

**Field-by-field highlight:** TLS Secret data keys must be tls.crt and tls.key; do not commit real private keys.

**Important:** Placeholder values are not TLS certificates; do not apply this example as-is.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `secret-dockerconfig-reference.yaml` — Secret

**What:** Registry authentication data for private image pulls.

**When to use:** Pull images from registries that need credentials.

**Prerequisites:** Valid registry credentials.

**Field-by-field highlight:** Reference it with spec.imagePullSecrets on a Pod or ServiceAccount.

**Important:** Use `kubectl create secret docker-registry ...` without committing secrets. Workload Identity may be preferable.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
