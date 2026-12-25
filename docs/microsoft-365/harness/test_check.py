"""Tests of the harness only; no network, product or infrastructure access."""
import tempfile
import unittest
from pathlib import Path

from check import readiness, validate, valid_file


class HarnessTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.context = "docs/context.md"
        self.evidence = "docs/microsoft-365/harness/evidence/M365-00-result.md"
        for path in (self.context, self.evidence):
            file = self.root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("fixture", encoding="utf-8")
        self.a = {"id": "M365-00", "title": "A", "depends_on": [], "context": [self.context],
                  "gates": [{"id": "done", "description": "Evidence"}]}
        self.b = {"id": "M365-01", "title": "B", "depends_on": ["M365-00"],
                  "context": [self.context], "gates": [{"id": "probe", "description": "Evidence"}]}
        self.workflow = {"schema_version": 1, "common_context": [self.context], "blocks": [self.a, self.b]}
        self.state = {"schema_version": 1, "blocks": {
            "M365-00": {"status": "completed", "evidence": {"done": self.evidence}},
            "M365-01": {"status": "planned", "evidence": {}}}}

    def test_valid_and_ready(self):
        self.assertEqual([], validate(self.root, self.workflow, self.state))
        self.assertTrue(readiness(self.b, self.state)[0])

    def test_blocks_incomplete_dependency(self):
        self.state["blocks"]["M365-00"] = {"status": "planned", "evidence": {}}
        self.assertFalse(readiness(self.b, self.state)[0])
        self.state["blocks"]["M365-01"]["status"] = "in_progress"
        self.assertTrue(any("predecessores" in e for e in validate(self.root, self.workflow, self.state)))

    def test_completed_requires_all_gates(self):
        self.state["blocks"]["M365-00"]["evidence"] = {}
        self.assertTrue(any("completed exige" in e for e in validate(self.root, self.workflow, self.state)))

    def test_missing_context(self):
        self.b["context"] = ["docs/missing.md"]
        self.assertTrue(any("contexto ausente" in e for e in validate(self.root, self.workflow, self.state)))

    def test_invalid_evidence_and_escape(self):
        self.assertFalse(valid_file(self.root, "../outside.md"))
        self.assertFalse(valid_file(self.root, self.context, evidence=True))
        self.state["blocks"]["M365-00"]["evidence"]["done"] = self.context
        self.assertTrue(any("referência inválida" in e for e in validate(self.root, self.workflow, self.state)))

    def test_cannot_reuse_evidence_from_other_block(self):
        self.state["blocks"]["M365-01"]["evidence"]["probe"] = self.evidence
        self.assertTrue(any("referência inválida" in e for e in validate(self.root, self.workflow, self.state)))

    def test_cycle(self):
        self.a["depends_on"] = ["M365-01"]
        self.assertTrue(any("ciclo" in e for e in validate(self.root, self.workflow, self.state)))

    def test_blocked_requires_reason_and_is_not_ready(self):
        self.state["blocks"]["M365-01"]["status"] = "blocked"
        self.assertFalse(readiness(self.b, self.state)[0])
        self.assertTrue(any("motivo obrigatório" in e for e in validate(self.root, self.workflow, self.state)))

    def test_unknown_state_block(self):
        self.state["blocks"]["M365-99"] = {"status": "planned", "evidence": {}}
        self.assertTrue(any("divergem" in e for e in validate(self.root, self.workflow, self.state)))


if __name__ == "__main__":
    unittest.main()
