# Kubernetes Manifests — Beginner → Advanced → Production

A practical, **GitHub-ready, training-friendly** Kubernetes YAML library with **124 YAML files**, **65 distinct Kubernetes API kinds** (including optional CRDs), service variants, scheduling/security patterns, and five guided labs. Includes 33 `REFERENCE/LEGACY` templates, which should not be blindly applied.

> ✅ Target: **Kubernetes fundamentals → hands-on demos → CKA study → production awareness.**
> ⚠️ Not every file is meant to be applied: this repository intentionally includes admin-only manifests, legacy shapes, optional CRDs, and non-functional placeholders for learning. **Never** bulk-apply the repo.

## Quick start (Linux, macOS, PowerShell)

1. Point `kubectl` to a disposable practice cluster. Confirm the context:

```bash
kubectl config current-context
kubectl get nodes -o wide
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl apply -f 02-workloads/deployment.yaml
kubectl rollout status deployment/web-deployment -n k8s-lab
kubectl apply -f 03-services/service-clusterip.yaml
kubectl get deployments,pods,services -n k8s-lab
kubectl port-forward -n k8s-lab service/web-clusterip 8080:80
```

2. Open `http://localhost:8080` (or `curl http://localhost:8080` in a separate shell). Press **Ctrl+C** to stop port-forward.
3. Continue with [**Project 01**](projects/01-nginx-basic/README.md).

```bash
# Clean up only the objects in this mini demo:
kubectl delete -f 03-services/service-clusterip.yaml
kubectl delete -f 02-workloads/deployment.yaml
```

**Do not use `kubectl apply -R -f .`** — a number of files are advanced teaching references or require specific add-ons. The default practice namespace is **`k8s-lab`**. Only delete the namespace after reviewing and saving any PVC-backed data.

## Choose the right object

**Start with [Which Object When?](docs/WHICH-OBJECT-WHEN.md)** — a decision guide for selecting Deployment vs StatefulSet vs DaemonSet, ClusterIP vs NodePort vs LoadBalancer, networking, storage, RBAC, autoscaling and scheduling.

## Organized YAML examples

| # | Topic | YAML files | Details |
|---:|---|---:|---|
| 01 | [Namespaces and Pods](01-namespace-and-pods/README.md) | 10 | [Folder](01-namespace-and-pods/) |
| 02 | [Controllers and workloads](02-workloads/README.md) | 8 | [Folder](02-workloads/) |
| 03 | [Kubernetes Services](03-services/README.md) | 7 | [Folder](03-services/) |
| 04 | [Ingress and network security](04-networking/README.md) | 5 | [Folder](04-networking/) |
| 05 | [ConfigMaps, Secrets and config injection](05-configmaps-and-secrets/README.md) | 7 | [Folder](05-configmaps-and-secrets/) |
| 06 | [Persistent and ephemeral volumes](06-storage/README.md) | 6 | [Folder](06-storage/) |
| 07 | [Identity and Kubernetes RBAC](07-rbac/README.md) | 6 | [Folder](07-rbac/) |
| 08 | [Quota, LimitRange and resource limits](08-resource-management/README.md) | 5 | [Folder](08-resource-management/) |
| 09 | [HPA, VPA and KEDA](09-autoscaling/README.md) | 3 | [Folder](09-autoscaling/) |
| 10 | [Taints, affinities and priorities](10-scheduling/README.md) | 10 | [Folder](10-scheduling/) |
| 11 | [Disruption budgets and shutdown](11-high-availability/README.md) | 2 | [Folder](11-high-availability/) |
| 12 | [Validating/mutating admission policies and webhooks](12-admission-policies/README.md) | 8 | [Folder](12-admission-policies/) |
| 13 | [Gateway API modern networking](13-gateway-api/README.md) | 9 | [Folder](13-gateway-api/) |
| 14 | [CRDs, custom resources and API aggregation](14-custom-resources/README.md) | 3 | [Folder](14-custom-resources/) |
| 15 | [CSI and snapshots](15-advanced-storage/README.md) | 6 | [Folder](15-advanced-storage/) |
| 16 | [Blue/green and canary rollout](16-deployment-strategies/README.md) | 6 | [Folder](16-deployment-strategies/) |
| 17 | [Production-oriented templates](17-production-examples/README.md) | 6 | [Folder](17-production-examples/) |
| 18 | [Lease, events and control-plane objects](18-cluster-internals/README.md) | 7 | [Folder](18-cluster-internals/) |
| 19 | [Reusable manifests for dev/staging](19-kustomize/README.md) | 7 | [Folder](19-kustomize/) |

