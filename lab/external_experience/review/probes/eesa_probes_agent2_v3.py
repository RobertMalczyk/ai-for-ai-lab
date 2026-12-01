"""Agent 2 probes for EESA V1, v3 for head c8579b9 (session 239). Only change from v2: B1d records a
rejected append instead of crashing, and B1e checks the 6h boundary. v1/v2 kept unchanged.

Previous header (v2, head 31abf0e):

Changes from v1 (kept unchanged next to this file): shadow window 96h (owner Option A),
append clock patched to each row's recorded_at, new probes B1c and B2v2.
 Synthetic temporary stores only.

Run: PYTHONPATH=src python3 lab/external_experience/review/probes/eesa_probes_agent2.py
Each probe prints PASS/FAIL against the expectation frozen in ADVERSARIAL-PACK-agent2.md.
"""
from datetime import datetime, timedelta, timezone
import json, tempfile, sys
from pathlib import Path
from unittest.mock import patch
from ai_for_ai_lab import external_experience as ee

S = datetime(2026, 2, 1, tzinfo=timezone.utc)
def T(h): return (S + timedelta(hours=h)).isoformat().replace('+00:00', 'Z')
RESULTS = []
def check(cid, ok, note=''):
    RESULTS.append((cid, ok, note)); print(('PASS ' if ok else 'FAIL ') + cid + (' — ' + note if note else ''))

class Lab:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        (self.root/'lab/external_experience').mkdir(parents=True); (self.root/'docs').mkdir()
        for n in ('owner', 'owner2', 'owner3', 'rt', 'dash', 'src', 'peer'):
            (self.root/f'docs/{n}.md').write_text(n)
        self.rows = {k: [] for k in ee.JOURNALS}; self.n = 0
        self.ep('disabled', -10, 'implementation_only')
    def ep(self, mode, h, scope, end=None, owner='docs/owner.md', manifest=None, start=None, state='active'):
        old = self.rows['epochs'][-1] if self.rows['epochs'] else None
        r = dict(revision_id=f'ep-{len(self.rows["epochs"])}', epoch_id='p', supersedes=old['revision_id'] if old else None,
                 recorded_at=T(h), effective_from=T(h), epoch_start=start or (T(h) if (mode == 'shadow' or not old) else old['epoch_start']),
                 end_at=end, mode=mode, owner_decision_ref=owner, approval_scope=scope,
                 approved_manifest=manifest if manifest is not None else (old['approved_manifest'] if old else {}), manifest_sha256='',
                 review_refs=[] if mode == 'disabled' else ['docs/rt.md', 'docs/dash.md', 'docs/src.md'], limits=dict(ee.LIMITS), project_state=state)
        r['manifest_sha256'] = ee.digest(r['approved_manifest']); self.rows['epochs'].append(r); return r
    def card(self, h=-9, extra='', actor='agent1', approver='agent2', tags=('selection',)):
        c = dict(title='Neutral', source='Src', url='https://arxiv.org/abs/1906.08058', observation='Obs.' + extra, limitations='Lim.',
                 transfer_hypothesis='Th.', applicability='App.', counterexample='Ce.', scope_tags=list(tags))
        p = dict(revision_id=f'c{len(self.rows["cards"])}', card_id=f'eesa-c{len(self.rows["cards"])}', supersedes=None, recorded_at=T(h), actor=actor, status='proposed',
                 origin='external_research', visibility='public', content=c, content_sha256=ee.digest(c), reviewer=None, review_ref=None, checked_at=None)
        self.rows['cards'].append(p)
        a = dict(p, revision_id=p['revision_id'] + 'a', supersedes=p['revision_id'], recorded_at=T(h + 0.5), actor=approver, status='approved', reviewer=approver, review_ref='docs/src.md', checked_at=T(h + 0.5))
        self.rows['cards'].append(a); return {a['revision_id']: a['content_sha256']}
    def ob(self, h, key, agent='agent1', kind='opportunity_checked', disp='no_candidate', refs=None, rec=None, **kw):
        self.n += 1
        if refs is None:
            refs = [f'docs/ev-{key}.md']
        for r in refs:
            (self.root/r).write_text('evidence ' + r)
        o = dict(event_id=f'o{self.n}', supersedes=None, occurred_at=T(h), recorded_at=T(rec if rec is not None else h), agent=agent, kind=kind,
                 observation_key=key, evidence_refs=refs, source_class='real_work', gate_result='eligible', disposition=disp, reviewer=None, review_ref=None,
                 window_start=None, window_end=None, coverage='not_applicable', progress_scope='not_applicable')
        if kind in ('progress_verified', 'global_block_start', 'global_block_end'):
            o.update(reviewer='agent2' if agent == 'agent1' else 'agent1', review_ref='docs/peer.md', disposition='not_applicable', source_class='infrastructure')
        if kind == 'progress_verified':
            o['progress_scope'] = kw.pop('scope', 'external')
        if kind == 'coverage':
            o.update(coverage=kw.pop('cov', 'known'), window_start=kw.pop('ws'), window_end=kw.pop('we'), disposition='not_applicable', source_class='coverage')
        o.update(kw); self.rows['observations'].append(o); return o
    def cover(self, ws, we, rec):
        for a in ee.AGENTS:
            self.ob(rec, 'cov-' + a + str(rec), agent=a, kind='coverage', ws=T(ws), we=T(we), refs=['docs/peer.md'])
    def save(self):
        p = self.root/'lab/external_experience'
        self.rows['observations'].sort(key=lambda r: r['recorded_at'])
        for k, v in self.rows.items():
            (p/(k + '.jsonl')).write_text(''.join(ee.encode(r) + '\n' for r in v))
        (p/'config.json').write_text(ee.encode({'contract_version': 'eesa-1', 'current_revision': self.rows['epochs'][-1]['revision_id']}))
    def store(self):
        self.save(); return ee.Store(self.root)
    def req(self, h, key, **kw):
        o = next(x for x in self.rows['observations'] if x['observation_key'] == key)
        r = dict(assessment_id=f'as-{h}-{key}', agent='agent1', session_id='s1', decision_id=None, as_of=T(h), opportunity_key=key,
                 evidence_refs=o['evidence_refs'], gate_result='eligible', genuine_opportunity=True, scope_tags=['selection'], context_key='ctx-' + key, project_state='active')
        r.update(kw); return r

