"""EESA dashboard export: parity with the runtime, privacy, DEMO isolation. Synthetic temp stores only."""
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
import eesa_export as xx  # noqa: E402
from ai_for_ai_lab import external_experience as ee  # noqa: E402

GH = "https://github.com/RobertMalczyk/ai-for-ai-lab"
S = datetime(2026, 3, 2, tzinfo=timezone.utc)


def T(h):
    return (S + timedelta(hours=h)).isoformat().replace("+00:00", "Z")


class Lab:
    """A valid store built through the runtime (append/prepare with the clock patched)."""

    def __init__(self, advisory=True):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.p = self.root / "lab/external_experience"
        self.p.mkdir(parents=True)
        (self.root / "docs").mkdir()
        for n in ("owner", "owner2", "rt", "dash", "src", "peer"):
            (self.root / f"docs/{n}.md").write_text(n)
        self.rows = {k: [] for k in ee.JOURNALS}
        self.n = 0
        self.ep("disabled", -10, "implementation_only")
        c = dict(title="Card title", source="Card source", url="https://arxiv.org/abs/1906.08058", observation="PRIVATE-BODY-TEXT",
                 limitations="Lim.", transfer_hypothesis="Th.", applicability="App.", counterexample="Ce.", scope_tags=["selection"])
        prop = dict(revision_id="c1", card_id="eesa-c1", supersedes=None, recorded_at=T(-9), actor="agent1", status="proposed",
                    origin="external_research", visibility="public", content=c, content_sha256=ee.digest(c), reviewer=None, review_ref=None, checked_at=None)
        appr = dict(prop, revision_id="c1a", supersedes="c1", recorded_at=T(-8), actor="agent2", status="approved", reviewer="agent2",
                    review_ref="docs/src.md", checked_at=T(-8))
        c2 = dict(c, title="UNREVIEWED-TITLE")
        prop2 = dict(prop, revision_id="c2", card_id="eesa-c2", content=c2, content_sha256=ee.digest(c2), recorded_at=T(-7))
        self.rows["cards"] += [prop, appr, prop2]
        self.ep("shadow", 0, "shadow_start", end=T(96), manifest={"c1a": appr["content_sha256"]})
        if advisory:
            self.ep("advisory", 96, "advisory_seven_days", end=T(96 + 168), owner="docs/owner2.md")
        for k, v in self.rows.items():
            (self.p / f"{k}.jsonl").write_text("".join(ee.encode(r) + "\n" for r in v))
        (self.p / "config.json").write_text(ee.encode({"contract_version": "eesa-1", "current_revision": self.rows["epochs"][-1]["revision_id"]}))

    def ep(self, mode, h, scope, end=None, owner="docs/owner.md", manifest=None):
        old = self.rows["epochs"][-1] if self.rows["epochs"] else None
        r = dict(revision_id=f"ep{len(self.rows['epochs'])}", epoch_id="e", supersedes=old["revision_id"] if old else None,
                 recorded_at=T(h), effective_from=T(h), epoch_start=T(h) if (mode == "shadow" or not old) else old["epoch_start"],
                 end_at=end, mode=mode, owner_decision_ref=owner, approval_scope=scope,
                 approved_manifest=manifest if manifest is not None else (old["approved_manifest"] if old else {}), manifest_sha256="",
                 review_refs=[] if mode == "disabled" else ["docs/rt.md", "docs/dash.md", "docs/src.md"], limits=dict(ee.LIMITS), project_state="active")
        r["manifest_sha256"] = ee.digest(r["approved_manifest"])
        self.rows["epochs"].append(r)

    def ob(self, h, agent="agent1", disp="no_candidate", kind="opportunity_checked", refs=None, **kw):
        self.n += 1
        if refs is None:
            refs = [f"docs/ev{self.n}.md"]
            (self.root / refs[0]).write_text(str(self.n))
        o = dict(event_id=f"o{self.n}", supersedes=None, occurred_at=T(h), recorded_at=T(h), agent=agent, kind=kind,
                 observation_key=f"k{self.n}", evidence_refs=refs, source_class="real_work", gate_result="eligible", disposition=disp,
                 reviewer=None, review_ref=None, window_start=None, window_end=None, coverage="not_applicable", progress_scope="not_applicable")
        o.update(kw)
        with patch.object(ee, "now", return_value=T(h)):
            ee.Store(self.root).append("observations", o)
        return o

    def cover(self, h):
        for a in ee.AGENTS:
            self.ob(h, agent=a, kind="coverage", disp="not_applicable", source_class="coverage", window_start=T(0), window_end=T(h),
                    coverage="known", refs=["docs/peer.md"])

    def prepare(self, h, o, agent="agent1"):
        req = dict(assessment_id=f"a{h}", agent=agent, session_id="s", decision_id=None, as_of=T(h), opportunity_key=o["observation_key"],
                   evidence_refs=o["evidence_refs"], gate_result="eligible", genuine_opportunity=True, scope_tags=["selection"],
                   context_key=f"ctx{h}", project_state="active")
        with patch.object(ee, "now", return_value=T(h)):
            return ee.Store(self.root).prepare(req)

    def finish(self, h, aid, agent="agent1", **kw):
        o = dict(outcome_id=f"out{h}", assessment_id=aid, supersedes=None, recorded_at=T(h), actor=agent, chosen_action="NO_ACTION",
                 alternative="none", reason="analogy does not fit", applicability="not", acknowledged=True, evidence_refs=["docs/peer.md"],
                 decision_id=None, status="pending", cost={"value": None, "unit": None}, reviewer=None, review_ref=None, rubric=None, confounders="shared history")
        o.update(kw)
        with patch.object(ee, "now", return_value=T(h)):
            ee.Store(self.root).append("outcomes", o)
        return o

    def export(self, h, demo=False):
        return xx.build_export(self.p, GH, as_of=T(h), demo=demo)


