# 06 Storage

This folder has **6 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`pvc-dynamic.yaml`](pvc-dynamic.yaml) | `PersistentVolumeClaim` | **LAB** |
| [`pod-with-pvc.yaml`](pod-with-pvc.yaml) | `Pod` | **LAB** |
| [`storageclass-local-no-provisioner.yaml`](storageclass-local-no-provisioner.yaml) | `StorageClass` | **ADMIN** |
| [`pv-local-reference.yaml`](pv-local-reference.yaml) | `PersistentVolume` | **REFERENCE** |
| [`pvc-static-local-reference.yaml`](pvc-static-local-reference.yaml) | `PersistentVolumeClaim` | **REFERENCE** |
| [`pod-emptydir.yaml`](pod-emptydir.yaml) | `Pod` | **LAB** |

### `pvc-dynamic.yaml` — PersistentVolumeClaim

**What:** PVC asks Kubernetes for persistent storage.

**When to use:** Provision a disk dynamically via default StorageClass.

**Prerequisites:** Default StorageClass and storage provisioner.

**Field-by-field highlight:** accessModes and requested storage select an appropriate PV; StorageClass controls provisioning.

**Important:** Provisioned volumes may incur charges on cloud clusters.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 06-storage/pvc-dynamic.yaml
kubectl get persistentvolumeclaim demo-dynamic-pvc -n k8s-lab
kubectl delete -f 06-storage/pvc-dynamic.yaml
```

### `pod-with-pvc.yaml` — Pod

**What:** Pod mounts persistent data through a PVC.

**When to use:** Keep files after Pod replacement.

**Prerequisites:** pvc-dynamic.yaml bound first.

**Field-by-field highlight:** volumes.persistentVolumeClaim.claimName refers to PVC in same namespace.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 06-storage/pod-with-pvc.yaml
kubectl get pod persistent-writer -n k8s-lab
kubectl delete -f 06-storage/pod-with-pvc.yaml
```

### `storageclass-local-no-provisioner.yaml` — StorageClass

**What:** StorageClass describes a storage offering and binding semantics.

**When to use:** Static local volumes with carefully managed Node disks.

**Prerequisites:** Admin permissions and suitable local PVs.

**Field-by-field highlight:** no-provisioner requires admin-managed PV; WaitForFirstConsumer considers Pod scheduling before binding.

**Important:** Creating a StorageClass does not create or mount a disk.

**Execution (admin approval / isolated practice cluster only):**

```bash
kubectl apply --dry-run=server -f 06-storage/storageclass-local-no-provisioner.yaml
kubectl apply -f 06-storage/storageclass-local-no-provisioner.yaml
```

Do not do this on a shared or production cluster without reviewing the cluster-wide impact.

### `pv-local-reference.yaml` — PersistentVolume

**What:** Admin-created local PersistentVolume.

**When to use:** Learn PV and static disks on node-backed clusters.

**Prerequisites:** storageclass-local-no-provisioner.yaml, prepared local path and real node name.

**Field-by-field highlight:** PV is cluster-scoped; spec.nodeAffinity pins it to the disk-owning Node.

**Important:** Do not apply before replacing node/path. Local PV cannot follow a Pod to another Node.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `pvc-static-local-reference.yaml` — PersistentVolumeClaim

**What:** PVC for a static local PersistentVolume.

**When to use:** Practice manually managed local disk binding.

**Prerequisites:** Configured local PV, local StorageClass.

**Field-by-field highlight:** storageClassName and accessModes must match an eligible PV; binding might wait for a consumer.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `pod-emptydir.yaml` — Pod

**What:** Pod-scoped temporary storage via emptyDir.

**When to use:** Scratch space and short-lived caches.

**Prerequisites:** Namespace `k8s-lab`.

**Field-by-field highlight:** emptyDir is removed when Pod is deleted; sizeLimit does not make it persistent.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 06-storage/pod-emptydir.yaml
kubectl get pod ephemeral-data-demo -n k8s-lab
kubectl delete -f 06-storage/pod-emptydir.yaml
```

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
