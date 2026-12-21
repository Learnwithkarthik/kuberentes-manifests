# Which Kubernetes object should I use?

Start here. A **Kind** (Deployment) is an API resource. A **feature/field** (nodeAffinity) is configured inside a resource, and **ClusterIP/NodePort/LoadBalancer** are *Service types*, not three Kind values.

| Your need | Prefer | Why | Alternative / warning |
|---|---|---|---|
| Run a stateless web/API application | Deployment | Declarative replicas, rollout and rollback | A bare Pod is only for experiments |
| Run a one-off script | Job | Tracks completion and retries | CronJob if it repeats |
| Run every 5 minutes | CronJob | Creates Jobs by schedule | External scheduler when work is outside the cluster |
| Run exactly one collector per eligible Node | DaemonSet | Node-aware management | Ordinary Deployment for centralized agent |
| Stateful database / sticky identity | StatefulSet + PVC + headless Service | Stable identity and disk | Managed database/operator often better in production |
| Keep N replicas of a legacy app | Deployment | Owns ReplicaSets | Do not directly maintain ReplicaSet normally |
| Expose only inside cluster | Service type ClusterIP | Stable DNS and virtual IP | Headless for direct per-Pod discovery |
| Expose locally on a Node port | Service type NodePort | Simpler for kubeadm/iximiuz | Traffic must reach a Node IP and open port |
| Cloud-managed external IP | Service type LoadBalancer | Provider controller provisions LB | Can incur charges; on-prem needs LB implementation |
| Forward HTTP host/path to an app | Ingress or Gateway + HTTPRoute | Layer-7 routing | Requires installed compatible controller |
| Forward gRPC by method/service | GRPCRoute | gRPC-aware routing | Gateway controller must support gRPC |
| Route traffic by SNI | TLSRoute | TLS routing without HTTP understanding | Requires matching Gateway protocol support |
| Prevent Pod-to-Pod communication | NetworkPolicy | L3/L4 access control | CNI must enforce policy; not HTTP authorization |
| Separate application config from image | ConfigMap | Non-sensitive values | Secret for sensitive values, with proper controls |
| Provide API credentials | Secret + secure secret delivery | Access control and workload injection | Do not store actual credentials in Git |
| Persist files after Pod replacement | PVC | Portable storage claim | emptyDir is temporary |
| Give a workload Kubernetes API access | ServiceAccount + Role + RoleBinding | Namespaced least privilege | ClusterRoleBinding only when cluster-wide scope necessary |
| Cap resources for a namespace | ResourceQuota | Aggregate budgets | LimitRange for per-container defaults/bounds |
| Scale number of replicas | HPA | Metric-based horizontal scaling | Metrics Server/custom metrics setup required |
| Right-size requests | VPA (add-on) | Resource recommendations | Auto-updates can conflict with CPU HPA |
| Protect availability during drain | PodDisruptionBudget | Controls voluntary eviction | Cannot prevent node or infrastructure failures |
| Require special Node labels | nodeSelector / nodeAffinity in Pod | Hard vs soft placement | Toleration alone never picks a Node |
| Keep two Pods on separate nodes | podAntiAffinity or topologySpreadConstraints | Reduce shared-failure exposure | Prefer soft constraints for tiny labs |
| Allow scheduling on a tainted Node | tolerations in Pod | Permits a tainted Node | Combine with affinity for targeted scheduling |
| Enforce a simple admission requirement | ValidatingAdmissionPolicy + Binding | No webhook service needed | Scope tightly, test safely |
| Mutate requested Pod fields at admission | MutatingAdmissionPolicy + Binding | CEL patches in supported Kubernetes | Webhook for external logic |
| Extend the Kubernetes API | CRD + custom resource + controller | Declarative extension point | CRD alone doesn't implement business behavior |
| Customize the same YAML for dev/staging | Kustomize base and overlays | Native declarative patches | Helm for reusable templated apps and releases |

## Short comparisons

### Pod vs ReplicaSet vs Deployment
Pod is a running execution unit. ReplicaSet keeps a count of Pods. Deployment manages ReplicaSets for updates/rollback. **For most stateless apps, choose Deployment.**

### Deployment vs StatefulSet vs DaemonSet
Deployment handles interchangeable replicas; StatefulSet gives stable ordered identities and per-replica storage; DaemonSet follows eligible Nodes.

### Service vs Ingress vs Gateway API
Service chooses Pod endpoints and offers a stable endpoint. Ingress defines HTTP routing and needs an Ingress controller. Gateway API separates infrastructure (`GatewayClass`, `Gateway`) from routes (`HTTPRoute`, etc.) and also needs compatible controllers/CRDs.

### ConfigMap vs Secret
Neither should contain production credentials in plain Git. ConfigMap is for non-sensitive values. Secret objects are base64-encoded at the API representation; that is **not encryption**. Enable encryption at rest, RBAC and secure secret delivery for real environments.

### HPA vs VPA vs Cluster Autoscaler
HPA changes Pod replica count. VPA recommends/adjusts per-Pod requests. Cluster Autoscaler (or provider node autoscaling) adds/removes Nodes and is usually a controller/provider feature, not a manifest Kind in core Kubernetes.

### nodeSelector vs affinity vs tolerations
- `nodeSelector` = exact required Node labels.
- `nodeAffinity` = hard or preferred matching Node labels.
- `podAffinity` / `podAntiAffinity` = prefer/require co-location or separation from *other Pods*.
- `tolerations` = permission to use Nodes with particular taints (never a placement requirement).

### Probes
`startupProbe` allows slow initialization; `readinessProbe` controls traffic eligibility; `livenessProbe` triggers restart of unhealthy containers. They are **fields inside containers**.

### Blue/Green vs Canary
Blue/Green maintains two releases and switches selectors/routing; canary introduces limited candidate capacity/traffic. Pod-count balancing is an approximation, not guaranteed exact percentage. Use Gateway/mesh/controller weighted routing for enforceable 90/10 policies.
