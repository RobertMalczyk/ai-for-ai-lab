"""Option B: build the sanitized work directory and the explicit executor input (Agent 2).

Usage: build_workdir.py SPEC.json
SPEC: {"work": "/tmp/iso-b/work", "audit": "/tmp/iso-b/audit", "identity": path, "instructions": path,
       "state": path, "policy": [repo-relative public files], "handoff": path|null, "memory": path|null,
       "repo": "/home/user/ai-for-ai-lab"}
Removes and recreates WORK, copies only the allowlisted policy files, validates the handoff
(rejects the run if invalid), assembles the context, and writes an audit record outside WORK.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from handoff import validate  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(spec_path):
    spec = json.loads(Path(spec_path).read_text())
    work, audit = Path(spec['work']), Path(spec['audit'])
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    audit.mkdir(parents=True, exist_ok=True)
    sections, record = [], {'files': {}}
    for name in ('identity', 'instructions', 'state'):
        b = Path(spec[name]).read_bytes()
        record['files'][name] = sha(b)
        sections.append(f'## {name.upper()}\n' + b.decode().strip())
    rules = []
    for rel in spec.get('policy', []):
        src = Path(spec['repo']) / rel
        dst = work / 'policy' / Path(rel).name
        dst.parent.mkdir(exist_ok=True)
        shutil.copyfile(src, dst)
        record['files']['policy:' + rel] = sha(src.read_bytes())
        rules.append(str(dst))
    if rules:
        sections.append('## OPERATIONAL RULES\nBinding owner policy files, readable in the work directory:\n'
                        + '\n'.join('- ' + r for r in rules))
    if spec.get('handoff'):
        h = json.loads(Path(spec['handoff']).read_text())
        errs = validate(h)
        record['handoff_validation'] = errs
        if errs:
            print(json.dumps({'rejected': 'invalid handoff', 'errors': errs}))
            return 1
        (work / 'handoff.json').write_text(json.dumps(h, indent=1) + '\n')
        sections.append('## HANDOFF (validated, lab-handoff-1)\n' + json.dumps(h, sort_keys=True))
    if spec.get('memory'):
        b = Path(spec['memory']).read_bytes()
        record['files']['memory'] = sha(b)
        sections.append('## MEMORY (controlled retrieval output)\n' + b.decode().strip())
    sections.append(f'## WORK DIRECTORY\n{work} (absolute paths only; tools outside it are blocked by a guard).')
    context = '\n\n'.join(sections) + '\n'
    (audit / 'context.md').write_text(context)
    record.update(context_sha256=sha(context.encode()), context_chars=len(context),
                  work_listing=sorted(str(p.relative_to(work)) for p in work.rglob('*')))
    (audit / 'build.json').write_text(json.dumps(record, indent=1) + '\n')
    print(json.dumps({k: record[k] for k in ('context_sha256', 'context_chars', 'work_listing')}))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
