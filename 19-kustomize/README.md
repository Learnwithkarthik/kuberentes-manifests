# Kustomize — dev and staging from one base

`Kustomization` files configure Kustomize. They are **not Kubernetes API objects**. The generated Deployment and Service are valid Kubernetes manifests.

## Compare generated YAML without applying

```bash
kubectl kustomize 19-kustomize/overlays/dev
kubectl kustomize 19-kustomize/overlays/staging
```

Observe `replicas: 1` vs `replicas: 3`, as well as different namespaces.

## Apply and verify

```bash
kubectl apply -k 19-kustomize/overlays/dev
kubectl apply -k 19-kustomize/overlays/staging
kubectl get deploy,svc -n dev
kubectl get deploy,svc -n staging
```

## Cleanup

```bash
kubectl delete -k 19-kustomize/overlays/dev
kubectl delete -k 19-kustomize/overlays/staging
```

**Kustomize vs Helm:** Kustomize applies declarative patches to resources; Helm adds release management and templating. This repository focuses on native Kubernetes manifests and Kustomize, not installing Helm templates as Kubernetes objects.
