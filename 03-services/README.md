# 03 Services

This folder has **7 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`service-clusterip.yaml`](service-clusterip.yaml) | `Service` | **LAB** |
| [`service-nodeport.yaml`](service-nodeport.yaml) | `Service` | **LAB** |
| [`service-loadbalancer.yaml`](service-loadbalancer.yaml) | `Service` | **LAB** |
| [`service-externalname.yaml`](service-externalname.yaml) | `Service` | **LAB** |
| [`service-headless.yaml`](service-headless.yaml) | `Service` | **LAB** |
| [`endpointslice-reference.yaml`](endpointslice-reference.yaml) | `EndpointSlice` | **REFERENCE** |
| [`endpoints-legacy-reference.yaml`](endpoints-legacy-reference.yaml) | `Endpoints` | **LEGACY** |

### `service-clusterip.yaml` — Service

**What:** ClusterIP routes internally to selected ready Pods.

**When to use:** Internal frontend-to-backend communication.

**Prerequisites:** 02-workloads/deployment.yaml

**Field-by-field highlight:** port is Service port; targetPort is named port on the selected Pod.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 03-services/service-clusterip.yaml
kubectl get service web-clusterip -n k8s-lab
kubectl delete -f 03-services/service-clusterip.yaml
```

### `service-nodeport.yaml` — Service

**What:** Exposes Service through a port on every Node.

**When to use:** On-prem/iximiuz labs without cloud load balancer.

**Prerequisites:** 02-workloads/deployment.yaml; nodePort 30080 must be free and allowed in cluster NodePort range.

**Field-by-field highlight:** Access NODE_IP:30080 where network/firewall permits; NodePort range is commonly 30000-32767.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 03-services/service-nodeport.yaml
kubectl get service web-nodeport -n k8s-lab
kubectl delete -f 03-services/service-nodeport.yaml
```

### `service-loadbalancer.yaml` — Service

**What:** Provision an external/internal load balancer through an installed controller.

**When to use:** Cloud GKE/AKS/EKS or on-prem MetalLB-like environments.

**Prerequisites:** 02-workloads/deployment.yaml; load balancer controller/provider.

**Field-by-field highlight:** type LoadBalancer delegates provisioning to provider/controller.

**Important:** May incur cloud charges; some local clusters leave EXTERNAL-IP pending.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 03-services/service-loadbalancer.yaml
kubectl get service web-loadbalancer -n k8s-lab
kubectl delete -f 03-services/service-loadbalancer.yaml
```

### `service-externalname.yaml` — Service

**What:** DNS alias to an external hostname (no load balancing/proxying).

**When to use:** Abstract access to external DNS names in configuration.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** externalName returns DNS CNAME-like behavior; clients still connect to remote host and TLS identity matters.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 03-services/service-externalname.yaml
kubectl get service external-api -n k8s-lab
kubectl delete -f 03-services/service-externalname.yaml
```

### `service-headless.yaml` — Service

**What:** Headless Service returns Pod endpoints directly through DNS.

**When to use:** StatefulSet stable DNS and client-side discovery.

**Prerequisites:** 02-workloads/statefulset.yaml optional (apply Service first).

**Field-by-field highlight:** clusterIP: None disables virtual IP; use with matching selectors.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 03-services/service-headless.yaml
kubectl get service web-headless -n k8s-lab
kubectl delete -f 03-services/service-headless.yaml
```

### `endpointslice-reference.yaml` — EndpointSlice

**What:** EndpointSlice lists backend endpoints for Service discovery.

**When to use:** Understand what the Service controller usually creates.

**Prerequisites:** Kubernetes discovery API.

**Field-by-field highlight:** Check generated endpoints with kubectl get endpointslices -n k8s-lab.

**Important:** 192.0.2.10 is a documentation-only address. Do not use as a real endpoint.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `endpoints-legacy-reference.yaml` — Endpoints

**What:** Legacy Endpoints resource representing backend addresses.

**When to use:** Understand older cluster tooling and migrations to EndpointSlice.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Use EndpointSlice in modern controllers.

**Important:** Avoid new manual Endpoints use; this uses documentation IP.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