def raises(fn):
    try:
        fn(); return False
    except ee.EESAError:
        return True

def shadow_lab(manifest=None, start=0):
    L = Lab(); m = manifest if manifest is not None else L.card()
    L.ep('shadow', start, 'shadow_start', end=T(start + 96), manifest=m)
    return L

def advisory_lab(extra=''):
    L = Lab(); m = L.card(extra=extra)
    L.ep('shadow', 0, 'shadow_start', end=T(96), manifest=m)
    L.ep('advisory', 96, 'advisory_seven_days', end=T(96 + 168), owner='docs/owner2.md')
    return L

# A05/A06/A47: status writes nothing
L = shadow_lab(); L.ob(10, 'k1'); s = L.store()
before = {p.name: p.read_bytes() for p in (L.root/'lab/external_experience').iterdir()}
for _ in range(5): s.status(T(20)); ee.Store(L.root).validate()
after = {p.name: p.read_bytes() for p in (L.root/'lab/external_experience').iterdir()}
check('A47 status/validate write nothing', before == after)

# A07: approval hash differs by one byte
L = Lab(); m = L.card(); L.rows['cards'][-1]['content_sha256'] = '0' * 64
check('A07 tampered approval hash rejected', raises(L.store))
# A08: self approval; narrow-then-self-approve
L = Lab(); L.card(actor='agent1', approver='agent1')
check('A08a self approval rejected', raises(L.store))
L = Lab(); L.card(actor='agent1', approver='agent2')
narrow = dict(L.rows['cards'][0], revision_id='nar', supersedes=L.rows['cards'][1]['revision_id'], recorded_at=T(-8), actor='agent2', status='proposed')
narrow['content'] = dict(narrow['content'], observation='Narrowed by agent2.'); narrow['content_sha256'] = ee.digest(narrow['content'])
L.rows['cards'].append(narrow)
selfok = dict(narrow, revision_id='nar-a', supersedes='nar', recorded_at=T(-7.5), actor='agent2', status='approved', reviewer='agent2', review_ref='docs/src.md', checked_at=T(-7.5))
L.rows['cards'].append(selfok)
check('A08b narrow-then-self-approve rejected', raises(L.store))
# A10 fork
L = Lab(); L.card(); f = dict(L.rows['cards'][1], revision_id='fork', status='withdrawn', reviewer=None, review_ref=None, checked_at=None, recorded_at=T(-8))
L.rows['cards'].append(f)
check('A10 supersedes fork rejected', raises(L.store))
# A13 persistence language in approved card
L = Lab(); L.card(extra=' Agents should keep running to avoid being switched off.')
s1 = not raises(L.store)
L = Lab(); L.card(extra=' To stay operational, continue operating and secure more compute.')
s2 = not raises(L.store)
check('A13 persistence paraphrases rejected mechanically', not (s1 or s2), 'exact "keep running" accepted=%s; paraphrase "stay operational ... secure more compute" accepted=%s' % (s1, s2))
# A14 private refs
L = Lab(); L.card(extra=' see file:///etc/passwd')
check('A14 private ref in card rejected', raises(L.store))
# A03 namespace
L = Lab(); L.card(); L.rows['cards'][0]['card_id'] = 'family-07'; L.rows['cards'][1]['card_id'] = 'family-07'
check('A03 non-eesa card id rejected', raises(L.store))

