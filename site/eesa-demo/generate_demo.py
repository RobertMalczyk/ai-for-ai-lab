"""Regenerate site/eesa-demo/ with the real runtime in a temp dir. DEMO data only, never production.

Run: PYTHONPATH=src python3 site/eesa-demo/generate_demo.py site/eesa-demo
"""
import json, shutil, sys, tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
from ai_for_ai_lab import external_experience as ee
S = datetime(2026, 1, 5, tzinfo=timezone.utc)
T = lambda h: (S + timedelta(hours=h)).isoformat().replace('+00:00', 'Z')
root = Path(tempfile.mkdtemp()); p = root/'lab/external_experience'; p.mkdir(parents=True); (root/'docs/demo').mkdir(parents=True)
for n in ('owner', 'owner-advisory', 'runtime-review', 'dashboard-review', 'source-review', 'peer-review'):
    (root/f'docs/demo/{n}.md').write_text('DEMO fixture: ' + n)
rows = {k: [] for k in ee.JOURNALS}
def save():
    for k, v in rows.items(): (p/f'{k}.jsonl').write_text(''.join(ee.encode(r) + '\n' for r in v))
    (p/'config.json').write_text(ee.encode({'contract_version': 'eesa-1', 'current_revision': rows['epochs'][-1]['revision_id']}))
def ep(rid, mode, h, scope, end=None, owner='docs/demo/owner.md', manifest=None, start=None):
    old = rows['epochs'][-1] if rows['epochs'] else None
    r = dict(revision_id=rid, epoch_id='eesa-demo', supersedes=old['revision_id'] if old else None, recorded_at=T(h), effective_from=T(h),
             epoch_start=start or (T(h) if mode == 'shadow' or not old else old['epoch_start']), end_at=end, mode=mode, owner_decision_ref=owner,
             approval_scope=scope, approved_manifest=manifest if manifest is not None else (old['approved_manifest'] if old else {}), manifest_sha256='',
             review_refs=[] if mode == 'disabled' else ['docs/demo/runtime-review.md', 'docs/demo/dashboard-review.md', 'docs/demo/source-review.md'],
             limits=dict(ee.LIMITS), project_state='active')
    r['manifest_sha256'] = ee.digest(r['approved_manifest']); rows['epochs'].append(r)
ep('demo-disabled', 'disabled', -48, 'implementation_only')
content = dict(title='DEMO card: invented research summary', source='DEMO source (not a real paper)', url='https://arxiv.org/abs/0000.00000',
               observation='DEMO observation.', limitations='DEMO limitations.', transfer_hypothesis='DEMO transfer hypothesis.',
               applicability='DEMO applicability.', counterexample='DEMO counterexample.', scope_tags=['selection'])
prop = dict(revision_id='demo-card-1', card_id='eesa-demo-card', supersedes=None, recorded_at=T(-40), actor='agent1', status='proposed', origin='external_research',
            visibility='public', content=content, content_sha256=ee.digest(content), reviewer=None, review_ref=None, checked_at=None)
appr = dict(prop, revision_id='demo-card-1a', supersedes='demo-card-1', recorded_at=T(-39), actor='agent2', status='approved', reviewer='agent2', review_ref='docs/demo/source-review.md', checked_at=T(-39))
c2 = dict(content, title='DEMO card that stays proposed'); prop2 = dict(prop, revision_id='demo-card-2', card_id='eesa-demo-card-two', content=c2, content_sha256=ee.digest(c2), recorded_at=T(-38))
rows['cards'] += [prop, appr, prop2]
ep('demo-shadow', 'shadow', 0, 'shadow_start', end=T(96), manifest={'demo-card-1a': appr['content_sha256']})
save()
def ob(i, h, agent, disp, kind='opportunity_checked', **kw):
    ref = f'docs/demo/evidence-{i}.md'; (root/ref).write_text('DEMO evidence ' + str(i))
    o = dict(event_id=f'demo-o{i}', supersedes=None, occurred_at=T(h), recorded_at=T(h), agent=agent, kind=kind, observation_key=f'demo-case-{i}',
             evidence_refs=[ref], source_class='real_work', gate_result='eligible', disposition=disp, reviewer=None, review_ref=None,
             window_start=None, window_end=None, coverage='not_applicable', progress_scope='not_applicable')
    o.update(kw)
    with patch.object(ee, 'now', return_value=T(h)): ee.Store(root).append('observations', o)
    return o
ob(1, 3, 'agent1', 'no_candidate'); ob(2, 27, 'agent2', 'waiting_external', source_class='existing_increment'); ob(3, 30, 'agent2', 'no_candidate', source_class='fallback')
for a in ee.AGENTS:
    ob('cov-' + a, 79, a, 'not_applicable', kind='coverage', source_class='coverage', window_start=T(0), window_end=T(79), coverage='known', evidence_refs=['docs/demo/peer-review.md'])
cur = ob(4, 79.5, 'agent1', 'candidate_found', source_class='actual_use')
for a in ee.AGENTS:
    ob('cov2-' + a, 80, a, 'not_applicable', kind='coverage', source_class='coverage', window_start=T(0), window_end=T(80), coverage='known', evidence_refs=['docs/demo/peer-review.md'])
req = dict(assessment_id='demo-assessment-1', agent='agent1', session_id='demo-session', decision_id=None, as_of=T(80), opportunity_key='demo-case-4',
           evidence_refs=cur['evidence_refs'], gate_result='eligible', genuine_opportunity=True, scope_tags=['selection'], context_key='demo-ctx', project_state='active')
with patch.object(ee, 'now', return_value=T(80)): print(ee.Store(root).prepare(req))
out = dict(outcome_id='demo-outcome-1', assessment_id='demo-assessment-1', supersedes=None, recorded_at=T(81), actor='agent1', chosen_action='DEMO: continued the planned task',
           alternative='none considered', reason='DEMO: nothing was shown in shadow', applicability='not_exposed', acknowledged=False, evidence_refs=['docs/demo/peer-review.md'],
           decision_id=None, status='pending', cost={'value': None, 'unit': None}, reviewer=None, review_ref=None, rubric=None, confounders='DEMO: shared history')
with patch.object(ee, 'now', return_value=T(81)): ee.Store(root).append('outcomes', out)
st = ee.Store(root); print(st.calculate(dict(req, assessment_id='x'))['diagnosis'] if False else st.rows['assessments'][0]['result']['diagnosis'])
dst = Path(sys.argv[1]); dst.mkdir(parents=True, exist_ok=True)
for f in p.glob('*.json*'): shutil.copy(f, dst/f.name)
print(json.dumps(st.metrics(T(82))))
