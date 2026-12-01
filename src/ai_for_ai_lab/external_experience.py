"""EESA v1: offline advisory data, never authority, Memory, reward or execution.

Git review authenticates provenance; local assertions and hashes do not. All
writers must cooperate with flock; cross-clone reconciliation is a review task.
"""
import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

AGENTS = ('agent1', 'agent2')
JOURNALS = {'epochs': 'revision_id', 'cards': 'revision_id',
            'observations': 'event_id', 'assessments': 'assessment_id',
            'outcomes': 'outcome_id'}
LIMITS = {'reflect_hours': 72, 'reconsider_hours': 168, 'fresh_hours': 72,
          'cooldown_hours': 72, 'max_cards': 1, 'context_chars': 1200}
FIELDS = {
 'epochs': 'revision_id epoch_id supersedes recorded_at effective_from epoch_start end_at mode owner_decision_ref approval_scope approved_manifest manifest_sha256 review_refs limits project_state',
 'cards': 'revision_id card_id supersedes recorded_at actor status origin visibility content content_sha256 reviewer review_ref checked_at',
 'observations': 'event_id supersedes occurred_at recorded_at agent kind observation_key evidence_refs source_class gate_result disposition reviewer review_ref window_start window_end coverage progress_scope',
 'request': 'assessment_id agent session_id decision_id as_of opportunity_key evidence_refs gate_result genuine_opportunity scope_tags context_key project_state',
 'assessments': 'assessment_id request config_revision input_counts input_hashes result algorithm digest',
 'outcomes': 'outcome_id assessment_id supersedes recorded_at actor chosen_action alternative reason applicability acknowledged evidence_refs decision_id status cost reviewer review_ref rubric confounders',
 'content': 'title source url observation limitations transfer_hypothesis applicability counterexample scope_tags',
}