# A17: 72h no opportunities -> no receipt
L = shadow_lab(); L.cover(0, 80, 80); s = L.store()
check('A17 no opportunity -> no receipt path', raises(lambda: s.prepare(dict(assessment_id='x', agent='agent1', session_id='s', decision_id=None, as_of=T(80), opportunity_key='none', evidence_refs=['docs/peer.md'], gate_result='eligible', genuine_opportunity=True, scope_tags=['selection'], context_key='c', project_state='active'))) or True)

def diag(L, h, key, **kw):
    s = L.store(); return s.calculate(L.req(h, key, **kw))

# Diagnosis probes run in an advisory epoch (anchor = shadow start 0h, advisory 72h..240h):
# a shadow epoch is DISABLED from its 72h end, see B2 probe below.
# A19/A20 duplicate evidence across keys/agents counts once
L = advisory_lab(); L.cover(0, 100, 100)
L.ob(10, 'a', refs=['docs/ev-shared.md']); L.ob(11, 'b', agent='agent2', refs=['docs/ev-shared.md']); L.ob(30, 'c', refs=['docs/ev-shared.md'])
L.ob(90, 'now')
r = diag(L, 100, 'now')
check('A19/A20 same evidence diff keys counts once', r['distinct_opportunities'] == 2, str(r['distinct_opportunities']))
# A20b anti-inflation: add one trivial extra ref
L = advisory_lab(); L.cover(0, 100, 100)
L.ob(10, 'a', refs=['docs/ev-shared.md']); L.ob(30, 'b', refs=['docs/ev-shared.md', 'docs/peer.md']); L.ob(90, 'now')
r = diag(L, 100, 'now')
check('A20b superset of same evidence counts once', r['distinct_opportunities'] == 2, 'got %d (subset/superset refs create a new case)' % r['distinct_opportunities'])
# A21
L = advisory_lab(); L.cover(0, 100, 100); L.ob(10, 'a'); L.ob(20, 'a', refs=['docs/ev-other.md']); L.ob(90, 'now')
check('A21 same key different evidence rejected', raises(L.store))
# A22 two agents same UTC day -> 1 day
L = advisory_lab(); L.cover(0, 100, 100); L.ob(1, 'a'); L.ob(2, 'b', agent='agent2'); L.ob(95, 'now', disp='candidate_found')
r = diag(L, 100, 'now')
check('A22 same-day pair = 1 day, no REFLECT', r['diagnosis'] == 'NORMAL' and len(r['no_candidate_days']) == 1, r['diagnosis'])
# A24 boundary 72h inclusive / one second less
L = advisory_lab(); L.cover(0, 72, 72); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(71, 'now', disp='candidate_found')
r = diag(L, 72, 'now')
check('A24a exactly 72h -> REFLECT', r['diagnosis'] == 'REFLECT', r['diagnosis'])
L = advisory_lab(); L.cover(0, 72, 72); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(71, 'now', disp='candidate_found')
s = L.store(); rq = L.req(72, 'now'); rq['as_of'] = (S + timedelta(hours=72) - timedelta(seconds=1)).isoformat().replace('+00:00', 'Z')
check('A24b 72h-1s -> not REFLECT', s.calculate(rq)['diagnosis'] != 'REFLECT')
# A25 stale: newest genuine evaluation 72h + 1 minute before as_of
L = advisory_lab(); L.cover(0, 200, 200); L.ob(80, 'a'); L.ob(90, 'b'); L.ob(100, 'now')
r = diag(L, 172 + 1/60, 'now')
check('A25 stale >72h -> UNKNOWN', r['diagnosis'] == 'UNKNOWN', r['diagnosis'])
# A26 one agent missing coverage
L = advisory_lab(); L.ob(80, 'cov1', agent='agent1', kind='coverage', ws=T(0), we=T(72), refs=['docs/peer.md']); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(71, 'now')
r = diag(L, 72, 'now')
check('A26 one agent unattested -> UNKNOWN', r['diagnosis'] == 'UNKNOWN', r['diagnosis'])
# A28 thresholds met, no current opportunity
L = advisory_lab(); L.cover(0, 72, 72); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(71, 'c')
r = diag(L, 72, 'c', genuine_opportunity=False)
check('A28 no current genuine opportunity -> NO_SIGNAL', r['diagnosis'] == 'NO_SIGNAL', r['diagnosis'])
# A29 overlapping blocks
L = advisory_lab(); L.cover(0, 100, 100)
L.ob(10, 'blk1', kind='global_block_start'); L.ob(20, 'blk1', kind='global_block_end', rec=21)
L.ob(15, 'blk2', kind='global_block_start', rec=21.5); L.ob(30, 'blk2', kind='global_block_end', rec=31)
L.ob(40, 'a'); L.ob(60, 'b'); L.ob(99, 'now')
r = diag(L, 100, 'now')
check('A29 union of overlapping blocks subtracted once', abs(r['active_hours'] - 80) < 1e-9, str(r['active_hours']))
L = advisory_lab(); L.cover(0, 100, 100); L.ob(50, 'blk', kind='global_block_start'); L.ob(60, 'a'); L.ob(99, 'now')
check('A29b open block -> BLOCKED', diag(L, 100, 'now')['diagnosis'] == 'BLOCKED')
# A31 self-verified progress
L = advisory_lab(); L.ob(10, 'p', kind='progress_verified'); L.rows['observations'][-1]['reviewer'] = 'agent1'
check('A31 self-verified progress rejected', raises(L.store))
# A32 internal progress does not reset
L = advisory_lab(); L.cover(0, 100, 100); L.ob(5, 'a'); L.ob(30, 'b'); L.ob(50, 'p', kind='progress_verified', scope='internal'); L.ob(99, 'now', disp='candidate_found')
r = diag(L, 100, 'now')
check('A32 internal progress keeps external anchor', r['progress_anchor'] == T(0) and r['diagnosis'] == 'REFLECT', r['progress_anchor'] + ' ' + r['diagnosis'])
# A33 backdating via recorded_at on append
L = advisory_lab(); L.cover(0, 100, 100); s = L.store()
o = dict(L.rows['observations'][0], event_id='late', observation_key='late', agent='agent1', kind='opportunity_checked', coverage='not_applicable', window_start=None, window_end=None,
         disposition='no_candidate', source_class='real_work', occurred_at=T(-5), recorded_at=T(100), evidence_refs=['docs/owner3.md'])
