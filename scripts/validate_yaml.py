#!/usr/bin/env python3
"""Syntax + basic semantic guardrails. Does NOT replace server-side Kubernetes validation."""
from pathlib import Path
import sys
import yaml
ROOT = Path(__file__).resolve().parents[1]
files = sorted(p for p in list(ROOT.rglob('*.yaml')) + list(ROOT.rglob('*.yml')) if '.github' not in p.relative_to(ROOT).parts)
errors=[]
for path in files:
    try:
        docs=list(yaml.safe_load_all(path.read_text(encoding='utf-8')))
        if not docs or all(doc is None for doc in docs):
            errors.append(f'{path}: no manifest')
        for idx,doc in enumerate(docs, 1):
            if doc is None: continue
            if not isinstance(doc,dict):
                errors.append(f'{path} document {idx}: not mapping'); continue
            kind=doc.get('kind')
            if not doc.get('apiVersion') or not kind:
                errors.append(f'{path} document {idx}: missing apiVersion/kind')
            if kind != 'Kustomization' and not doc.get('metadata',{}).get('name'):
                errors.append(f'{path} document {idx}: missing metadata.name')
            if kind in ('Deployment','ReplicaSet','StatefulSet','DaemonSet'):
                selector=doc.get('spec',{}).get('selector',{}).get('matchLabels',{})
                template_labels=doc.get('spec',{}).get('template',{}).get('metadata',{}).get('labels',{})
                for key,val in selector.items():
                    if template_labels.get(key)!=val:
                        errors.append(f'{path}: selector {key} does not match Pod template labels')
    except Exception as exc:
        errors.append(f'{path}: {exc}')
print(f'Checked {len(files)} YAML files')
for err in errors:
    print('ERROR:',err,file=sys.stderr)
if errors:
    sys.exit(1)
print('PASS: Syntax and basic manifest consistency checks')
print('NOTE: kubectl server-side dry-run and actual controller prerequisites are not validated.')
