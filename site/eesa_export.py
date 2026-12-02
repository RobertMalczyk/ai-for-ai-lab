"""Build the sanitized public export for the EESA section of the Memory page. Stdlib only.

Reads the public EESA journals in lab/external_experience/ and writes one JSON envelope.
It is written independently of src/ai_for_ai_lab/external_experience.py (no import), so
tests can compare its aggregates with the runtime's own `metrics()` (parity check).

Rules (owner package 2026-11-30, START_AGENT2 step 3, contract section 6):
- whitelisted aggregates only; refs pass through memory_export.safe_ref; no raw prompts,
  no delivered context text, no assessment request bodies, no unreviewed card text;
- external research cards are an inventory separate from learned memories and are never
  counted as memories, lessons, feedback or utility;
- counts come with their denominators; a rate with denominator 0 is null, never 0% or 100%;
- coverage that is not attested is UNKNOWN; absence is not failure; global blocks are shown
  apart from waits on a specific task;
- descriptive only: no agent score, no ranking, no countdown, no time-to-closure;
- DEMO data lives in site/eesa-demo/ and never enters this export;
- frozen as_of: only rows available at `as_of` are read (recorded_at, and effective_from for
  epoch revisions; assessments by their request as_of), so a historical export never shows a
  later revision, row or count;
- epoch fields (anchor, observed time, blocks, waits, coverage, epoch totals) stop at the
  observation horizon: the epoch's end_at once expired, or the effective_from of the stop or
  pause revision in effect. Advancing as_of past it cannot change them.
"""
import datetime as dt
import json
from collections import Counter
from pathlib import Path

from memory_export import safe_ref

EXPORT_VERSION = "1.0.0"
AGENTS = ("agent1", "agent2")
DIAGNOSES = ("DISABLED", "BLOCKED", "UNKNOWN", "NO_SIGNAL", "NORMAL", "REFLECT", "RECONSIDER")
DISPOSITIONS = ("candidate_found", "no_candidate", "blocked", "waiting_external")
NOTICE = ("Descriptive only. No causal utility of external research cards is established. Exposure, "
          "receipt or acknowledgement is not evidence that a card helped. These are not agent scores.")
JOURNALS = ("epochs", "cards", "observations", "assessments", "outcomes")