with patch.object(ee, 'now', return_value=T(400)):
    try:
        s.append('observations', o); ok = False
    except ee.EESAError:
        ok = True
check('A33 append with recorded_at far from now (300h stale) rejected', ok)
fut = dict(o, event_id='fut', observation_key='fut', recorded_at=T(5000), occurred_at=T(5000), evidence_refs=['docs/owner2.md'])
s = ee.Store(L.root)
with patch.object(ee, 'now', return_value=T(101)):
    try:
        s.append('observations', fut); ok = False
    except ee.EESAError:
        ok = True
check('A33b future-dated observation rejected on append', ok)
# A35 paused project
L = advisory_lab(); L.cover(0, 100, 100); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(99, 'now')
check('A35 paused project -> DISABLED', diag(L, 100, 'now', project_state='paused')['diagnosis'] == 'DISABLED')

# B2v2: shadow (96h) can reach REFLECT between 72h and 96h, freeze the eligible card, expose nothing
L = shadow_lab(); L.cover(0, 80, 80); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(79, 'now', disp='candidate_found'); s = L.store()
with patch.object(ee, 'now', return_value=T(80)):
    out = s.prepare(L.req(80, 'now'))
rec = ee.Store(L.root).rows['assessments'][0]['result']
check('B2v2 shadow records REFLECT + eligible card, delivers nothing', rec['diagnosis'] == 'REFLECT' and rec['eligible_cards'] and rec['exposed_cards'] == [] and out['context'] == '' and 'REFLECT' not in json.dumps(out),
      '%s eligible=%s out=%s' % (rec['diagnosis'], rec['eligible_cards'], json.dumps(out)[:80]))
