# Project 03 — PostgreSQL on StatefulSet

**Goal:** Explore stable identities, headless DNS, Secrets and persistent storage.

> **DEMO ONLY:** This is one PostgreSQL replica, not a production HA database. The placeholder password is intentionally insecure. PVCs/cloud disks can incur charges and often outlive deleted StatefulSets. Do not expose this database publicly.

## Steps (repo root)

```bash
kubectl apply -f 01-namespace-and-pods/namespace.yaml
kubectl get storageclass
kubectl apply -f projects/03-postgresql-statefulset/postgres-secret.yaml
kubectl apply -f projects/03-postgresql-statefulset/postgres-headless-service.yaml
kubectl apply -f projects/03-postgresql-statefulset/postgres-statefulset.yaml
kubectl rollout status statefulset/postgres -n k8s-lab
kubectl get pods,pvc -n k8s-lab
kubectl exec -n k8s-lab postgres-0 -- psql -U academy -d academy -c 'SELECT 1;'
```

Expected: a table containing `1`. If a PVC stays `Pending`, check default StorageClass (`kubectl get sc`) and `kubectl describe pvc postgres-data-postgres-0 -n k8s-lab`.

## Persistence experiment

```bash
kubectl exec -n k8s-lab postgres-0 -- psql -U academy -d academy -c 'CREATE TABLE IF NOT EXISTS lab (id integer); INSERT INTO lab VALUES (42);'
kubectl delete pod postgres-0 -n k8s-lab
kubectl rollout status statefulset/postgres -n k8s-lab
kubectl exec -n k8s-lab postgres-0 -- psql -U academy -d academy -c 'SELECT * FROM lab;'
```

The row should survive the Pod replacement because the PVC remains mounted.

## Cleanup safely

```bash
kubectl delete -f projects/03-postgresql-statefulset/postgres-statefulset.yaml
kubectl delete -f projects/03-postgresql-statefulset/postgres-headless-service.yaml
kubectl delete -f projects/03-postgresql-statefulset/postgres-secret.yaml
kubectl get pvc -n k8s-lab
```

**Storage cleanup is separate**: decide if the test data should be destroyed. Only if you explicitly want to remove data, delete PVC `postgres-data-postgres-0`. Check the StorageClass / PV reclaim policy first; deleting PVC may delete the backing cloud disk.

---

## Manifest reference for this folder

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`postgres-secret.yaml`](postgres-secret.yaml) | `Secret` | **LAB** |
| [`postgres-headless-service.yaml`](postgres-headless-service.yaml) | `Service` | **LAB** |
| [`postgres-statefulset.yaml`](postgres-statefulset.yaml) | `StatefulSet` | **LAB** |

### `postgres-secret.yaml` — Secret

**What:** Demo-only PostgreSQL credentials.

**When to use:** Learn Secret valueFrom and database bootstrap.

**Prerequisites:** Namespace k8s-lab.

**Field-by-field highlight:** Production projects should use managed secret delivery and avoid committing real values.

**Important:** Never reuse these credentials for a public or production database.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f projects/03-postgresql-statefulset/postgres-secret.yaml
kubectl get secret postgres-demo-credentials -n k8s-lab
kubectl delete -f projects/03-postgresql-statefulset/postgres-secret.yaml
```

### `postgres-headless-service.yaml` — Service

**What:** Headless Service for stable postgres-0 DNS.

**When to use:** Discover a StatefulSet Pod by identity.

**Prerequisites:** postgres statefulset with matching app label.

**Field-by-field highlight:** postgres-0.postgres-headless.k8s-lab.svc.cluster.local resolves when ready.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f projects/03-postgresql-statefulset/postgres-headless-service.yaml
kubectl get service postgres-headless -n k8s-lab
kubectl delete -f projects/03-postgresql-statefulset/postgres-headless-service.yaml
```

### `postgres-statefulset.yaml` — StatefulSet

**What:** StatefulSet with Secret env, persistent PVC, and database probe.

**When to use:** Demo of one database replica with stable disk and identity.

**Prerequisites:** Default StorageClass, storage provisioner; secret and headless Service.

**Field-by-field highlight:** volumeClaimTemplates creates postgres-data-postgres-0; PVC survives StatefulSet deletion by default.

**Important:** Not a high-availability PostgreSQL solution and does not configure backups or operator-based failover.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f projects/03-postgresql-statefulset/postgres-statefulset.yaml
kubectl get statefulset postgres -n k8s-lab
kubectl delete -f projects/03-postgresql-statefulset/postgres-statefulset.yaml
```