## Guided practice projects

| Project | What you build | Suggested environment |
|---|---|---|
| [01 — Nginx and ClusterIP](projects/01-nginx-basic/README.md) | Deployment, Service, port-forward, scale | Any cluster |
| [02 — Frontend / Backend](projects/02-frontend-backend/README.md) | Two-tier app, DNS, NetworkPolicy | CNI with policy support |
| [03 — PostgreSQL StatefulSet](projects/03-postgresql-statefulset/README.md) | PVC, headless DNS, Secret, DB persistence | Cluster with default StorageClass |
| [04 — RBAC and Configuration](projects/04-rbac-and-configuration/README.md) | ServiceAccount, Role, RoleBinding, Secret, ConfigMap | Any cluster with RBAC rights |
| [05 — Production Readiness](projects/05-production-readiness/README.md) | PDB, probes, HPA, network isolation | Metrics + multiple schedulable nodes preferred |

**Deployment strategy lab:** [Blue/Green and Canary walkthrough](16-deployment-strategies/BLUEGREEN-CANARY-LAB.md).  
**Multi-environment lab:** [Kustomize dev and staging](19-kustomize/README.md).

## Compatibility and safety flags

| Label in folder READMEs | What it means |
|---|---|
| **LAB** | A regular example, usually apply after setting up its named dependencies |
| **OPTIONAL** | Requires controller, API extension, metrics or other additional setup |
| **ADMIN** | Cluster-wide or security-sensitive — use isolated admin-approved labs |
| **REFERENCE** | Has fake addresses, placeholders or missing provider/controller — read and adapt, do not blindly apply |
| **LEGACY** | Included to recognize obsolete/older configurations; prefer modern alternatives |

The **Node** manifest does not create a VM. Similarly, **GatewayClass**, **IngressClass**, **CSIDriver** and API aggregation objects need actual controllers/runtime integrations. **VolumeSnapshot/VPA/KEDA/Gateway API** are add-ons/CRDs in many clusters. **Kustomization** is not a Kubernetes API kind.

`MutatingAdmissionPolicy` and its binding example target Kubernetes **v1.36+** stable API; older clusters may expose a beta version only with feature gates. Consult your cluster API rather than changing apiVersion blindly.

## Recommended learning order

1. Namespace → Pod → Deployment → Services → ConfigMap/Secret → probes
2. StatefulSet/PVC → Jobs/CronJobs → DaemonSet → Ingress/NetworkPolicy
3. RBAC → requests/limits → Quotas → HPA → scheduling → PDB
4. Kustomize → Blue/Green/Canary → production checks
5. Admission policies → Gateway API → CRDs/operators → CSI/storage internals

## Learn more

- [YAML fields explained](docs/YAML-FIELDS.md)
- [Which object when](docs/WHICH-OBJECT-WHEN.md)
- [Compatibility: kind / iximiuz / GKE Standard / Autopilot](docs/ENVIRONMENTS.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Kubernetes official API reference](https://kubernetes.io/docs/reference/kubernetes-api/)
- [Kubernetes official workloads documentation](https://kubernetes.io/docs/concepts/workloads/controllers/)
- [Kubernetes admission policy docs](https://kubernetes.io/docs/reference/access-authn-authz/mutating-admission-policy/)
- [Gateway API official docs](https://gateway-api.sigs.k8s.io/)

## YAML check and GitHub Actions CI

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_yaml.py
```

This validates YAML parsing and basic selector/Pod-template consistency, **not** Kubernetes OpenAPI schemas, addon compatibility, permissions, or connectivity. For a supported manifest, prefer `kubectl apply --dry-run=server -f PATH` against your actual practice cluster before using `kubectl apply`.

`.github/workflows/validate-yaml.yml` runs the syntax check on GitHub pushes and pull requests.

## Upload to GitHub

Create an empty repository named **`kubernetes-yaml-examples`** in your GitHub account. In PowerShell (run from the extracted folder):

```powershell
git init
git add .
git commit -m "Add Kubernetes YAML examples and training labs"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/kubernetes-yaml-examples.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username. If this repository already exists, use its URL and check its current branch before pushing. GitHub may request browser/device authentication via your configured credential manager.

## Contributions and security

Examples are designed for education. Production requires pinned image digests, secret management, IAM/RBAC review, security policies, budgets, backup and restore plans, and testing with the platform's supported API versions. **Do not commit real credentials, private keys or kubeconfig files.**

Licensed under MIT; see [LICENSE](LICENSE).