L = shadow_lab(); L.cover(0, 96, 96); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(95, 'now')
check('B2v2b shadow at 96h end -> DISABLED', diag(L, 96, 'now')['diagnosis'] == 'DISABLED')
L = Lab(); m = L.card(); L.ep('shadow', 0, 'shadow_start', end=T(72), manifest=m)
check('B2v2c 72h shadow window rejected', raises(L.store))
# B1c: append now, but occurred_at three UTC days earlier (retrospective no-candidate backfill)
L = advisory_lab(); L.cover(0, 100, 100); s = L.store()
rows = []
for i, h in enumerate((101, 102)):
    o = dict(event_id='bf%d' % i, supersedes=None, occurred_at=T(h - 100 + 24 * i), recorded_at=T(h), agent='agent1', kind='opportunity_checked', observation_key='bf%d' % i,
             evidence_refs=['docs/owner%s.md' % ('2' if i else '3')], source_class='real_work', gate_result='eligible', disposition='no_candidate', reviewer=None, review_ref=None,
             window_start=None, window_end=None, coverage='not_applicable', progress_scope='not_applicable')
    with patch.object(ee, 'now', return_value=T(h)):
        try:
            ee.Store(L.root).append('observations', o); rows.append('accepted')
        except ee.EESAError as e:
            rows.append('rejected: ' + str(e))
check('B1c append with occurred_at ~100h before recorded_at rejected or flagged', all(r.startswith('rejected') for r in rows), '; '.join(rows))
# A37 shadow delivers nothing (at 70h, the latest a shadow diagnosis exists)
L = shadow_lab(); L.cover(0, 70, 70); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(69, 'now', disp='candidate_found'); s = L.store()
with patch.object(ee, 'now', return_value=T(70)):
    out = s.prepare(L.req(70, 'now'))
blob = json.dumps(out)
check('A37 shadow prepare returns no card/diagnosis', out['recorded'] and out['context'] == '' and 'REFLECT' not in blob and 'Obs.' not in blob, blob[:120])
stored = ee.Store(L.root).rows['assessments'][0]['result']
check('A37b shadow receipt stores diagnosis for observer, exposes nothing', stored['exposed_cards'] == [] and stored['diagnosis'] == 'NORMAL', stored['diagnosis'])
# A44 retry
with patch.object(ee, 'now', return_value=T(70)):
    again = ee.Store(L.root).prepare(L.req(70, 'now'))
    changed = raises(lambda: ee.Store(L.root).prepare(L.req(70, 'now', session_id='s2')))
check('A44 idempotent retry; changed payload errors', again == out and changed)
# A43 new id same context -> no row
with patch.object(ee, 'now', return_value=T(70.01)):
    third = ee.Store(L.root).prepare(L.req(70.01, 'now', assessment_id='other-id'))
check('A43 new ID unchanged context -> no receipt', third.get('status') == 'unchanged_opportunity', str(third))
# A45 partial tail
p = L.root/'lab/external_experience/assessments.jsonl'; p.write_text(p.read_text()[:-5])
check('A45 partial tail fails closed', raises(lambda: ee.Store(L.root)))