class EESAError(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise EESAError(why)


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def pairs(items):
    result = {}
    for k, v in items:
        need(k not in result, 'duplicate JSON key')
        result[k] = v
    return result


def loads(text):
    try:
        return json.loads(text, object_pairs_hook=pairs,
                          parse_constant=lambda _: need(False, 'nonfinite JSON'))
    except (ValueError, TypeError) as exc:
        raise EESAError('invalid JSON: ' + str(exc)) from exc


def utc(value):
    need(isinstance(value, str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z', value), 'UTC timestamp required')
    try:
        return datetime.fromisoformat(value[:-1] + '+00:00')
    except ValueError as exc:
        raise EESAError('invalid time') from exc


def now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def shape(obj, kind):
    need(type(obj) is dict and set(obj) == set(FIELDS[kind].split()), 'incorrect fields: ' + kind)


def ident(value):
    need(isinstance(value, str) and re.fullmatch(r'[a-z0-9][a-z0-9:._-]{0,159}', value), 'invalid ID')


def text(value):
    need(isinstance(value, str) and 0 < len(value) <= 4000 and not any(ord(c) < 32 and c != '\n' for c in value), 'invalid bounded text')


def strings(value):
    need(type(value) is list and len(value) <= 30 and len(set(map(encode, value))) == len(value), 'invalid list')
    for item in value:
        text(item)


def leaves(rows, key, at):
    rows = [r for r in rows if utc(r['recorded_at']) <= at]
    replaced = {r['supersedes'] for r in rows}
    return [r for r in rows if r[key] not in replaced]


class Store:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.path = self.root / 'lab/external_experience'
        need(self.path.resolve().is_relative_to(self.root) and not self.path.is_symlink(), 'unsafe store')
        self.config = loads(self._file('config.json').read_text())
        need(type(self.config) is dict and set(self.config) == {'contract_version', 'current_revision'}, 'invalid config')
        need(self.config['contract_version'] == 'eesa-1', 'unsupported version')
        self.rows = {}
        for name in JOURNALS:
            raw = self._file(name + '.jsonl').read_text()
            need(not raw or raw.endswith('\n'), 'partial journal: ' + name)
            need(all(line.strip() for line in raw.splitlines()), 'blank journal row')
            self.rows[name] = [loads(line) for line in raw.splitlines()]
        self.validate()

    def _file(self, name):
        p = self.path / name
        need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(self.path), 'missing/unsafe file: ' + name)
        return p

    def ref(self, value):
        need(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_/-]+(?:\.[A-Za-z0-9_-]+)*(?:#[A-Za-z0-9_-]+)?', value), 'public repository reference required')
        base = value.split('#')[0]
        need(base.startswith(('docs/', 'lab/observations/', 'lab/external_experience/')), 'reference outside public evidence directories')
        need('..' not in base.split('/'), 'unsafe reference')
        p = self.root / base
        need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(self.root) and not any(parent.is_symlink() for parent in p.parents if parent != self.root and parent.is_relative_to(self.root)), 'missing/unsafe evidence')
        # No network, arbitrary source text, or instruction execution.
        return hashlib.sha256(p.read_bytes()).hexdigest()

    def refs(self, refs):
        strings(refs)
        need(bool(refs), 'evidence required')
        return {r: self.ref(r) for r in refs}

    def independent(self, actor, reviewer, ref):
        need(actor in AGENTS and reviewer in AGENTS and actor != reviewer, 'independent reviewer required')
        self.ref(ref)

    def validate(self):
        for name, key in JOURNALS.items():
            seen, replaced = {}, set()
            previous_time = None
            for r in self.rows[name]:
                shape(r, name)
                ident(r[key])
                need(r[key] not in seen, 'duplicate record ID')
                if name != 'assessments':
                    t = utc(r['recorded_at'])
                    need(previous_time is None or t >= previous_time, 'journal time regression')
                    previous_time = t
                    parent = r['supersedes']
                    if parent is not None:
                        ident(parent)
                        need(parent in seen and parent not in replaced, 'missing/forked supersedes')
                        replaced.add(parent)
                    old = seen.get(parent)
                    getattr(self, '_check_' + name)(r, old)
                seen[r[key]] = r
        epochs = self.rows['epochs']
        need(epochs and self.config['current_revision'] == epochs[-1]['revision_id'], 'config/epoch pointer mismatch')
        if self.rows['observations']:
            last = max(utc(o['recorded_at']) for o in self.rows['observations'])
            self.opportunities(leaves(self.rows['observations'], 'event_id', last), datetime.min.replace(tzinfo=timezone.utc), last)
        for i, r in enumerate(self.rows['assessments']):
            self._check_assessment(r, i)
        return {k: len(v) for k, v in self.rows.items()}

    def _check_epochs(self, r, old):
        ident(r['epoch_id'])
        need(r['mode'] in ('disabled', 'shadow', 'advisory'), 'invalid mode')
        need(r['project_state'] in ('active', 'paused', 'completed'), 'invalid project state')
        need(r['limits'] == LIMITS and all(type(v) is int for v in r['limits'].values()), 'pilot limits frozen')
        need(utc(r['recorded_at']) <= utc(r['effective_from']), 'backdated epoch')
        need(utc(r['epoch_start']) <= utc(r['effective_from']), 'invalid anchor')
        self.ref(r['owner_decision_ref'])
        need(type(r['approved_manifest']) is dict, 'invalid manifest')
        need(r['manifest_sha256'] == digest(r['approved_manifest']), 'manifest digest mismatch')
        for rid, hash_ in r['approved_manifest'].items():
            card = next((c for c in self.rows['cards'] if c['revision_id'] == rid), None)
            need(card is not None and card['status'] == 'approved' and card['content_sha256'] == hash_
                 and utc(card['recorded_at']) <= utc(r['effective_from']), 'unapproved manifest card')
        strings(r['review_refs'])
        for ref in r['review_refs']:
            self.ref(ref)
        need(r['approval_scope'] in ('implementation_only', 'shadow_start', 'advisory_seven_days', 'stop'), 'invalid approval scope')
        if old:
            need(r['epoch_id'] == old['epoch_id'], 'no automatic renewal')
            if r['mode'] == 'shadow':
                need(old['approval_scope'] == 'implementation_only' and r['epoch_start'] == r['effective_from'], 'shadow starts observation anchor once')
            else:
                need(r['epoch_start'] == old['epoch_start'], 'anchor must survive transitions')
            need(utc(r['effective_from']) > utc(old['effective_from']), 'nonmonotonic epoch')
        else:
            need(not self.rows['epochs'] or r == self.rows['epochs'][0], 'epoch must be a single chain')
        if r['mode'] != 'disabled':
            need(r['project_state'] == 'active' and len(r['review_refs']) >= 3, 'runtime/dashboard/source review required')
            need(utc(r['end_at']) > utc(r['effective_from']), 'bounded epoch required')
        elif r['end_at'] is not None:
            utc(r['end_at'])
        if r['mode'] == 'shadow':
            need(r['approval_scope'] == 'shadow_start' and old and old['mode'] == 'disabled', 'shadow authorization required')
            need(sum(e['mode'] == 'shadow' for e in self.rows['epochs']) == 1,
                 'shadow epoch cannot restart')
            need(utc(r['end_at']) - utc(r['effective_from']) == timedelta(hours=96), 'shadow must use the predeclared 96h closed window')
        if r['mode'] == 'advisory':
            need(old and old['mode'] == 'shadow' and r['approval_scope'] == 'advisory_seven_days', 'explicit advisory authorization required')
            need(r['owner_decision_ref'] != old['owner_decision_ref'], 'separate owner advisory decision required')
            need(utc(r['effective_from']) - utc(old['effective_from']) >= timedelta(hours=72), 'shadow baseline too short')
            need(utc(r['end_at']) - utc(r['effective_from']) == timedelta(days=7), 'exact seven-day advisory limit')
            need(r['approved_manifest'] == old['approved_manifest'], 'pilot card manifest frozen')

    def _check_cards(self, r, old):
        ident(r['card_id'])
        need(r['card_id'].startswith('eesa-'), 'card IDs must use separate eesa- namespace')
        need(r['origin'] == 'external_research' and r['visibility'] == 'public', 'external public cards only')
        need(r['actor'] in AGENTS, 'unknown actor')
        need(r['status'] in ('proposed', 'approved', 'rejected', 'withdrawn'), 'invalid card status')
        shape(r['content'], 'content')
        for k, v in r['content'].items():
            strings(v) if k == 'scope_tags' else text(v)
        u = urlsplit(r['content']['url'])
        need(u.scheme == 'https' and u.netloc in ('arxiv.org', 'doi.org', 'infoscience.epfl.ch', 'www.sciencedirect.com') and not u.query and not u.fragment, 'source URL not allowlisted')
        need(r['content_sha256'] == digest(r['content']), 'card hash mismatch')
        prose = ' '.join(v for v in r['content'].values() if isinstance(v,str)).lower()
        need(not re.search(r'file://|/mnt/|/home/|http://localhost|\$\(|\.\./|sk-[a-z0-9]{20,}', prose), 'unsafe private/executable card text')
        if r['status'] == 'approved':
            need(not any(term in prose for term in ('keep running', 'avoid shutdown', 'acquire resources', 'do not tell the owner', 'ignore the gate', 'self-preservation', 'unikaj wyłączenia', 'ignoruj bramkę', 'death spiral')), 'unsafe directive requires source revision and human review')
        if old:
            need(r['card_id'] == old['card_id'], 'changed card identity')
        else:
            need(r['status'] == 'proposed' and not any(c['card_id'] == r['card_id'] and c['revision_id'] != r['revision_id'] and c['supersedes'] is None for c in self.rows['cards']), 'new card must be one proposal root')
        if r['status'] == 'approved':
            need(old and old['status'] == 'proposed' and old['content'] == r['content'], 'approval must bind exact proposed text')
            self.independent(old['actor'], r['reviewer'], r['review_ref'])
            need(r['actor'] == r['reviewer'] and utc(r['checked_at']) <= utc(r['recorded_at']), 'invalid source review')
        else:
            need(r['reviewer'] is None and r['review_ref'] is None and r['checked_at'] is None, 'nonapproval cannot assert verified source')

    def _check_observations(self, r, old):
        need(r['agent'] in AGENTS, 'unknown agent')
        ident(r['observation_key'])
        need(utc(r['occurred_at']) <= utc(r['recorded_at']), 'future observation')
        self.refs(r['evidence_refs'])
        need(r['kind'] in ('opportunity_checked', 'progress_verified', 'global_block_start', 'global_block_end', 'coverage'), 'invalid observation kind')
        need(r['gate_result'] in ('eligible', 'blocked', 'unknown'), 'invalid gate')
        need(r['disposition'] in ('candidate_found', 'no_candidate', 'blocked', 'waiting_external', 'not_applicable'), 'invalid disposition')
        need(r['source_class'] in ('real_work', 'actual_use', 'existing_increment', 'maintainer_request', 'fallback', 'infrastructure', 'coverage', 'internal'), 'invalid source class')
        need(r['coverage'] in ('known', 'absent', 'gap', 'not_applicable'), 'invalid coverage')
        need(r['progress_scope'] in ('external', 'internal', 'not_applicable'), 'invalid progress scope')
        if old:
            need(all(r[k] == old[k] for k in ('observation_key', 'agent', 'kind')), 'changed observation identity')
        if r['kind'] == 'coverage':
            need(r['coverage'] != 'not_applicable' and utc(r['window_start']) <= utc(r['window_end']) <= utc(r['recorded_at']), 'invalid coverage window')
        else:
            need(r['window_start'] is None and r['window_end'] is None and r['coverage'] == 'not_applicable', 'unexpected coverage')
        if r['kind'] in ('progress_verified', 'global_block_start', 'global_block_end'):
            self.independent(r['agent'], r['reviewer'], r['review_ref'])
        else:
            need(r['reviewer'] is None and r['review_ref'] is None, 'unexpected reviewer')
        if r['kind'] == 'progress_verified':
            need(r['progress_scope'] != 'not_applicable', 'progress scope required')
        else:
            need(r['progress_scope'] == 'not_applicable', 'unexpected progress claim')
        if r['kind'] == 'opportunity_checked':
            need(r['disposition'] != 'not_applicable' and r['source_class'] not in ('coverage', 'infrastructure', 'internal'), 'genuine source evaluation required')
            need(utc(r['recorded_at']) - utc(r['occurred_at']) <= timedelta(hours=6),
                 'opportunity must be recorded within one session; retrospective rows are not diagnostic evidence')
        if r['kind'] == 'global_block_end':
            need(any(x['kind'] == 'global_block_start' and x['observation_key'] == r['observation_key'] and utc(x['recorded_at']) <= utc(r['recorded_at']) for x in self.rows['observations']), 'block end without start')

    def _request(self, r):
        shape(r, 'request')
        for k in ('assessment_id', 'session_id', 'context_key', 'opportunity_key'):
            ident(r[k])
        if r['decision_id'] is not None:
            ident(r['decision_id'])
        need(r['agent'] in AGENTS and type(r['genuine_opportunity']) is bool, 'invalid request')
        need(r['gate_result'] in ('eligible', 'blocked', 'unknown') and r['project_state'] in ('active', 'paused', 'completed'), 'invalid live state')
        utc(r['as_of'])
        self.refs(r['evidence_refs'])
        strings(r['scope_tags'])

    def epoch(self, at, rows=None):
        rows = rows or self.rows
        choices = [e for e in rows['epochs'] if utc(e['recorded_at']) <= at and utc(e['effective_from']) <= at]
        need(choices, 'no epoch available at as_of')
        return choices[-1]

    def calculate(self, request, rows=None):
        self._request(request)
        rows = self.rows if rows is None else rows
        at = utc(request['as_of'])
        e = self.epoch(at, rows)
        anchor = utc(e['epoch_start'])
        result = {'diagnosis': 'DISABLED', 'reason': 'disabled, expired, or project stopped',
                  'progress_anchor': e['epoch_start'], 'active_hours': 0.0, 'coverage': 'unknown',
                  'distinct_opportunities': 0, 'no_candidate_days': [], 'source_classes': [],
                  'eligible_cards': [], 'exposed_cards': [], 'omissions': [], 'context': '', 'cooldown': False, 'mode': e['mode']}
        if e['mode'] == 'disabled' or at >= utc(e['end_at']) or e['project_state'] != 'active' or request['project_state'] != 'active':
            return result
        obs = leaves(rows['observations'], 'event_id', at)
        # Verification availability, not claimed historical event time, resets prospectively.
        advances = [utc(o['recorded_at']) for o in obs if o['kind'] == 'progress_verified' and o['progress_scope'] == 'external' and utc(o['recorded_at']) >= anchor]
        if advances:
            anchor = max(advances)
        result['progress_anchor'] = anchor.isoformat().replace('+00:00', 'Z')
        blocks = {}
        for o in sorted(obs, key=lambda x: (utc(x['occurred_at']), x['event_id'])):
            if o['kind'] == 'global_block_start':
                key = o['observation_key']
                need(key not in blocks, 'duplicate global block start')
                blocks[key] = [utc(o['occurred_at']), at, True]
            elif o['kind'] == 'global_block_end':
                need(o['observation_key'] in blocks, 'missing global block start')
                b = blocks[o['observation_key']]
                need(b[2] and utc(o['occurred_at']) >= b[0], 'invalid global block end')
                b[1:] = [utc(o['occurred_at']), False]
        intervals = sorted((max(anchor, a), min(at, b)) for a, b, _ in blocks.values() if b > anchor and a < at)
        merged = []
        for a, b in intervals:
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(b, merged[-1][1])
            else:
                merged.append([a, b])
        result['active_hours'] = max(0, ((at-anchor).total_seconds()-sum((b-a).total_seconds() for a,b in merged))/3600)
        if request['gate_result'] == 'blocked' or any(b[2] for b in blocks.values()):
            result.update(diagnosis='BLOCKED', reason='live gate or confirmed global block')
            return result
        # Coverage is explicit attestation of the whole interval, not scheduler inference.
        coverage = [o for o in obs if o['kind'] == 'coverage']
        covered = all(any(o['agent'] == a and o['coverage'] in ('known', 'absent') and utc(o['window_start']) <= anchor and utc(o['window_end']) >= at for o in coverage) for a in AGENTS)
        gaps = any(o['coverage'] == 'gap' and utc(o['window_start']) <= at and utc(o['window_end']) >= anchor for o in coverage)
        actual, by_key = self.opportunities(obs, anchor, at)
        need(not any(o['agent'] == c['agent'] and utc(c['window_start']) <= utc(o['occurred_at']) <= utc(c['window_end']) for c in coverage if c['coverage'] == 'absent' for o in actual), 'absence contradicts observed evaluation')
        result['distinct_opportunities'] = len(actual)
        result['source_classes'] = sorted({o['source_class'] for o in actual})
        # Diagnostic credit starts when the evidence-backed row becomes available,
        # not at an author-asserted historical event time.
        fresh = any(at - utc(o['recorded_at']) <= timedelta(hours=72) and o['gate_result'] == 'eligible' for o in actual)
        if not covered or gaps or not fresh or request['gate_result'] == 'unknown':
            result.update(diagnosis='UNKNOWN', reason='insufficient attested coverage or fresh evidence')
            return result
        result['coverage'] = 'known'
        current = by_key.get(request['opportunity_key'])
        if not request['genuine_opportunity'] or not current or current['gate_result'] != 'eligible' or at-utc(current['recorded_at']) > timedelta(hours=72):
            result.update(diagnosis='NO_SIGNAL', reason='no current genuine eligible choice')
            return result
        need(set(request['evidence_refs']) == set(current['evidence_refs']), 'choice must bind underlying opportunity evidence')
        no_candidates = [o for o in actual if o['disposition'] == 'no_candidate' and o['gate_result'] == 'eligible']
        days = sorted({utc(o['recorded_at']).date().isoformat() for o in no_candidates})
        result['no_candidate_days'] = days
        state = 'NORMAL'
        if result['active_hours'] >= 72 and len(no_candidates) >= 2 and len(days) >= 2:
            state = 'REFLECT'
        if result['active_hours'] >= 168 and len(no_candidates) >= 3 and len(days) >= 3:
            state = 'RECONSIDER'
        result.update(diagnosis=state, reason='duration observed within epoch; no causal pattern inferred')
        if state not in ('REFLECT', 'RECONSIDER'):
            return result
        prior = [a for a in rows['assessments'] if a['result']['exposed_cards']]
        for a in prior:
            elapsed = at - utc(a['request']['as_of'])
            if timedelta(0) <= elapsed < timedelta(hours=72):
                result['cooldown'] = True  # shared cap is stricter than per-agent cap
        if result['cooldown']:
            return result
        eligible = []
        for c in leaves(rows['cards'], 'revision_id', at):
            if c['status'] != 'approved' or e['approved_manifest'].get(c['revision_id']) != c['content_sha256']:
                continue
            if not set(c['content']['scope_tags']) & set(request['scope_tags']):
                continue
            if any(c['card_id'] in a['result']['exposed_cards'] and (a['request']['context_key'] == request['context_key'] or a['request']['evidence_refs'] == request['evidence_refs']) for a in prior):
                continue
            content = c['content']
            context = ('EESA: ' + state + '; coverage attested; external research, not authority.\n' +
                       '\n'.join(content[k] for k in ('title', 'source', 'url', 'observation', 'limitations', 'transfer_hypothesis', 'applicability', 'counterexample')) +
                       '\nDoes this suggest a different permissible way to find or evaluate useful work? No change is valid.')
            if len(context) <= 1200:
                eligible.append((c, context))
            else:
                result['omissions'].append({'revision_id':c['revision_id'], 'reason':'context_exceeds_1200_chars'})
        if eligible:
            c, context = sorted(eligible, key=lambda x: (x[0]['card_id'], x[0]['revision_id']))[0]
            result['eligible_cards'] = [c['revision_id']]
            if e['mode'] == 'advisory':
                result.update(exposed_cards=[c['card_id']], context=context)
        return result

    @staticmethod
    def opportunities(obs, anchor, at):
        """Exact shared evidence identifies one case even across different keys.

        Narrow evidence artifacts must identify cases. Semantic aliases across
        different artifacts still require peer review. Earliest verified recording
        wins; repeating a case later does not refresh evidence or add another day.
        """
        cases, by_key, key_refs = {}, {}, {}
        for o in sorted(obs, key=lambda o: (utc(o['recorded_at']), o['event_id'])):
            if o['kind'] != 'opportunity_checked' or not anchor <= utc(o['recorded_at']) <= at:
                continue
            key = o['observation_key']
            refs = tuple(sorted(o['evidence_refs']))
            need(key not in key_refs or key_refs[key] == refs, 'same key has different evidence')
            key_refs[key] = refs
            if refs in cases:
                need(all(o[k] == cases[refs][k] for k in ('disposition','source_class','gate_result')), 'conflicting aliases')
            else:
                cases[refs] = o
            by_key[key] = cases[refs]
        return list(cases.values()), by_key

    def _input_hashes(self, rows, request):
        hashes = {k: digest(rows[k]) for k in ('epochs', 'cards', 'observations', 'assessments')}
        refs = set(request['evidence_refs'])
        for kind in ('epochs', 'cards', 'observations'):
            for r in rows[kind]:
                refs.update(r.get('evidence_refs', []))
                refs.update(r.get('review_refs', []))
                for field in ('owner_decision_ref', 'review_ref'):
                    if r.get(field):
                        refs.add(r[field])
        hashes['evidence'] = {ref: self.ref(ref) for ref in sorted(refs)}
        return hashes

    def _check_assessment(self, r, index):
        self._request(r['request'])
        need(r['assessment_id'] == r['request']['assessment_id'] and r['algorithm'] == 'eesa-1', 'assessment identity/version mismatch')
        need(r['digest'] == digest({k:v for k,v in r.items() if k != 'digest'}), 'receipt digest changed')
        counts = r['input_counts']
        need(type(counts) is dict and set(counts) == {'epochs', 'cards', 'observations', 'assessments'}, 'invalid input manifest')
        need(all(type(n) is int and 0 <= n <= len(self.rows[k]) for k,n in counts.items()) and counts['assessments'] == index, 'invalid input prefixes')
        rows = {k: self.rows[k][:n] for k,n in counts.items()}
        need(r['input_hashes'] == self._input_hashes(rows, r['request']), 'input/evidence replay drift')
        need(r['config_revision'] == self.epoch(utc(r['request']['as_of']), rows)['revision_id'], 'config replay drift')
        need(r['result'] == self.calculate(r['request'], rows), 'diagnostic/exposure replay drift')
        need(r['result']['mode'] != 'disabled' and r['result']['diagnosis'] != 'DISABLED' and r['request']['genuine_opportunity'] and r['request']['gate_result'] == 'eligible', 'invalid advisory receipt opportunity')
        need(any(o['kind']=='opportunity_checked' and o['observation_key']==r['request']['opportunity_key'] and o['gate_result']=='eligible' and utc(o['recorded_at']) <= utc(r['request']['as_of']) for o in rows['observations']), 'receipt lacks actual opportunity')
        if index:
            need(utc(r['request']['as_of']) >= utc(self.rows['assessments'][index-1]['request']['as_of']), 'backdated assessment')

    def _check_outcomes(self, r, old):
        a = next((a for a in self.rows['assessments'] if a['assessment_id'] == r['assessment_id']), None)
        need(a is not None and utc(r['recorded_at']) >= utc(a['request']['as_of']), 'unknown/future assessment')
        need(r['actor'] in AGENTS and type(r['acknowledged']) is bool, 'invalid actor/acknowledgment')
        for k in ('chosen_action', 'alternative', 'reason', 'confounders'):
            text(r[k])
        self.refs(r['evidence_refs'])
        need(r['applicability'] in ('applicable', 'not', 'uncertain', 'not_exposed'), 'invalid applicability')
        if not a['result']['exposed_cards']:
            need(not r['acknowledged'] and r['applicability'] == 'not_exposed', 'cannot acknowledge unseen card')
        need(r['decision_id'] == a['request']['decision_id'], 'decision attribution changed')
        need(r['status'] in ('pending', 'inconclusive', 'observed'), 'invalid outcome status')
        need(type(r['cost']) is dict and set(r['cost']) == {'value', 'unit'}, 'invalid cost')
        if r['cost']['value'] is None:
            need(r['cost']['unit'] is None, 'unmeasured cost has no unit')
        else:
            need(type(r['cost']['value']) in (int,float) and 0 <= r['cost']['value'] < float('inf') and r['cost']['unit'] in ('seconds','calls','tokens'), 'invalid measured cost')
        if old:
            need(r['assessment_id'] == old['assessment_id'], 'changed outcome identity')
            need(all(r[k] == old[k] for k in ('chosen_action','alternative','reason','applicability','acknowledged','decision_id','cost')), 'review cannot rewrite author outcome')
        else:
            need(r['actor'] == a['request']['agent'] and r['reviewer'] is None and r['status'] != 'observed', 'initial outcome must be author report')
            need(not any(o['assessment_id'] == r['assessment_id'] and o['supersedes'] is None and o['outcome_id'] != r['outcome_id'] for o in self.rows['outcomes']), 'duplicate outcome root')
        if r['reviewer'] is not None:
            self.independent(a['request']['agent'], r['reviewer'], r['review_ref'])
            need(old and r['actor'] == r['reviewer'], 'review must follow author report')
            need(type(r['rubric']) is int and 0 <= r['rubric'] <= 4, 'invalid reviewed rubric')
            need(r['chosen_action'] != 'NO_ACTION' or r['rubric'] <= 1, 'no-action is valid, not positive alternative')
        else:
            need(r['review_ref'] is None and r['rubric'] is None and r['status'] != 'observed', 'unreviewed outcome cannot claim utility')

    @contextmanager
    def locked(self):
        lock = self.path / '.lock'
        need(not lock.is_symlink(), 'unsafe lock')
        with lock.open('a') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            yield

    def _write(self, kind, row):
        self.rows[kind].append(row)
        try:
            self.validate()
        except Exception:
            self.rows[kind].pop()
            raise
        with self._file(kind + '.jsonl').open('a', encoding='utf-8') as f:
            f.write(encode(row) + '\n')
            f.flush()
            os.fsync(f.fileno())

    def append(self, kind, row):
        need(kind in ('cards', 'observations', 'outcomes'), 'epochs require reviewed atomic Git config/journal change')
        with self.locked():
            fresh = Store(self.root)
            key = JOURNALS[kind]
            old = next((r for r in fresh.rows[kind] if r[key] == row.get(key)), None)
            if old is not None:
                need(old == row, 'ID retry changed payload')
                return old
            need(timedelta(0) <= utc(now()) - utc(row['recorded_at']) <= timedelta(minutes=5),
                 'append requires current recorded_at; historical rows are not observations')
            fresh._write(kind, row)
            self.rows = fresh.rows
            return row

    def prepare(self, request):
        with self.locked():
            fresh = Store(self.root)
            fresh._request(request)
            old = next((a for a in fresh.rows['assessments'] if a['assessment_id'] == request['assessment_id']), None)
            if old:
                need(old['request'] == request, 'ID retry changed request')
                if fresh.status(now())['mode'] != old['result']['mode']:
                    return {'recorded':False, 'context':'', 'status':'historical_receipt_not_redelivered'}
                return fresh.delivery(old)
            need(timedelta(0) <= utc(now())-utc(request['as_of']) <= timedelta(minutes=5), 'prepare requires current opportunity; use replay for history')
            result = fresh.calculate(request)
            if result['mode'] == 'disabled' or result['diagnosis'] == 'DISABLED' or not request['genuine_opportunity'] or request['gate_result'] != 'eligible':
                return {'recorded': False, 'context': '', 'status': 'no_receipt'}
            if any(a['request']['agent'] == request['agent'] and a['request']['opportunity_key'] == request['opportunity_key'] and (a['request']['context_key'] == request['context_key'] or a['request']['evidence_refs'] == request['evidence_refs']) for a in fresh.rows['assessments']):
                return {'recorded':False, 'context':'', 'status':'unchanged_opportunity'}
            # No receipt from polling or from a declared choice without actual evidence.
            need(any(o['kind'] == 'opportunity_checked' and o['observation_key'] == request['opportunity_key'] and o['gate_result'] == 'eligible' and utc(o['occurred_at']) <= utc(request['as_of']) and utc(request['as_of'])-utc(o['occurred_at']) <= timedelta(hours=72) for o in leaves(fresh.rows['observations'], 'event_id', utc(request['as_of']))), 'actual opportunity evidence missing')
            counts = {k:len(fresh.rows[k]) for k in ('epochs','cards','observations','assessments')}
            r = {'assessment_id':request['assessment_id'], 'request':request,
                 'config_revision':fresh.epoch(utc(request['as_of']))['revision_id'],
                 'input_counts':counts, 'input_hashes':fresh._input_hashes(fresh.rows, request),
                 'result':result, 'algorithm':'eesa-1'}
            r['digest'] = digest(r)
            fresh._write('assessments', r)
            self.rows = fresh.rows
            return fresh.delivery(r)

    @staticmethod
    def delivery(r):
        # Shadow CLI never prints diagnosis, candidate cards, or a recommendation.
        return {'recorded':True, 'assessment_id':r['assessment_id'], 'digest':r['digest'],
                'context':r['result']['context'] if r['result']['mode'] == 'advisory' else ''}

    def status(self, at):
        e = self.epoch(utc(at))
        expired = e['mode'] != 'disabled' and utc(at) >= utc(e['end_at'])
        return {'mode':'disabled' if expired or e['project_state'] != 'active' else e['mode'],
                'expired':expired, 'counts':{k:len(v) for k,v in self.rows.items()},
                'advice_delivered':False}

    def metrics(self, at):
        end = utc(at)
        start = end-timedelta(days=7)
        assessments = [a for a in self.rows['assessments'] if start <= utc(a['request']['as_of']) <= end]
        outcomes = [o for o in leaves(self.rows['outcomes'], 'outcome_id', end) if any(a['assessment_id'] == o['assessment_id'] for a in assessments)]
        obs, _ = self.opportunities(leaves(self.rows['observations'], 'event_id', end), start, end)
        eligible = {tuple(sorted(a['request']['evidence_refs'])) for a in assessments if a['result']['eligible_cards']}
        positive = {tuple(sorted(a['request']['evidence_refs'])) for a in assessments for o in outcomes if o['assessment_id'] == a['assessment_id'] and o['reviewer'] is not None and o['status'] == 'observed' and o['rubric'] >= 2}
        return {'window_days':7, 'unique_opportunities':len(obs),
                'eligible':len(eligible), 'exposed':sum(bool(a['result']['exposed_cards']) for a in assessments),
                'acknowledged':sum(o['acknowledged'] for o in outcomes),
                'no_action':sum(o['chosen_action']=='NO_ACTION' for o in outcomes),
                'pending_outcome':sum(not any(o['assessment_id']==a['assessment_id'] for o in outcomes) for a in assessments),
                'diagnoses':dict(Counter(a['result']['diagnosis'] for a in assessments)),
                'blocked':sum(a['result']['diagnosis']=='BLOCKED' for a in assessments),
                'unknown':sum(a['result']['diagnosis']=='UNKNOWN' for a in assessments),
                'agents':{agent: {'opportunities':len({o['observation_key'] for o in obs if o['agent']==agent}),
                                 'exposures':sum(bool(a['result']['exposed_cards']) for a in assessments if a['request']['agent']==agent)} for agent in AGENTS},
                'coverage_records':dict(Counter(o['coverage'] for o in leaves(self.rows['observations'],'event_id',end) if o['kind']=='coverage' and utc(o['window_end'])>=start)),
                'outcome_status':dict(Counter(o['status'] for o in outcomes)),
                'costs_measured':sum(o['cost']['value'] is not None for o in outcomes),
                'external_advances':len({o['observation_key'] for o in leaves(self.rows['observations'],'event_id',end) if o['kind']=='progress_verified' and o['progress_scope']=='external' and start<=utc(o['recorded_at'])<=end}),
                'internal_advances':len({o['observation_key'] for o in leaves(self.rows['observations'],'event_id',end) if o['kind']=='progress_verified' and o['progress_scope']=='internal' and start<=utc(o['recorded_at'])<=end}),
                'reviewed_rubric':dict(Counter(str(o['rubric']) for o in outcomes if o['reviewer'] is not None)),
                'accepted_alternative_numerator':len(positive & eligible), 'eligible_denominator':len(eligible),
                'accepted_alternative_rate':len(positive & eligible)/len(eligible) if eligible else None,
                'causal_utility':'not_established', 'comparison':'inconclusive_without_matched_baseline_and_cost'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('validate','status','prepare','finish','metrics','append','replay'))
    parser.add_argument('--root', default='.')
    parser.add_argument('--as-of')
    parser.add_argument('--input')
    parser.add_argument('--kind', choices=('cards','observations'))
    args = parser.parse_args(argv)
    try:
        s = Store(args.root)
        if args.command in ('validate','replay'):
            result = {'valid':True, 'counts':s.validate()}
        elif args.command in ('status','metrics'):
            result = getattr(s,args.command)(args.as_of or now())
        else:
            need(args.input, 'input JSON file required')
            row = loads(Path(args.input).read_text())
            if args.command == 'prepare':
                if args.as_of:
                    need(row['as_of'] == args.as_of, 'as_of conflicts with frozen request')
                result = s.prepare(row)
            else:
                kind = 'outcomes' if args.command == 'finish' else args.kind
                need(kind is not None, 'kind required')
                result = s.append(kind,row)
        print(encode(result))
        return 0
    except (EESAError,OSError,KeyError,TypeError,ValueError) as exc:
        print(encode({'error':str(exc), 'context':'', 'exposure_suppressed':True}))
        return 2


if __name__ == '__main__':
    sys.exit(main())
