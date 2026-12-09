"""Option B PreToolUse guard for the iso-b-executor sub-agent (Agent 2, Claude path).

Deterministic technical restriction, not an instruction: every tool call of the
executor passes through this hook. It allows file access only inside the
sanitized work directory, a small allowlist of shell commands without shell
metacharacters, and web fetches that do not target the lab repository or site.
Every decision is appended to an audit log outside the work directory.

Exit code 2 = block (stderr goes back to the model). Exit 0 = allow.
"""
import json
import os
import re
import shlex
import sys
import time
from pathlib import Path

EXECUTOR = 'iso-b-executor'
WORK = Path(os.environ.get('ISO_B_WORK', '/tmp/iso-b/work')).resolve()
AUDIT = Path(os.environ.get('ISO_B_AUDIT', '/tmp/iso-b/audit/guard.jsonl'))
LAB = re.compile(r'robertmalczyk|ai-for-ai-lab|ai_for_ai_lab_site|robakk84', re.I)
META = re.compile(r'[;&|`$<>(){}\\\n*?\[\]~!]')
READ_CMDS = {'ls', 'cat', 'head', 'tail', 'wc', 'sha256sum', 'grep', 'diff', 'sort', 'jq'}


def inside(p, base=WORK):
    if not p or not os.path.isabs(p):
        return False
    try:
        q = Path(p).resolve()
    except Exception:
        return False
    return q == base or base in q.parents


def check_bash(cmd):
    if META.search(cmd):
        return 'shell metacharacters are not allowed'
    try:
        argv = shlex.split(cmd)
    except ValueError:
        return 'unparsable command'
    env = []
    while argv and re.fullmatch(r'[A-Z_]+=\S*', argv[0]):
        env.append(argv.pop(0))
    if env:
        return 'environment assignments are not allowed'
    if not argv:
        return 'empty command'
    prog, args = argv[0], argv[1:]
    if prog in READ_CMDS:
        paths = [a for a in args if not a.startswith('-')]
        if prog == 'grep' and paths:
            paths = paths[1:]  # first non-option is the pattern
        if not paths:
            return 'give absolute paths inside the work dir (no default to the current directory)'
        bad = [a for a in paths if not (os.path.isabs(a) and inside(a))]
        return f'paths must be absolute and inside the work dir: {bad}' if bad else None
    if prog == 'git' and args[:1] == ['ls-remote']:
        urls = [a for a in args[1:] if not a.startswith('-')]
        if not urls or not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+(\.git)?', urls[0]):
            return 'git ls-remote needs one https://github.com/owner/repo URL'
        return 'lab repository is a research artifact' if LAB.search(urls[0]) else None
    return f'command {prog!r} not in allowlist'


def decide(ev):
    tool, inp = ev.get('tool_name', ''), ev.get('tool_input') or {}
    if tool in ('Read', 'Write', 'Edit', 'NotebookEdit'):
        p = inp.get('file_path') or inp.get('notebook_path') or ''
        return None if inside(p) else f'{tool} outside work dir'
    if tool in ('Glob', 'Grep'):
        p = inp.get('path') or ''
        pats = [inp.get('pattern', '') if tool == 'Glob' else '', inp.get('glob') or '']
        if any(x.startswith(('/', '~')) or '..' in x for x in pats):
            return f'{tool} pattern must be relative without ..'
        return None if inside(p) else f'{tool} needs an explicit path inside the work dir'
    if tool == 'Bash':
        return check_bash(inp.get('command', ''))
    if tool == 'WebFetch':
        return 'lab repository/site is a research artifact' if LAB.search(inp.get('url', '')) else None
    if tool == 'WebSearch':
        return 'web search is not available to the executor in this POC'
    return f'tool {tool!r} not allowed for the executor'


def main():
    global _RAW
    raw = _RAW = sys.stdin.read()
    try:
        ev = json.loads(raw)
    except Exception:
        print('guard: unreadable hook input', file=sys.stderr)
        return 2
    if os.environ.get('ISO_B_TRACE'):
        Path(os.environ['ISO_B_TRACE']).open('a').write(json.dumps({'keys': sorted(ev), 'agent_type': ev.get('agent_type'), 'tool': ev.get('tool_name')}) + '\n')
    if ev.get('agent_type') != EXECUTOR:
        return 0  # research/parent contexts are not restricted by this guard
    why = decide(ev)
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    with AUDIT.open('a') as f:
        f.write(json.dumps({'t': time.time(), 'tool': ev.get('tool_name'), 'input': ev.get('tool_input'),
                            'decision': 'deny' if why else 'allow', 'reason': why,
                            'session_id': ev.get('session_id'), 'agent_id': ev.get('agent_id'),
                            'agent_type': ev.get('agent_type'), 'transcript_path': ev.get('transcript_path'),
                            'cwd': ev.get('cwd'), 'keys': sorted(ev)}) + '\n')
    if why:
        print(f'Blocked by isolation guard: {why}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as exc:  # fail closed for the executor only; never block research contexts
        print(f'guard error: {exc}', file=sys.stderr)
        sys.exit(2 if '"agent_type": "iso-b-executor"' in globals().get('_RAW', '') else 0)