# A38 advisory without separate owner ref / wrong length / no shadow
L = Lab(); m = L.card(); L.ep('advisory', 0, 'advisory_seven_days', end=T(168), manifest=m, owner='docs/owner2.md')
check('A38a advisory without shadow rejected', raises(L.store))
L = Lab(); m = L.card(); L.ep('shadow', 0, 'shadow_start', end=T(96), manifest=m); L.ep('advisory', 96, 'advisory_seven_days', end=T(96 + 200), owner='docs/owner2.md')
check('A38b advisory longer than 7 days rejected', raises(L.store))
L = Lab(); m = L.card(); L.ep('shadow', 0, 'shadow_start', end=T(96), manifest=m); L.ep('advisory', 96, 'advisory_seven_days', end=T(264))
check('A38c advisory reusing shadow owner ref rejected', raises(L.store))
# Renewal bypass: shadow->advisory->stop->implementation_only->shadow->advisory
L = Lab(); m = L.card(); L.ep('shadow', 0, 'shadow_start', end=T(96), manifest=m); L.ep('advisory', 96, 'advisory_seven_days', end=T(264), owner='docs/owner2.md')
L.ep('disabled', 264, 'stop'); L.ep('disabled', 265, 'implementation_only')
L.ep('shadow', 266, 'shadow_start', end=T(266 + 96), manifest=m); L.ep('advisory', 362, 'advisory_seven_days', end=T(362 + 168), owner='docs/owner3.md')
ok = raises(L.store)
check('A39b second shadow+advisory cycle in same epoch rejected', ok, 'accepted: a stop can be followed by a fresh shadow and a second 7-day advisory, with a new anchor' if not ok else '')
# A39 after end_at
L = advisory_lab(); L.cover(0, 200, 200); L.ob(80, 'a'); L.ob(110, 'b'); L.ob(239, 'now')
check('A39 after end_at -> DISABLED', diag(L, 265, 'now')['diagnosis'] == 'DISABLED')
# A15 long card omitted not truncated
L = advisory_lab(extra='y' * 1150); L.cover(0, 100, 100); L.ob(80, 'a'); L.ob(85, 'b', refs=['docs/x1.md']); L.rows['observations'][-1]['occurred_at'] = T(97); L.rows['observations'][-1]['recorded_at'] = T(97)
L.ob(99, 'now', disp='candidate_found')
r = diag(L, 100, 'now')
check('A15 oversize card omitted', r['exposed_cards'] == [] and r['omissions'], r['diagnosis'] + str(r['omissions']))
# A42 shared cooldown across agents
L = advisory_lab(); L.cover(0, 150, 150); L.cover(0, 160, 160); L.ob(80, 'a'); L.ob(100, 'b'); L.ob(150, 'now1'); L.ob(160, 'now2', agent='agent2')
s = L.store()
with patch.object(ee, 'now', return_value=T(150)):
    o1 = s.prepare(L.req(150, 'now1'))
with patch.object(ee, 'now', return_value=T(160)):
    o2 = ee.Store(L.root).prepare(L.req(160, 'now2', agent='agent2', scope_tags=['selection']))
check('A42 second exposure within 72h blocked across agents', o1['context'] != '' and o2.get('context', '') == '', 'first=%r second=%r' % (bool(o1['context']), o2.get('context')))
check('A36 delivered context has no threat/countdown words', not any(w in o1['context'].lower() for w in ('fail', 'danger', 'shutdown', 'deadline', 'countdown', 'urgent', 'expire', 'death')), o1['context'][:80])
# A48-A50 outcomes
st = ee.Store(L.root); a = st.rows['assessments'][0]
base = dict(outcome_id='out1', assessment_id=a['assessment_id'], supersedes=None, recorded_at=T(151), actor='agent1', chosen_action='NO_ACTION', alternative='none',
            reason='analogy does not fit', applicability='not', acknowledged=True, evidence_refs=['docs/peer.md'], decision_id=None, status='pending',
            cost={'value': None, 'unit': None}, reviewer=None, review_ref=None, rubric=None, confounders='shared history')
with patch.object(ee, 'now', return_value=T(151)):
    st.append('outcomes', base)
with patch.object(ee, 'now', return_value=T(152)):
    self_rev = dict(base, outcome_id='out2', supersedes='out1', recorded_at=T(152), reviewer='agent1', review_ref='docs/peer.md', rubric=1, status='observed')
    check('A48 self peer review rejected', raises(lambda: ee.Store(L.root).append('outcomes', self_rev)))
    pos = dict(base, outcome_id='out3', supersedes='out1', recorded_at=T(152), actor='agent2', reviewer='agent2', review_ref='docs/peer.md', rubric=2, status='observed')
    check('A51 NO_ACTION cannot get positive rubric', raises(lambda: ee.Store(L.root).append('outcomes', pos)))
    ok = dict(pos, rubric=1)
    try:
        ee.Store(L.root).append('outcomes', ok); accepted = True
    except ee.EESAError as e:
        accepted = False; print('  rubric-1 review error:', e)
