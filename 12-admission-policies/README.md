# 12 Admission Policies

This folder has **8 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`validatingadmissionpolicy.yaml`](validatingadmissionpolicy.yaml) | `ValidatingAdmissionPolicy` | **ADMIN** |
| [`validatingadmissionpolicybinding.yaml`](validatingadmissionpolicybinding.yaml) | `ValidatingAdmissionPolicyBinding` | **ADMIN** |
| [`pod-policy-denied-demo.yaml`](pod-policy-denied-demo.yaml) | `Pod` | **REFERENCE** |
| [`mutatingadmissionpolicy.yaml`](mutatingadmissionpolicy.yaml) | `MutatingAdmissionPolicy` | **ADMIN** |
| [`mutatingadmissionpolicybinding.yaml`](mutatingadmissionpolicybinding.yaml) | `MutatingAdmissionPolicyBinding` | **ADMIN** |
| [`pod-mutation-demo.yaml`](pod-mutation-demo.yaml) | `Pod` | **LAB** |
| [`validatingwebhookconfiguration-reference.yaml`](validatingwebhookconfiguration-reference.yaml) | `ValidatingWebhookConfiguration` | **REFERENCE** |
| [`mutatingwebhookconfiguration-reference.yaml`](mutatingwebhookconfiguration-reference.yaml) | `MutatingWebhookConfiguration` | **REFERENCE** |

### `validatingadmissionpolicy.yaml` — ValidatingAdmissionPolicy

**What:** CEL validating policy rejects selected requests missing owner label.

**When to use:** Teach API-time policy guardrails.

**Prerequisites:** Cluster with ValidatingAdmissionPolicy support.

**Field-by-field highlight:** matchConstraints scope resources; validations are CEL expressions; binding required to enforce.

**Important:** The example uses objectSelector for a safe demo, not a security boundary (requesters can omit the opt-in label).

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 12-admission-policies/validatingadmissionpolicy.yaml
kubectl apply -f 12-admission-policies/validatingadmissionpolicy.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `validatingadmissionpolicybinding.yaml` — ValidatingAdmissionPolicyBinding

**What:** Enables a named ValidatingAdmissionPolicy.

**When to use:** Control when a CEL validating policy takes effect.

**Prerequisites:** validatingadmissionpolicy.yaml first.

**Field-by-field highlight:** validationActions may include Deny, Warn or Audit; Deny blocks a violating request.

**Important:** Review the policy match scope before creating its binding.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 12-admission-policies/validatingadmissionpolicybinding.yaml
kubectl apply -f 12-admission-policies/validatingadmissionpolicybinding.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-policy-denied-demo.yaml` — Pod

**What:** Negative test manifest that should be rejected by example policy.

**When to use:** Prove validation behavior; then add label owner to pass.

**Prerequisites:** The ValidatingAdmissionPolicy and Binding above.

**Field-by-field highlight:** metadata.labels is missing owner; try editing owner: training to make the request pass.

**Important:** Expected rejection is success for this test; do not put into bulk apply.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `mutatingadmissionpolicy.yaml` — MutatingAdmissionPolicy

**What:** Declarative mutation adds a label to opted-in Pods.

**When to use:** Teach admission-time patching without writing a webhook.

**Prerequisites:** Kubernetes 1.36+ or a compatible feature-enabled API server.

**Field-by-field highlight:** JSONPatch is calculated by CEL; require MutatingAdmissionPolicyBinding to activate.

**Important:** Only opt-in Pods with mutate-demo=true in k8s-lab match this example.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 12-admission-policies/mutatingadmissionpolicy.yaml
kubectl apply -f 12-admission-policies/mutatingadmissionpolicy.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `mutatingadmissionpolicybinding.yaml` — MutatingAdmissionPolicyBinding

**What:** Activates the declared mutation policy.

**When to use:** Enable targeted request mutation.

**Prerequisites:** mutatingadmissionpolicy.yaml; Kubernetes 1.36+.

**Field-by-field highlight:** policyName must match the MutatingAdmissionPolicy.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 12-admission-policies/mutatingadmissionpolicybinding.yaml
kubectl apply -f 12-admission-policies/mutatingadmissionpolicybinding.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pod-mutation-demo.yaml` — Pod

**What:** Pod to check MutatingAdmissionPolicy label injection.

**When to use:** Demonstrate admission mutation and inspect with --show-labels.

**Prerequisites:** Both mutation policy and binding active; Kubernetes 1.36+.

**Field-by-field highlight:** kubectl get pod mutate-test -n k8s-lab --show-labels.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 12-admission-policies/pod-mutation-demo.yaml
kubectl get pod mutate-test -n k8s-lab
kubectl delete -f 12-admission-policies/pod-mutation-demo.yaml
```

### `validatingwebhookconfiguration-reference.yaml` — ValidatingWebhookConfiguration

**What:** Register external HTTPS admission validation webhook.

**When to use:** When CEL policies cannot express complex external checks.

**Prerequisites:** Running webhook server, CA certificate, admission review handling.

**Field-by-field highlight:** webhooks.clientConfig points to HTTPS server; sideEffects/timeoutSeconds/failurePolicy define behavior.

**Important:** No webhook server or CA bundle included; not deployable as-is.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `mutatingwebhookconfiguration-reference.yaml` — MutatingWebhookConfiguration

**What:** Register external HTTPS mutating admission webhook.

**When to use:** Complex mutation not expressible in built-in CEL policy.

**Prerequisites:** Working webhook service and CA trust.

**Field-by-field highlight:** A webhook server returns JSONPatch responses as AdmissionReview objects.

**Important:** No working webhook service included; reference only.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
