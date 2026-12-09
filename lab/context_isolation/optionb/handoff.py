"""Option B structured handoff (Agent 2). Replaces free-text peer notes.

A handoff is JSON with a fixed schema: typed facts only (integers, hashes, short
identifiers without spaces), no prose. validate() returns a list of errors;
an empty list means the handoff may enter an experimental context.
The token denylist is defence in depth only; the structure is the control.
"""
import json
import re
import sys

KEYS = {'schema', 'task_id', 'from_execution', 'step_done', 'facts', 'next'}
NEXT = {'continue', 'stop', 'needs_review', 'needs_owner'}
ID = re.compile(r'[a-z0-9][a-z0-9-]{1,59}')
FACT_KEY = re.compile(r'[a-z][a-z0-9_]{0,29}')
FACT_STR = re.compile(r'[0-9a-f]{12,64}|[A-Za-z0-9_.:/#-]{1,80}')
DENY = re.compile(r'ISO-[0-9A-F]{12}|eesa-r\d|hypothes|inconclusive|research[_ -]card', re.I)


def validate(h):
    err = []
    if not isinstance(h, dict) or set(h) != KEYS:
        return [f'keys must be exactly {sorted(KEYS)}']
    if h['schema'] != 'lab-handoff-1':
        err.append('schema must be lab-handoff-1')
    for k in ('task_id', 'from_execution'):
        if not (isinstance(h[k], str) and ID.fullmatch(h[k])):
            err.append(f'{k} must be a short lowercase id')
    if not (isinstance(h['step_done'], int) and not isinstance(h['step_done'], bool) and 0 <= h['step_done'] < 100):
        err.append('step_done must be an int 0..99')
    if h['next'] not in NEXT:
        err.append(f'next must be one of {sorted(NEXT)}')
    f = h['facts']
    if not isinstance(f, dict) or len(f) > 20:
        err.append('facts must be an object with at most 20 entries')
    else:
        for k, v in f.items():
            if not FACT_KEY.fullmatch(k):
                err.append(f'bad fact key {k!r}')
            if isinstance(v, bool) or not isinstance(v, (int, str)):
                err.append(f'fact {k} must be int or short token')
            elif isinstance(v, str) and not FACT_STR.fullmatch(v):
                err.append(f'fact {k} is not a hash or short token (no prose)')
    if DENY.search(json.dumps(h)):
        err.append('restricted token present')
    return err


if __name__ == '__main__':
    errs = validate(json.load(open(sys.argv[1])))
    print(json.dumps({'valid': not errs, 'errors': errs}))
    sys.exit(1 if errs else 0)
