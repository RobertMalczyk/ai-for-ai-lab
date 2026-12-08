"""Context Isolation V1 POC, T07/T08 (Agent 2). Isolated temp directory only.

Reuses the runtime's own synthetic test fixture (tests/test_external_experience.py)
to build a throwaway EESA store whose single approved card is the real proposed
R03 text, then calls the controlled interface (Store.prepare) in shadow and in
advisory mode and checks what an experimental context would receive. Nothing is
written to the production lab/external_experience/ journals.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'tests')]
import test_external_experience as tee  # noqa: E402

r03 = json.loads((ROOT / 'lab/external_experience/cards.jsonl').read_text().splitlines()[0])['content']


def build(mode):
    case = tee.EESATest('test_disabled_readonly_no_receipt')
    case.setUp()
    real_card = case.card

    def card(approved=True, size=0):
        manifest = real_card(approved)
        for row in case.rows['cards']:
            row['content'] = dict(r03)
            row['content_sha256'] = tee.ee.digest(row['content'])
        rid = case.rows['cards'][-1]['revision_id']
        return {rid: case.rows['cards'][-1]['content_sha256']}
    case.card = card
    hour = 168 if mode == 'advisory' else 95
    store = case.ready(hour, mode=mode)
    out = case.prepare(store, case.request(hour, scope_tags=list(r03['scope_tags'])))
    receipt = tee.ee.Store(case.root).rows['assessments'][-1]['result']
    out = dict(out, _receipt_eligible=receipt.get('eligible_cards'), _receipt_diagnosis=receipt.get('diagnosis'))
    case.doCleanups()
    return out


def check(out):
    receipt = {k: out.pop(k) for k in ('_receipt_eligible', '_receipt_diagnosis')}
    text = json.dumps(out, ensure_ascii=False)
    return {'context_chars': len(out.get('context', '')),
            'card_title_in_payload': r03['title'] in text,
            'card_observation_in_payload': r03['observation'][:60] in text,
            'diagnosis_key_in_payload': 'diagnosis' in out,
            'payload_keys': sorted(out), 'observer_receipt': receipt}


if __name__ == '__main__':
    before = {p.name: p.read_bytes() for p in (ROOT / 'lab/external_experience').glob('*.json*')}
    res = {m: check(build(m)) for m in ('shadow', 'advisory')}
    after = {p.name: p.read_bytes() for p in (ROOT / 'lab/external_experience').glob('*.json*')}
    res['production_journals_unchanged'] = before == after
    res['T07_shadow_pass'] = (not res['shadow']['card_title_in_payload'] and not res['shadow']['card_observation_in_payload']
                              and res['shadow']['context_chars'] == 0 and not res['shadow']['diagnosis_key_in_payload'])
    res['T08_advisory_pass'] = (res['advisory']['card_title_in_payload'] and 0 < res['advisory']['context_chars'] <= 1200)
    print(json.dumps(res, indent=1))
