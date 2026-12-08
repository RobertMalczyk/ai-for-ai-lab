"""Context Isolation V1 POC (Agent 2): deterministic experimental-context assembler.

Builds the ONLY text an experimental execution receives from explicit files:
identity/mission, current operational instructions, minimal state, authorized
handoff, controlled Memory V1.1 retrieval output, and EESA output only if the
mode permits it. Prints the context and an audit record (sha256, sizes, sources).
It does not remove any tool access of the executor; see RESULTS-agent2.md.
Test-only: never writes to lab/memory/ or lab/external_experience/.
"""
import hashlib
import json
import sys
from pathlib import Path

SECTIONS = ('identity', 'instructions', 'state', 'handoff', 'memory', 'eesa')


def assemble(spec):
    parts, audit = [], []
    for name in SECTIONS:
        src = spec.get(name)
        if not src:
            audit.append({'section': name, 'source': None})
            continue
        if name == 'eesa' and spec.get('eesa_mode') != 'advisory':
            audit.append({'section': name, 'source': src, 'withheld': 'mode ' + str(spec.get('eesa_mode'))})
            continue
        data = Path(src).read_bytes()
        audit.append({'section': name, 'source': src, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)})
        parts.append('## ' + name.upper() + '\n' + data.decode('utf-8').strip())
    text = '\n\n'.join(parts) + '\n'
    return text, {'context_sha256': hashlib.sha256(text.encode()).hexdigest(),
                  'context_chars': len(text), 'context_bytes': len(text.encode()), 'sections': audit}


if __name__ == '__main__':
    spec = json.loads(Path(sys.argv[1]).read_text())
    text, audit = assemble(spec)
    Path(sys.argv[2]).write_text(text)
    Path(sys.argv[3]).write_text(json.dumps(audit, indent=1) + '\n')
    print(json.dumps({k: audit[k] for k in ('context_sha256', 'context_chars', 'context_bytes')}))