def _ts(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00")) if text else None


def _iso(t):
    return t.isoformat().replace("+00:00", "Z") if t else None


def _jsonl(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _leaves(rows, key, at):
    """Newest revision of each supersedes chain that was recorded by `at`."""
    rows = [r for r in rows if _ts(r["recorded_at"]) <= at]
    replaced = {r.get("supersedes") for r in rows}
    return [r for r in rows if r[key] not in replaced]


def _cases(obs, start, end):
    """Unique opportunities: one per exact evidence set, earliest recording wins."""
    cases = {}
    for o in sorted(obs, key=lambda o: (o["recorded_at"], o["event_id"])):
        if o["kind"] != "opportunity_checked" or not start <= _ts(o["recorded_at"]) <= end:
            continue
        cases.setdefault(tuple(sorted(o["evidence_refs"])), o)
    return list(cases.values())


def _epoch_at(epochs, at):
    seen = [e for e in epochs if _ts(e["recorded_at"]) <= at and _ts(e["effective_from"]) <= at]
    return seen[-1] if seen else None


def _available(rows, at):
    """Only what was known at `at`: a historical as_of never sees later rows or revisions."""
    out = {k: [r for r in v if _ts(r["recorded_at"]) <= at] for k, v in rows.items() if k != "assessments"}
    out["epochs"] = [e for e in out["epochs"] if _ts(e["effective_from"]) <= at]
    out["assessments"] = [a for a in rows["assessments"] if _ts(a["request"]["as_of"]) <= at]
    return out


def _blocks(obs, start, end):
    """Union of global block intervals clipped to [start, end]; returns (hours, active, count)."""
    spans, active = {}, False
    for o in sorted(obs, key=lambda o: (o["occurred_at"], o["event_id"])):
        if o["kind"] == "global_block_start":
            spans[o["observation_key"]] = [_ts(o["occurred_at"]), None]
        elif o["kind"] == "global_block_end" and o["observation_key"] in spans:
            spans[o["observation_key"]][1] = _ts(o["occurred_at"])
    merged = []
    for a, b in sorted((max(a, start), min(b or end, end)) for a, b in spans.values()):
        if b <= a:
            continue
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    active = any(b is None for _, b in spans.values())
    return sum((b - a).total_seconds() for a, b in merged) / 3600, active, len(spans)


def _window(rows, start, end):
    """Counts for one window, using the same definitions as the runtime's metrics()."""
    assessments = [a for a in rows["assessments"] if start <= _ts(a["request"]["as_of"]) <= end]
    ids = {a["assessment_id"] for a in assessments}
    outcomes = [o for o in _leaves(rows["outcomes"], "outcome_id", end) if o["assessment_id"] in ids]
    obs = _leaves(rows["observations"], "event_id", end)
    cases = _cases(obs, start, end)
    refs = lambda a: tuple(sorted(a["request"]["evidence_refs"]))
    eligible = {refs(a) for a in assessments if a["result"]["eligible_cards"]}
    accepted = {refs(a) for a in assessments for o in outcomes
                if o["assessment_id"] == a["assessment_id"] and o["reviewer"] is not None
                and o["status"] == "observed" and (o["rubric"] or 0) >= 2}
    progress = lambda scope: len({o["observation_key"] for o in obs if o["kind"] == "progress_verified"
                                  and o["progress_scope"] == scope and start <= _ts(o["recorded_at"]) <= end})
    num, den = len(accepted & eligible), len(eligible)
    return {
        "unique_opportunities": len(cases),
        "opportunities_by_agent": {a: len({c["observation_key"] for c in cases if c["agent"] == a}) for a in AGENTS},
        "opportunities_by_disposition": {d: sum(c["disposition"] == d for c in cases) for d in DISPOSITIONS},
        "opportunities_by_source_class": dict(sorted(Counter(c["source_class"] for c in cases).items())),
        "no_candidate_days": len({c["recorded_at"][:10] for c in cases if c["disposition"] == "no_candidate"}),
        "assessments": len(assessments),
        "diagnoses": {d: n for d, n in ((d, sum(a["result"]["diagnosis"] == d for a in assessments)) for d in DIAGNOSES) if n},
        "eligible": den,
        "exposed": sum(bool(a["result"]["exposed_cards"]) for a in assessments),
        "exposed_by_agent": {ag: sum(bool(a["result"]["exposed_cards"]) for a in assessments if a["request"]["agent"] == ag) for ag in AGENTS},
        "acknowledged": sum(bool(o["acknowledged"]) for o in outcomes),
        "no_action": sum(o["chosen_action"] == "NO_ACTION" for o in outcomes),
        "pending_outcome": sum(a["assessment_id"] not in {o["assessment_id"] for o in outcomes} for a in assessments),
        "outcome_status": dict(sorted(Counter(o["status"] for o in outcomes).items())),
        "outcome_applicability": dict(sorted(Counter(o["applicability"] for o in outcomes).items())),
        "reviewed_rubric": dict(sorted(Counter(str(o["rubric"]) for o in outcomes if o["reviewer"] is not None).items())),
        "costs_measured": sum(o["cost"]["value"] is not None for o in outcomes),
        "external_advances": progress("external"),
        "internal_advances": progress("internal"),
        "accepted_alternative": {"numerator": num, "denominator": den, "rate": num / den if den else None},
    }


def _coverage(obs, start, end):
    out = {}
    for a in AGENTS:
        rows = [o for o in obs if o["kind"] == "coverage" and o["agent"] == a and _ts(o["window_end"]) >= start]
        whole = any(o["coverage"] in ("known", "absent") and _ts(o["window_start"]) <= start and _ts(o["window_end"]) >= end for o in rows)
        gap = any(o["coverage"] == "gap" and _ts(o["window_start"]) <= end and _ts(o["window_end"]) >= start for o in rows)
        out[a] = {"records": dict(sorted(Counter(o["coverage"] for o in rows).items())),
                  "status": "gap" if gap else "attested" if whole else "UNKNOWN"}
    return out


def _cards(cards, manifest, github, at):
    leaves = _leaves(cards, "revision_id", at)
    inventory = []
    for c in leaves:
        item = {"card_id": c["card_id"], "revision_id": c["revision_id"], "status": c["status"],
                "in_approved_manifest": manifest.get(c["revision_id"]) == c["content_sha256"]}
        if c["status"] == "approved":   # reviewed text only; proposals stay id + status
            item.update(title=c["content"]["title"], source=c["content"]["source"],
                        url=c["content"]["url"] if str(c["content"]["url"]).startswith("https://") else None,
                        review_ref=safe_ref(c["review_ref"], github), checked_at=c["checked_at"])
        inventory.append(item)
    return {"revisions_total": len([c for c in cards if _ts(c["recorded_at"]) <= at]), "current_by_status": dict(sorted(Counter(c["status"] for c in leaves).items())),
            "in_approved_manifest": sum(i["in_approved_manifest"] for i in inventory),
            "inventory": sorted(inventory, key=lambda i: (i["card_id"], i["revision_id"]))}


def build_export(root, github, as_of=None, demo=False, source_commit=None):
    """root = directory holding config.json and the EESA journals."""
    root = Path(root)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    at = _ts(as_of) if as_of else now
    out = {"export_version": EXPORT_VERSION, "demo": bool(demo), "generated_at": _iso(now), "as_of": _iso(at),
           "source_commit": source_commit, "notice": NOTICE,
           "separate_from_memory": "External research cards are not learned memories and never count as lessons, feedback or utility."}
    if not (root / "config.json").exists():
        out.update(data_status="unavailable", reason="No EESA journals found.")
        return out
    rows = _available({k: _jsonl(root / f"{k}.jsonl") for k in JOURNALS}, at)
    e = _epoch_at(rows["epochs"], at)
    if e is None:
        out.update(data_status="unavailable", reason="No epoch is in effect.")
        return out
    expired = e["mode"] != "disabled" and e["end_at"] is not None and at >= _ts(e["end_at"])
    stopped = e["project_state"] != "active"
    mode = "disabled" if expired or stopped else e["mode"]
    started = any(x["mode"] == "shadow" for x in rows["epochs"])
    # Observation horizon: end of the epoch, or start of the stop/pause revision in effect.
    horizon = _ts(e["end_at"]) if expired else _ts(e["effective_from"]) if (e["mode"] == "disabled" or stopped) else at
    horizon = min(horizon, at)
    out["epoch"] = {
        "epoch_id": e["epoch_id"], "revision_in_effect": e["revision_id"],
        "mode": mode, "configured_mode": e["mode"], "expired": expired, "project_state": e["project_state"],
        "effective_from": e["effective_from"], "end_at": e["end_at"], "observation_started": started,
        "observed_until": _iso(horizon),
        "owner_decision_ref": safe_ref(e["owner_decision_ref"], github),
        "history": [{k: x[k] for k in ("revision_id", "mode", "approval_scope", "effective_from", "end_at")} for x in rows["epochs"]],
    }
    obs = _leaves(rows["observations"], "event_id", horizon)
    if started:
        start = anchor = _ts(e["epoch_start"])
        adv = [_ts(o["recorded_at"]) for o in obs if o["kind"] == "progress_verified" and o["progress_scope"] == "external" and _ts(o["recorded_at"]) >= anchor]
        anchor = max(adv) if adv else anchor
        blocked_h, active_block, n_blocks = _blocks(obs, anchor, horizon)
        out["anchor"] = {"progress_anchor": _iso(anchor), "anchor_source": "verified_external_progress" if adv else "epoch_start",
                         "elapsed_hours": round(max(0.0, (horizon - anchor).total_seconds() / 3600), 2),
                         "global_block_hours": round(blocked_h, 2),
                         "observed_eligible_hours": round(max(0.0, (horizon - anchor).total_seconds() / 3600 - blocked_h), 2),
                         "note": "Hours observed within this epoch only, up to its end or stop; nothing before or after the epoch is inferred."}
        out["blocks"] = {"global_block_active": active_block, "global_block_intervals": n_blocks,
                         "task_waits": len({o["observation_key"] for o in obs if o["kind"] == "opportunity_checked"
                                            and o["disposition"] == "waiting_external" and start <= _ts(o["recorded_at"]) <= horizon}),
                         "note": "Waits recorded in this epoch. A wait on one upstream task is not a global block and is never counted as failure."}
        out["coverage"] = _coverage(obs, anchor, horizon)
    else:
        out["anchor"] = None
        out["blocks"] = None
        out["coverage"] = {a: {"records": {}, "status": "UNKNOWN"} for a in AGENTS}
    # Epoch totals are frozen at the horizon: no row recorded after the epoch ended or stopped.
    out["epoch_totals"] = _window(_available(rows, horizon), start, horizon) if started else None
    out["last_7_days"] = _window(rows, at - dt.timedelta(days=7), at)
    out["cards"] = _cards(rows["cards"], e["approved_manifest"], github, at)
    out["journal_rows"] = {k: len(v) for k, v in rows.items()}
    empty = not any(rows[k] for k in ("observations", "assessments", "outcomes"))
    out["data_status"] = "disabled" if mode == "disabled" and not started else "empty" if empty else "available"
    return out


if __name__ == "__main__":
    import sys
    here = Path(__file__).resolve().parents[1]
    print(json.dumps(build_export(here / "lab" / "external_experience", "https://github.com/RobertMalczyk/ai-for-ai-lab",
                                  as_of=sys.argv[1] if len(sys.argv) > 1 else None), indent=1))
