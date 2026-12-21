# Project 04 — ServiceAccount, RBAC, ConfigMap and Secret

**Goal:** Understand workload identity versus application configuration.

## Steps (repo root)

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 07-rbac/serviceaccount.yaml
kubectl apply -f 07-rbac/role.yaml
kubectl apply -f 07-rbac/rolebinding.yaml
kubectl apply -f 07-rbac/pod-serviceaccount.yaml
kubectl apply -f 05-configmaps-and-secrets/configmap.yaml
kubectl apply -f 05-configmaps-and-secrets/secret-opaque.yaml
kubectl apply -f 05-configmaps-and-secrets/pod-envfrom.yaml
kubectl get sa,role,rolebinding,configmap,secret -n k8s-lab
kubectl logs config-env-demo -n k8s-lab
```

`APP_ENV=development` should be printed. The Pod intentionally does not print the password.

**Remember:** RBAC rules do not require a Pod to mount a ServiceAccount token. This demo disables token auto-mount. To actually call the Kubernetes API from a workload, enable projected tokens with proper permissions rather than embedding permanent credentials.

## Verify permission (requires impersonation rights)

```bash
kubectl auth can-i list configmaps --as=system:serviceaccount:k8s-lab:app-reader -n k8s-lab
kubectl auth can-i delete pods --as=system:serviceaccount:k8s-lab:app-reader -n k8s-lab
```

Expected: `yes` for list ConfigMaps; `no` for delete Pods.

## Cleanup

```bash
kubectl delete -f 05-configmaps-and-secrets/pod-envfrom.yaml
kubectl delete -f 07-rbac/pod-serviceaccount.yaml
kubectl delete -f 07-rbac/rolebinding.yaml
kubectl delete -f 07-rbac/role.yaml
kubectl delete -f 07-rbac/serviceaccount.yaml
kubectl delete -f 05-configmaps-and-secrets/secret-opaque.yaml
kubectl delete -f 05-configmaps-and-secrets/configmap.yaml
```