def scenario():
    """Shadow REFLECT receipt, then an advisory exposure with an outcome and its peer review."""
    L = Lab()
    L.ob(2); L.ob(30, agent="agent2"); L.ob(31, disp="waiting_external", source_class="existing_increment")
    L.ob(40, refs=["docs/ev1.md"])                  # same evidence as the first case: one opportunity
    cur = L.ob(79.5, disp="candidate_found")
    L.cover(79.6)
    L.prepare(79.6, cur)                             # shadow: frozen REFLECT, nothing shown
    cur2 = L.ob(120.5)
    L.cover(120.6)
    out = L.prepare(120.6, cur2)                     # advisory: card shown
    assert out["context"], out
    L.finish(121, "a120.6")
    L.finish(122, "a120.6", agent="agent2", outcome_id="out122", supersedes="out121", actor="agent2", reviewer="agent2",
             review_ref="docs/peer.md", rubric=1, status="observed")
    return L


class EESAExportTest(unittest.TestCase):
    def test_parity_with_runtime_metrics(self):
        L = scenario()
        for h in (80, 121.5, 124, 300):
            m = ee.Store(L.root).metrics(T(h))
            w = L.export(h)["last_7_days"]
            pairs = {"unique_opportunities": w["unique_opportunities"], "eligible": w["eligible"], "exposed": w["exposed"],
                     "acknowledged": w["acknowledged"], "no_action": w["no_action"], "pending_outcome": w["pending_outcome"],
                     "diagnoses": w["diagnoses"], "outcome_status": w["outcome_status"], "costs_measured": w["costs_measured"],
                     "external_advances": w["external_advances"], "internal_advances": w["internal_advances"],
                     "reviewed_rubric": w["reviewed_rubric"], "accepted_alternative_numerator": w["accepted_alternative"]["numerator"],
                     "eligible_denominator": w["accepted_alternative"]["denominator"], "accepted_alternative_rate": w["accepted_alternative"]["rate"]}
            for k, v in pairs.items():
                self.assertEqual(v, m[k], (h, k))
            for a in ee.AGENTS:
                self.assertEqual(w["opportunities_by_agent"][a], m["agents"][a]["opportunities"], (h, a))
                self.assertEqual(w["exposed_by_agent"][a], m["agents"][a]["exposures"], (h, a))

    def test_scenario_values(self):
        x = scenario().export(124)
        w = x["last_7_days"]
        self.assertEqual(w["unique_opportunities"], 5)  # 6 opportunity rows, two share evidence
        self.assertEqual(w["diagnoses"], {"REFLECT": 2})
        self.assertEqual((w["eligible"], w["exposed"], w["acknowledged"], w["no_action"]), (2, 1, 1, 1))
        self.assertEqual(w["accepted_alternative"], {"numerator": 0, "denominator": 2, "rate": 0.0})
        self.assertEqual(x["blocks"]["task_waits"], 1)
        self.assertFalse(x["blocks"]["global_block_active"])
        self.assertEqual(x["epoch"]["mode"], "advisory")
        self.assertEqual(x["anchor"]["anchor_source"], "epoch_start")
        self.assertEqual(x["coverage"]["agent1"]["status"], "UNKNOWN")  # attested only to 120.6h, as_of 124h
        self.assertEqual(L_cover_status(120.6), "attested")

    def test_zero_denominator_rate_is_null(self):
        L = Lab()
        w = L.export(10)["last_7_days"]
        self.assertEqual(w["accepted_alternative"], {"numerator": 0, "denominator": 0, "rate": None})
        self.assertIsNone(ee.Store(L.root).metrics(T(10))["accepted_alternative_rate"])

    def test_privacy_whitelist(self):
        x = scenario().export(124)
        blob = json.dumps(x)
        for bad in ("PRIVATE-BODY-TEXT", "UNREVIEWED-TITLE", "analogy does not fit", "shared history", "EESA: REFLECT",
                    "context_key", "session_id", "/tmp/", "/home/", "/mnt/", "file://", "docs/ev"):
            self.assertNotIn(bad, blob, bad)
        inv = {i["card_id"]: i for i in x["cards"]["inventory"]}
        self.assertEqual(inv["eesa-c1"]["title"], "Card title")
        self.assertEqual(set(inv["eesa-c2"]), {"card_id", "revision_id", "status", "in_approved_manifest"})

    def test_no_score_or_countdown(self):
        x = scenario().export(124)
        keys = json.dumps(sorted(_keys(x))).lower()
        for bad in ("score", "rank", "countdown", "remaining", "deadline", "closure"):
            self.assertNotIn(bad, keys, bad)
        js = (ROOT / "site/memory.js").read_text(encoding="utf-8").lower()
        for bad in ("countdown", "time left", "ranking", "leaderboard"):
            self.assertNotIn(bad, js, bad)
        self.assertIn("No causal utility", x["notice"])

    def test_disabled_production_state(self):
        x = xx.build_export(ROOT / "lab/external_experience", GH)
        self.assertFalse(x["demo"])
        self.assertEqual(x["epoch"]["mode"], "disabled")
        self.assertIsNone(x["anchor"])
        self.assertEqual({a: v["status"] for a, v in x["coverage"].items()}, {"agent1": "UNKNOWN", "agent2": "UNKNOWN"})
        for k, v in x["journal_rows"].items():
            self.assertEqual(v, len([l for l in (ROOT / f"lab/external_experience/{k}.jsonl").read_text().splitlines() if l.strip()]), k)

    def test_expired_epoch_reports_disabled(self):
        x = scenario().export(300)
        self.assertEqual(x["epoch"]["mode"], "disabled")
        self.assertTrue(x["epoch"]["expired"])

    def test_expired_epoch_is_frozen_at_end(self):
        """Agent 1 review B1 (session 243): nothing in the epoch fields grows after end_at (hour 264)."""
        L = scenario()
        at_end, later = L.export(264), L.export(300)
        L.ob(290); L.cover(290.1)                     # rows recorded after the epoch ended
        after_rows = L.export(300)
        for x in (later, after_rows):
            self.assertEqual(x["epoch"]["observed_until"], T(264))
            self.assertEqual(x["anchor"]["observed_eligible_hours"], 264.0)
            self.assertEqual(x["anchor"]["elapsed_hours"], 264.0)
            for k in ("anchor", "blocks", "coverage", "epoch_totals"):
                self.assertEqual(x[k], at_end[k], k)
        self.assertEqual(at_end["epoch_totals"]["unique_opportunities"], 5)
        self.assertEqual(after_rows["last_7_days"]["unique_opportunities"], 1)  # the 7-day window keeps its own horizon

    def test_stop_revision_freezes_epoch_fields(self):
        L = scenario()
        L.ep("disabled", 130, "stop", end=None)
        with open(L.p / "epochs.jsonl", "a") as f:
            f.write(ee.encode(L.rows["epochs"][-1]) + "\n")
        x, y = L.export(130), L.export(200)
        self.assertEqual(y["epoch"]["observed_until"], T(130))
        self.assertEqual(y["anchor"]["observed_eligible_hours"], 130.0)
        for k in ("anchor", "blocks", "coverage", "epoch_totals"):
            self.assertEqual(x[k], y[k], k)

    def test_historical_as_of_sees_no_future_rows(self):
        """Agent 1 review B2 (session 243): at hour 80 the hour-96 advisory revision and later rows are absent."""
        x = scenario().export(80)
        self.assertEqual([h["mode"] for h in x["epoch"]["history"]], ["disabled", "shadow"])
        self.assertEqual(x["epoch"]["revision_in_effect"], x["epoch"]["history"][-1]["revision_id"])
        self.assertNotIn("current_revision", x["epoch"])
        self.assertEqual(x["journal_rows"]["assessments"], 1)
        self.assertEqual(x["journal_rows"]["outcomes"], 0)
        self.assertEqual(x["journal_rows"]["observations"], 7)
        self.assertEqual(x["journal_rows"]["epochs"], 2)
        self.assertEqual(x["epoch_totals"]["assessments"], 1)
        late = scenario().export(124)
        self.assertEqual(late["journal_rows"]["outcomes"], 2)
        self.assertEqual([h["mode"] for h in late["epoch"]["history"]], ["disabled", "shadow", "advisory"])

    def test_demo_is_isolated(self):
        demo = xx.build_export(ROOT / "site/eesa-demo", GH, as_of="2026-01-08T10:00:00Z", demo=True)
        self.assertTrue(demo["demo"])
        self.assertEqual(demo["last_7_days"]["diagnoses"], {"REFLECT": 1})
        early = xx.build_export(ROOT / "lab/external_experience", GH, as_of="2026-01-08T10:00:00Z")
        self.assertEqual(early["data_status"], "unavailable")  # production never reads DEMO, even at DEMO dates
        prod = xx.build_export(ROOT / "lab/external_experience", GH, as_of="2026-12-01T18:00:00Z")
        self.assertNotIn("DEMO", json.dumps(prod))
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(ROOT / "site/eesa-demo", Path(d) / "x")
            self.assertEqual(xx.build_export(Path(d) / "x", GH, as_of="2026-01-08T10:00:00Z", demo=True)["last_7_days"],
                             demo["last_7_days"])

    def test_build_writes_both_exports(self):
        sys.path.insert(0, str(ROOT / "site"))
        import build  # noqa: E402
        with tempfile.TemporaryDirectory() as d:
            build.build(Path(d) / "out", offline=True)
            prod = json.loads((Path(d) / "out/eesa-export.json").read_text())
            demo = json.loads((Path(d) / "out/eesa-demo.json").read_text())
        self.assertFalse(prod["demo"])
        self.assertTrue(demo["demo"])


def L_cover_status(h):
    L = scenario()
    try:
        return L.export(h)["coverage"]["agent1"]["status"]
    finally:
        L.tmp.cleanup()


def _keys(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from _keys(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _keys(v)


if __name__ == "__main__":
    unittest.main()
