# Project 01 — Nginx from Pod to Service

**Goal:** Teach how a Deployment creates replicas and how a Service gives stable reachability.

## Steps (repo root)

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 02-workloads/deployment.yaml
kubectl rollout status deployment/web-deployment -n k8s-lab
kubectl apply -f 03-services/service-clusterip.yaml
kubectl get pods,deploy,svc -n k8s-lab
kubectl port-forward -n k8s-lab service/web-clusterip 8080:80
```

In a *second* terminal open `http://localhost:8080` or run `curl http://localhost:8080`.

## Learn

- A Pod created by a Deployment is replaced automatically if deleted.
- Service DNS and virtual IP persist while backend Pods change.
- Only ready Pods should receive Service traffic.
- To expose from an iximiuz lab, apply `03-services/service-nodeport.yaml` and verify `NODE_IP:30080` is reachable (not automatically true from every machine).

## Practice

```bash
kubectl scale deployment/web-deployment -n k8s-lab --replicas=3
kubectl get pods -n k8s-lab -l app=nginx-app
kubectl rollout history deployment/web-deployment -n k8s-lab
```

## Cleanup

```bash
kubectl delete -f 03-services/service-clusterip.yaml
kubectl delete -f 02-workloads/deployment.yaml
```

Keep the namespace for the next project; delete it only when completely finished with all labs.
