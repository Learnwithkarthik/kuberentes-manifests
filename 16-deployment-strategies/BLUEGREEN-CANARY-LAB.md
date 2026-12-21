# Blue/Green and Canary traffic lab

## Blue/Green (Service switches release)

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 16-deployment-strategies/bluegreen-blue-deployment.yaml
kubectl apply -f 16-deployment-strategies/bluegreen-green-deployment.yaml
kubectl apply -f 16-deployment-strategies/bluegreen-service.yaml
kubectl rollout status deploy/blue-app -n k8s-lab
kubectl rollout status deploy/green-app -n k8s-lab
kubectl port-forward -n k8s-lab service/color-app 8081:80
```

From another terminal, `curl http://localhost:8081` should show **BLUE RELEASE**. Then:

```bash
kubectl patch service color-app -n k8s-lab --type=merge -p '{"spec":{"selector":{"app":"color-demo","version":"green"}}}'
```

Repeat `curl http://localhost:8081` to see **GREEN RELEASE**. Roll back by patching `version: blue`. Existing connections and client caching can make the perceived cutover not instantaneous.

## Canary (~90/10 endpoints, NOT precise traffic)

```bash
kubectl apply -f 16-deployment-strategies/canary-stable-deployment.yaml
kubectl apply -f 16-deployment-strategies/canary-new-deployment.yaml
kubectl apply -f 16-deployment-strategies/canary-service.yaml
kubectl rollout status deployment/canary-stable -n k8s-lab
kubectl rollout status deployment/canary-new -n k8s-lab
kubectl get endpointslices -n k8s-lab -l kubernetes.io/service-name=canary-service
kubectl port-forward -n k8s-lab service/canary-service 8082:80
```

**Important:** `kubectl port-forward service/...` chooses *a Pod* and can pin the connection to it. It is not a reliable way to verify Service-level traffic distribution. For approximate sampling inside the cluster run:

```bash
kubectl run --rm -i -n k8s-lab canary-client --restart=Never --image=busybox:1.36 -- sh -c 'for n in $(seq 1 30); do wget -qO- http://canary-service; done'
```

This may also be affected by connection reuse and kube-proxy behavior. Nine stable plus one canary **ready endpoints** give an approximate 90:10 distribution only over many sufficiently independent connections, not an enforceable per-request split. Use a capable service mesh or Gateway/traffic-routing controller for controlled weighted canary deployment.

## PowerShell note

In Windows PowerShell, wrap patch JSON carefully or use:

```powershell
kubectl patch service color-app -n k8s-lab --type=json -p '[{"op":"replace","path":"/spec/selector/version","value":"green"}]'
```

If quoting differs in your shell, save the patch to a UTF-8 file and use `kubectl patch ... --patch-file path.json`.
