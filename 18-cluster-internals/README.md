# 18 Cluster Internals

This folder has **7 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`lease.yaml`](lease.yaml) | `Lease` | **LAB** |
| [`event-reference.yaml`](event-reference.yaml) | `Event` | **REFERENCE** |
| [`controllerrevision-reference.yaml`](controllerrevision-reference.yaml) | `ControllerRevision` | **REFERENCE** |
| [`podtemplate-legacy-reference.yaml`](podtemplate-legacy-reference.yaml) | `PodTemplate` | **REFERENCE** |
| [`certificatesigningrequest-reference.yaml`](certificatesigningrequest-reference.yaml) | `CertificateSigningRequest` | **REFERENCE** |
| [`prioritylevelconfiguration-reference.yaml`](prioritylevelconfiguration-reference.yaml) | `PriorityLevelConfiguration` | **REFERENCE** |
| [`flowschema-reference.yaml`](flowschema-reference.yaml) | `FlowSchema` | **REFERENCE** |

### `lease.yaml` — Lease

**What:** Lease provides lightweight distributed coordination.

**When to use:** Understand controller leader election and node heartbeats.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** holderIdentity and renewTime are regularly updated by real controllers; static timestamp is a demo.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 18-cluster-internals/lease.yaml
kubectl get lease demo-leader-lease -n k8s-lab
kubectl delete -f 18-cluster-internals/lease.yaml
```

### `event-reference.yaml` — Event

**What:** Event records observed cluster activity.

**When to use:** Troubleshoot Pending Pods, image pulls, scheduling and lifecycle.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** kubectl get events -n k8s-lab --sort-by=.metadata.creationTimestamp is more useful than creating Events manually.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `controllerrevision-reference.yaml` — ControllerRevision

**What:** ControllerRevision stores history of controller templates.

**When to use:** Inspect StatefulSet and DaemonSet rollout revisions.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** Inspect controllerrevisions -n k8s-lab after StatefulSet rollout.

**Important:** Controller manages revision ownership and data; avoid manual creation.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `podtemplate-legacy-reference.yaml` — PodTemplate

**What:** PodTemplate is a standalone template describing Pods.

**When to use:** Recognize the API kind and how it differs from embedded Deployment Pod templates.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** This object does not launch Pods by itself.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `certificatesigningrequest-reference.yaml` — CertificateSigningRequest

**What:** CSR submits a signed certificate request for approval.

**When to use:** Understand client certificate issuance and approval workflow.

**Prerequisites:** Real PEM-encoded CSR base64 and certificate approval policy.

**Field-by-field highlight:** signerName identifies signer; request is base64-encoded CSR PEM content.

**Important:** Dummy request is not a valid CSR; approvals are security sensitive.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `prioritylevelconfiguration-reference.yaml` — PriorityLevelConfiguration

**What:** APF PriorityLevelConfiguration assigns API server request concurrency.

**When to use:** Study control-plane fairness and protection from overload.

**Prerequisites:** APF support on cluster; admin access.

**Field-by-field highlight:** Exempt bypasses normal queuing; production APF values require detailed capacity planning.

**Important:** Do not change flow control until understanding its impact on API-server operations.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `flowschema-reference.yaml` — FlowSchema

**What:** FlowSchema classifies API requests into priority levels.

**When to use:** Understand API Priority and Fairness request routing.

**Prerequisites:** PriorityLevelConfiguration and admin permissions.

**Field-by-field highlight:** matchingPrecedence selects matching order; priorityLevelConfiguration references desired level.

**Important:** Not intended to be applied to a running shared cluster.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