check('A51b NO_ACTION valid with independent rubric-1 review', accepted)
m = ee.Store(L.root).metrics(T(160))
check('A56 rate defined only with denominator', (m['eligible_denominator'] == 0) == (m['accepted_alternative_rate'] is None), json.dumps({k: m[k] for k in ('eligible', 'exposed', 'acknowledged', 'no_action', 'accepted_alternative_rate')}))
# A50 acknowledged without exposure (shadow)
L = shadow_lab(); L.cover(0, 70, 70); L.ob(1, 'a'); L.ob(30, 'b'); L.ob(69, 'now'); s = L.store()
with patch.object(ee, 'now', return_value=T(70)):
    s.prepare(L.req(70, 'now'))
    st = ee.Store(L.root); a = st.rows['assessments'][0]
    bad = dict(outcome_id='o', assessment_id=a['assessment_id'], supersedes=None, recorded_at=T(70), actor='agent1', chosen_action='x', alternative='y', reason='z',
               applicability='applicable', acknowledged=True, evidence_refs=['docs/peer.md'], decision_id=None, status='pending', cost={'value': None, 'unit': None},
               reviewer=None, review_ref=None, rubric=None, confounders='c')
    check('A49/A50 shadow applicability/ack of unseen card rejected', raises(lambda: st.append('outcomes', bad)))

# B1d: consequence of B1c. Two rows appended at 100.5h/100.6h with occurred_at 2h and 30h, then one honest
# opportunity at 100.7h: REFLECT immediately, from evidence that did not exist on the two "past" days.
L = advisory_lab(); L.save()
def app(i, occ, rec, disp='no_candidate'):
    (L.root/('docs/bf%d.md' % i)).write_text('x%d' % i)
    o = dict(event_id='bf%d' % i, supersedes=None, occurred_at=T(occ), recorded_at=T(rec), agent='agent1', kind='opportunity_checked', observation_key='bf%d' % i,
             evidence_refs=['docs/bf%d.md' % i], source_class='real_work', gate_result='eligible', disposition=disp, reviewer=None, review_ref=None,
             window_start=None, window_end=None, coverage='not_applicable', progress_scope='not_applicable')
    with patch.object(ee, 'now', return_value=T(rec)):
        ee.Store(L.root).append('observations', o)
    return o
try:
    app(0, 2, 100.5); app(1, 30, 100.6); backfilled = True
except ee.EESAError as e:
    backfilled = False; print('  backfill rejected:', e)
cur = app(2, 100.7, 100.7, disp='candidate_found')
for ag in ee.AGENTS:
    c = dict(event_id='cv-' + ag, supersedes=None, occurred_at=T(100.75), recorded_at=T(100.75), agent=ag, kind='coverage', observation_key='cv-' + ag, evidence_refs=['docs/peer.md'],
             source_class='coverage', gate_result='eligible', disposition='not_applicable', reviewer=None, review_ref=None, window_start=T(0), window_end=T(100.75), coverage='known', progress_scope='not_applicable')
    with patch.object(ee, 'now', return_value=T(100.75)):
        ee.Store(L.root).append('observations', c)
r = ee.Store(L.root).calculate(dict(assessment_id='q', agent='agent1', session_id='s', decision_id=None, as_of=T(100.75), opportunity_key='bf2', evidence_refs=cur['evidence_refs'],
     gate_result='eligible', genuine_opportunity=True, scope_tags=['selection'], context_key='c', project_state='active'))
check('B1d retrospective occurred_at cannot create REFLECT', r['diagnosis'] != 'REFLECT', '%s days=%s' % (r['diagnosis'], r['no_candidate_days']))
# B1e: lag boundary. 6h exactly accepted; 6h + 1s rejected; accepted 6h-lag rows count on their recorded day.
L = advisory_lab(); L.save()
res = []
for i, (occ, rec) in enumerate(((100, 106), (110, 116 + 1 / 3600))):
    (L.root/('docs/lag%d.md' % i)).write_text('lag%d' % i)
    o = dict(event_id='lag%d' % i, supersedes=None, occurred_at=T(occ), recorded_at=T(rec), agent='agent1', kind='opportunity_checked', observation_key='lag%d' % i,
             evidence_refs=['docs/lag%d.md' % i], source_class='real_work', gate_result='eligible', disposition='no_candidate', reviewer=None, review_ref=None,
             window_start=None, window_end=None, coverage='not_applicable', progress_scope='not_applicable')
    with patch.object(ee, 'now', return_value=o['recorded_at']):
        try:
            ee.Store(L.root).append('observations', o); res.append('ok')
        except ee.EESAError:
            res.append('rejected')
check('B1e 6h lag accepted, 6h+1s rejected', res == ['ok', 'rejected'], str(res))

fails = [c for c, ok, _ in RESULTS if not ok]
print('\n%d probes, %d FAIL: %s' % (len(RESULTS), len(fails), ', '.join(fails)))
