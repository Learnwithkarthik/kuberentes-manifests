# Environment compatibility

| Environment | Recommended exercises | Watch for |
|---|---|---|
| **kind** / **Minikube** | Pods, Deployments, ConfigMaps, Service, RBAC, Jobs, probes | Cloud `LoadBalancer` not automatic without a local LB implementation; PVC depends on storage provisioner |
| **iximiuz kubeadm lab** | NodePort, taints/tolerations, DaemonSet, nodeAffinity, local storage concepts | Verify actual available Nodes, their taints and storage; do not use cloud annotations |
| **GKE Standard** | Workloads, Services, HPA, GKE Ingress, network policy when enabled | Cloud resources cost money; controller-specific Ingress settings; IAM and CNI prerequisites |
| **GKE Autopilot** | Stateless Deployments, Services, HPA and supported Ingress | Restricts privileged workloads, direct node operations and some hostPath usages; resource defaults/Pod security rules differ |
| **Managed clusters in general** | Namespaced objects | Cluster-scoped admin objects, webhooks and API extensions may need extra IAM/RBAC approvals |

Verify with:

```bash
kubectl version
kubectl api-resources
kubectl get nodes -o wide
kubectl get storageclass
kubectl get ingressclass
kubectl get --raw /apis/gateway.networking.k8s.io/ || true
kubectl top nodes
```

`kubectl top` requires metrics support. Gateway API, VPA, KEDA and VolumeSnapshot are **not guaranteed by a standard cluster**. The advanced manifests in this repository are *examples*, not install scripts for those components.
