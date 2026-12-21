# Kubernetes YAML: field-by-field starting point

```yaml
apiVersion: apps/v1           # Kubernetes API group/version
kind: Deployment             # Resource kind
metadata:
  name: web-deployment       # Unique within namespace
  namespace: k8s-lab         # Omit for cluster-scoped kinds
  labels:
    app: nginx-app           # Identification and selection
spec:                        # Desired state
  replicas: 2                # Number of Pod replicas
  selector:                  # REQUIRED: managed Pods must match
    matchLabels:
      app: nginx-app
  template:                  # A Pod template nested in the Deployment
    metadata:
      labels:
        app: nginx-app       # MUST match selector above
    spec:
      containers:
        - name: nginx
          image: nginx:1.27
          ports:
            - containerPort: 80
```

### Key rules

- `apiVersion` differs by kind (`v1` for Pod/Service/Secret; `apps/v1` for Deployment/StatefulSet/DaemonSet; `networking.k8s.io/v1` for Ingress/NetworkPolicy).
- `metadata.name` must follow the resource's naming rules and is usually stable/immutable.
- Namespace-scoped resources live inside their namespace; Node, Namespace, ClusterRole, StorageClass, CRD and others are cluster-scoped.
- `metadata.labels` identify objects; `spec.selector` selects targets. Selectors on Deployments are immutable and **must match template labels**.
- `containerPort` is documentation plus a named-port reference; it does not by itself open an external port.
- Service `port` is the listener on the Service; `targetPort` is the backend port.
- Requests influence scheduling; CPU limits throttle, and memory limit violations can cause OOM termination.
- A `namespace` field under `metadata` may be absent when a namespace is injected by Kustomize.
- `kind: Kustomization` belongs to **Kustomize tooling**, not the Kubernetes API server.

### General commands

```bash
kubectl apply --dry-run=client -f path/to/file.yaml
kubectl apply -f path/to/file.yaml
kubectl get all -n k8s-lab
kubectl get <kind> <name> -n k8s-lab -o yaml
kubectl describe <kind> <name> -n k8s-lab
kubectl get events -n k8s-lab --sort-by=.metadata.creationTimestamp
kubectl delete -f path/to/file.yaml
```

Do not execute `kubectl apply -R -f .` at repository root. Some files are mutually exclusive alternatives, CRD templates or admin-only resources.
