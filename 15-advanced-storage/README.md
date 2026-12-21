# 15 Advanced Storage

This folder has **6 YAML files**. Read each entry below before applying anything. Every resource example declares when it is useful, required setup, and key fields. A `reference` file is intentionally **not** runnable as-is.

| Manifest | Kind | Safety / compatibility |
|---|---|---|
| [`csidriver-reference.yaml`](csidriver-reference.yaml) | `CSIDriver` | **REFERENCE** |
| [`csinode-reference.yaml`](csinode-reference.yaml) | `CSINode` | **REFERENCE** |
| [`volumeattachment-reference.yaml`](volumeattachment-reference.yaml) | `VolumeAttachment` | **REFERENCE** |
| [`volumesnapshot-optional.yaml`](volumesnapshot-optional.yaml) | `VolumeSnapshot` | **OPTIONAL** |
| [`volumesnapshotclass-reference.yaml`](volumesnapshotclass-reference.yaml) | `VolumeSnapshotClass` | **REFERENCE** |
| [`volumesnapshotcontent-reference.yaml`](volumesnapshotcontent-reference.yaml) | `VolumeSnapshotContent` | **REFERENCE** |

### `csidriver-reference.yaml` — CSIDriver

**What:** CSIDriver declares CSI storage driver capabilities.

**When to use:** Understand CSI drivers installed by platform operators.

**Prerequisites:** Actual CSI driver controllers and node components.

**Field-by-field highlight:** attachRequired determines whether Kubernetes orchestrates attachment.

**Important:** This will not install a storage driver.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `csinode-reference.yaml` — CSINode

**What:** CSINode records CSI driver information per node.

**When to use:** Diagnose driver registrations and node topology.

**Prerequisites:** CSI driver/operator and real node.

**Field-by-field highlight:** Use kubectl get csinode -o yaml for real observations.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `volumeattachment-reference.yaml` — VolumeAttachment

**What:** VolumeAttachment represents an attachment request for a CSI PV.

**When to use:** Storage troubleshooting and attach/detach understanding.

**Prerequisites:** CSI driver and actual PersistentVolume/Node.

**Field-by-field highlight:** CSI attacher creates/updates status; manually applying can interfere with storage.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `volumesnapshot-optional.yaml` — VolumeSnapshot

**What:** VolumeSnapshot requests a point-in-time snapshot of a PVC.

**When to use:** Backups/cloning on compatible CSI storage.

**Prerequisites:** Snapshot CRDs/controller, snapshot-compatible CSI driver and pvc-dynamic.yaml.

**Field-by-field highlight:** source references PVC; volumeSnapshotClassName selects provider snapshot behavior.

**Important:** Snapshots can incur cloud costs and require CSI snapshot support.

**Apply/inspect/clean up** (run from repository root, after prerequisites):

```bash
kubectl apply -f 15-advanced-storage/volumesnapshot-optional.yaml
kubectl get volumesnapshot demo-volume-snapshot -n k8s-lab
kubectl delete -f 15-advanced-storage/volumesnapshot-optional.yaml
```

### `volumesnapshotclass-reference.yaml` — VolumeSnapshotClass

**What:** VolumeSnapshotClass selects snapshotting driver and cleanup.

**When to use:** Provision snapshot requests through a CSI driver.

**Prerequisites:** Snapshot CRDs/controller and real CSI snapshot driver.

**Field-by-field highlight:** driver must match CSI driver; deletionPolicy controls whether snapshot object deletion removes backing snapshot.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

### `volumesnapshotcontent-reference.yaml` — VolumeSnapshotContent

**What:** VolumeSnapshotContent models a snapshot in storage backend.

**When to use:** Understand snapshot lifecycle and binding.

**Prerequisites:** Real pre-existing snapshot handle; installed snapshotter and class.

**Field-by-field highlight:** snapshotHandle identifies underlying CSI snapshot; do not invent values in production.

**Execution:** Read/adjust as a teaching template; **do not apply blindly**. Verify provider/controller/legacy behavior first.

## What to check if it fails

1. Use `kubectl describe` on the resource and check Events. 2. Confirm namespaces, selectors, CRDs, controller and storage dependencies. 3. Consult [`Troubleshooting`](../docs/TROUBLESHOOTING.md).
