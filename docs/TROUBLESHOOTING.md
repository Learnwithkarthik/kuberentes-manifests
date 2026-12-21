# Kubernetes troubleshooting cheatsheet

| Symptom | Typical cause | First checks |
|---|---|---|
| `Pending` Pod | Scheduler cannot place it; PVC pending; taints; insufficient CPU | `kubectl describe pod POD -n k8s-lab`; `kubectl get nodes`; `kubectl get pvc -n k8s-lab` |
| `ImagePullBackOff` | Wrong image, blocked registry, auth failure | `kubectl describe pod POD -n k8s-lab`; registry reachability; imagePullSecrets |
| `CrashLoopBackOff` | Process exits/restarts or liveness issue | `kubectl logs POD -n k8s-lab --previous`; describe Pod; args/env |
| Service has no endpoints | Labels mismatch or Pods not ready | `kubectl get pods -n k8s-lab --show-labels`; `kubectl get endpointslices -n k8s-lab` |
| `EXTERNAL-IP <pending>` | No load balancer integration | Verify cloud LB controller or local LB add-on; budget/firewall |
| Ingress returns 404/502 | Controller not installed; wrong class/host/backend | `kubectl get ingressclass`; Ingress events; controller logs; Service endpoints |
| `Forbidden` | RBAC insufficient | `kubectl auth can-i VERB RESOURCE --as system:serviceaccount:k8s-lab:app-reader -n k8s-lab` (requires impersonation rights) |
| Pod stuck due to quota | ResourceQuota/LimitRange rejects create | `kubectl describe resourcequota -n k8s-lab`; namespace events |
| NetworkPolicy seems ignored | CNI doesn't implement policy | Check CNI provider and policy plugin; selectors |
| HPA `unknown` | Metrics unavailable or missing requests | `kubectl top pods -n k8s-lab`; `kubectl describe hpa web-hpa -n k8s-lab` |
| PVC `Pending` | No matching StorageClass / topology | `kubectl get sc`; `kubectl describe pvc PVC -n k8s-lab` |
| CRD kind not found | Operator/CRDs not installed or incompatible API version | `kubectl api-resources`; `kubectl get crds` |

## Inspect a failing Deployment

```bash
kubectl get deployments,pods,svc -n k8s-lab
kubectl describe deployment web-deployment -n k8s-lab
kubectl rollout status deployment/web-deployment -n k8s-lab
kubectl get events -n k8s-lab --sort-by=.metadata.creationTimestamp
kubectl logs deployment/web-deployment -n k8s-lab
```

### Common misconceptions

1. `Running` is not the same as `Ready`.
2. A NodePort does not automatically make a Node reachable from your laptop.
3. A NetworkPolicy is only enforced by compatible CNI infrastructure.
4. A Secret is not encrypted just because it uses base64.
5. An HPA does not add worker Nodes by itself.
6. A CRD can exist without a controller implementing its desired behavior.
7. Manual deletion of a Pod under a Deployment leads to recreation.
