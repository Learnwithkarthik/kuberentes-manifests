# 04 Networking

This folder has **5 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`ingress.yaml`](ingress.yaml) | `Ingress` | **LAB** |
| [`ingressclass-reference.yaml`](ingressclass-reference.yaml) | `IngressClass` | **REFERENCE** |
| [`networkpolicy-deny-all.yaml`](networkpolicy-deny-all.yaml) | `NetworkPolicy` | **LAB** |
| [`networkpolicy-allow-frontend.yaml`](networkpolicy-allow-frontend.yaml) | `NetworkPolicy` | **LAB** |
| [`networkpolicy-allow-dns.yaml`](networkpolicy-allow-dns.yaml) | `NetworkPolicy` | **LAB** |

### `ingress.yaml` — Ingress

**What:** Ingress routes HTTP/HTTPS to Services by host/path.

**When to use:** Share an entry point among web services.

**Prerequisites:** Ingress controller with class nginx; 02-workloads/deployment.yaml; 03-services/service-clusterip.yaml.

**Field-by-field highlight:** ingressClassName selects controller; host and paths define routing; DNS/hosts file must resolve to controller IP.

**Important:** GKE built-in Ingress generally uses a different class/annotations; this is for an ingress-nginx controller.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 04-networking/ingress.yaml
kubectl get ingress web-ingress -n k8s-lab
kubectl delete -f 04-networking/ingress.yaml
```

### `ingressclass-reference.yaml` — IngressClass

**What:** IngressClass identifies which controller reconciles an Ingress.

**When to use:** Understand controller selection; controller installation usually creates this.

**Prerequisites:** Actual controller implementation.

**Field-by-field highlight:** spec.controller must equal the installed controller identifier; this placeholder will not handle traffic.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `networkpolicy-deny-all.yaml` — NetworkPolicy

**What:** Blocks all ingress/egress on only selected Pods if CNI supports NetworkPolicy.

**When to use:** Understand zero-trust isolation without disrupting entire namespace.

**Prerequisites:** CNI NetworkPolicy enforcement; create a Pod with app=restricted-demo.

**Field-by-field highlight:** Empty ingress/egress rules permit no traffic; label selector restricts the impact.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 04-networking/networkpolicy-deny-all.yaml
kubectl get networkpolicy restricted-deny-all -n k8s-lab
kubectl delete -f 04-networking/networkpolicy-deny-all.yaml
```

### `networkpolicy-allow-frontend.yaml` — NetworkPolicy

**What:** Only permits selected frontend Pods to reach backend Pods at port 8080.

**When to use:** Microservice east-west network segmentation.

**Prerequisites:** CNI NetworkPolicy enforcement; labeled frontend/backend test Pods.

**Field-by-field highlight:** podSelector picks protected backend; from.podSelector allows frontend Pods in same namespace.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 04-networking/networkpolicy-allow-frontend.yaml
kubectl get networkpolicy allow-frontend-to-backend -n k8s-lab
kubectl delete -f 04-networking/networkpolicy-allow-frontend.yaml
```

### `networkpolicy-allow-dns.yaml` — NetworkPolicy

**What:** Allows egress DNS to kube-system for restricted Pods.

**When to use:** Allow DNS after applying deny-all egress rules.

**Prerequisites:** CNI supporting NetworkPolicy; DNS workloads in kube-system.

**Field-by-field highlight:** NetworkPolicies are additive; matching allowed egress is the union across rules.

**Important:** Some platforms run DNS outside kube-system or with NodeLocal DNS; adapt selectors and targets.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 04-networking/networkpolicy-allow-dns.yaml
kubectl get networkpolicy allow-dns-for-restricted -n k8s-lab
kubectl delete -f 04-networking/networkpolicy-allow-dns.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
