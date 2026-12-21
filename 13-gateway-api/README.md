# 13 Gateway Api

This folder has **9 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`gatewayclass-reference.yaml`](gatewayclass-reference.yaml) | `GatewayClass` | **REFERENCE** |
| [`gateway.yaml`](gateway.yaml) | `Gateway` | **OPTIONAL** |
| [`httproute.yaml`](httproute.yaml) | `HTTPRoute` | **OPTIONAL** |
| [`grpcroute.yaml`](grpcroute.yaml) | `GRPCRoute` | **REFERENCE** |
| [`tlsroute-reference.yaml`](tlsroute-reference.yaml) | `TLSRoute` | **REFERENCE** |
| [`tcproute-reference.yaml`](tcproute-reference.yaml) | `TCPRoute` | **REFERENCE** |
| [`udproute-reference.yaml`](udproute-reference.yaml) | `UDPRoute` | **REFERENCE** |
| [`referencegrant.yaml`](referencegrant.yaml) | `ReferenceGrant` | **OPTIONAL** |
| [`backendtlspolicy-reference.yaml`](backendtlspolicy-reference.yaml) | `BackendTLSPolicy` | **REFERENCE** |

### `gatewayclass-reference.yaml` — GatewayClass

**What:** GatewayClass maps Gateway objects to a controller.

**When to use:** Cluster admin installs/advertises Gateway implementations.

**Prerequisites:** Gateway API CRDs and a real Gateway implementation.

**Field-by-field highlight:** Unlike an IngressClass, controllerName selects a Gateway API implementation.

**Important:** example.com/gateway-controller is not a real installed controller.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `gateway.yaml` — Gateway

**What:** Gateway requests a listener and infrastructure from a Gateway controller.

**When to use:** Modern Gateway API entrypoint replacing many Ingress use cases.

**Prerequisites:** Gateway API CRDs + controller + existing GatewayClass.

**Field-by-field highlight:** listeners declare protocol, port and allowed route namespaces.

**Important:** Change gatewayClassName to your installed class; example-gateway-class alone is a placeholder.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 13-gateway-api/gateway.yaml
kubectl get gateway demo-gateway -n k8s-lab
kubectl delete -f 13-gateway-api/gateway.yaml
```

### `httproute.yaml` — HTTPRoute

**What:** HTTPRoute directs HTTP traffic to a backend Service.

**When to use:** Path/header-based routing through Gateway API.

**Prerequisites:** Gateway controller, gateway.yaml, deployment.yaml and service-clusterip.yaml.

**Field-by-field highlight:** parentRefs attach route to Gateway; backendRefs choose Service and port.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 13-gateway-api/httproute.yaml
kubectl get httproute web-http-route -n k8s-lab
kubectl delete -f 13-gateway-api/httproute.yaml
```

### `grpcroute.yaml` — GRPCRoute

**What:** GRPCRoute matches gRPC service/method traffic.

**When to use:** gRPC-aware gateway routing for HTTP/2 microservices.

**Prerequisites:** Gateway implementation with GRPCRoute support, gRPC backend and compatible listener.

**Field-by-field highlight:** method.service is gRPC fully qualified service name; backendRefs targets a Service.

**Important:** Needs an actual gRPC Service and suitable Gateway listener before it routes traffic.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `tlsroute-reference.yaml` — TLSRoute

**What:** TLSRoute routes encrypted traffic using SNI.

**When to use:** TLS passthrough without decrypting traffic at Gateway.

**Prerequisites:** Gateway API release/support for TLSRoute and a TLS-enabled controller/listener.

**Field-by-field highlight:** hostnames match client TLS SNI; backend must serve TLS in passthrough scenarios.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `tcproute-reference.yaml` — TCPRoute

**What:** TCPRoute forwards TCP connections to Services.

**When to use:** Non-HTTP TCP protocols such as databases through supported Gateways.

**Prerequisites:** Gateway CRDs/controller supporting TCPRoute and TCP listener.

**Field-by-field highlight:** Backend Service must exist and be compatible with Gateway listener.

**Important:** API version/feature channel may differ by Gateway API version. Verify kubectl api-resources.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `udproute-reference.yaml` — UDPRoute

**What:** UDPRoute forwards UDP datagrams to Services.

**When to use:** DNS or custom UDP protocols where supported.

**Prerequisites:** Gateway API CRDs/controller providing UDPRoute; UDP listener.

**Field-by-field highlight:** parentRefs links to a Gateway accepting UDPRoute.

**Important:** Experimental API version can change; check supported CRD and controller.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `referencegrant.yaml` — ReferenceGrant

**What:** ReferenceGrant authorizes cross-namespace backend references.

**When to use:** Team boundary control for Gateway API routes.

**Prerequisites:** Gateway API ReferenceGrant CRD; frontend-ns and target Service when testing.

**Field-by-field highlight:** from identifies permitted origin; to identifies target resource type/name.

**Important:** Cross-namespace authorization is sensitive. This only allows the named target Service.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 13-gateway-api/referencegrant.yaml
kubectl get referencegrant permit-frontend-shared-api -n k8s-lab
kubectl delete -f 13-gateway-api/referencegrant.yaml
```

### `backendtlspolicy-reference.yaml` — BackendTLSPolicy

**What:** BackendTLSPolicy verifies Gateway-to-backend TLS.

**When to use:** Require authenticated TLS to upstream services.

**Prerequisites:** Gateway API CRD + controller implementing BackendTLSPolicy and TLS backend.

**Field-by-field highlight:** hostname must match upstream certificate identity and trust roots must be configured.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
