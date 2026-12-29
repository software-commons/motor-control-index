import json
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest
from unittest.mock import patch

import studies
from commons_engine import DataError, Engine, encode


class StudyTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        package = self.tmp / "knowledge.json"
        self.enterContext(patch.object(studies, "STUDIES", package))
        self.doc = studies.build()
        package.write_bytes(encode(self.doc))
        self.search = dict(task="word-copying", sequence="successive-keys",
                           effector="fingers", device="online-keyboard")

    def test_real_trace(self):
        found = studies.query("retrieve", self.search)
        self.assertEqual(found["value"]["matched"], ["typing-transition"])
        self.assertEqual(found["status"], "unqualified")
        row = studies.query("inspect", {"id": "typing-transition"})
        self.assertIn("PMC9356123", row["locator"])
        self.assertIn("Table 3", row["citation"])
        self.assertIn("proxy", row["limitation"])
        self.assertEqual(row["basis"], "reported")
        self.assertEqual(row["evidence"]["status"], "provisional")
        self.assertEqual(row["evidence"], found["trace"][0]["evidence"]["typing-transition"])

    def test_changed_conditions(self):
        args = dict(id="typing-transition", condition="geometry")
        self.assertEqual(studies.query("applicable", args)["missing"], ["geometry"])
        for proposal, expected in (("French-AZERTY-reference", "same"), ("19 mm pitch", "different")):
            answer = studies.query("applicable", dict(args, proposed=proposal))
            self.assertEqual(answer["value"], expected)
        self.assertIsNone(studies.query("applicable", dict(args, condition="posture",
                                                         proposed="seated"))["value"])
        self.assertEqual(studies.query("retrieve", dict(self.search, sequence="ABA"))
                         ["value"]["matched"], [])

    def test_no_inferred_limb_or_measure(self):
        row = studies.query("inspect", {"id": "mouse-correction"})
        self.assertIsNone(row["effector"])
        self.assertIn("Limb use", row["limitation"])
        pair = dict(left="typing-transition", right="finger-repetition")
        result = studies.query("compare", pair)
        self.assertEqual(result["status"], "unresolved")
        self.assertIsNone(result["value"]["geometry"]["equal"])
        self.assertFalse(result["value"]["outcome"]["equal"])
        with self.assertRaises(DataError):
            studies.query("compare", dict(pair, measurement="qualified"))
        with self.assertRaises(ValueError):
            studies.query("rank", pair)

    def test_study_inputs(self):
        shutil.copytree(studies.ROOT / "sces", self.tmp / "sces")
        (self.tmp / "registry").mkdir()
        shutil.copy(studies.ROOT / "registry/study-inputs.json", self.tmp / "registry")
        self.assertEqual(studies.build(self.tmp), self.doc)
        source = self.tmp / "sces/records/source/pmid-35930064--1.json"
        original = source.read_bytes()
        source.write_bytes(original.replace(b"PMC9356123", b"PMC0000000"))
        with self.assertRaisesRegex(ValueError, "changed evidence"):
            studies.build(self.tmp)
        source.write_bytes(original)
        (self.tmp / "sces/publication.json").write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "evidence set"):
            studies.build(self.tmp)

    def test_no_synthetic_rows_and_order(self):
        rows = self.doc["records"]
        self.assertEqual(len(rows), 15)
        self.assertEqual({row["facts"]["area"]["value"] for row in rows},
                         {"M1", "M2", "M3", "M4", "M5", "M6"})
        self.assertFalse(any(row["facts"]["basis"]["value"] != "reported" for row in rows))
        expected = Engine(self.doc).run("retrieve", **self.search)
        rows.reverse()
        self.assertEqual(Engine(self.doc).run("retrieve", **self.search)["value"], expected["value"])

    def test_evidence_withdrawal(self):
        for state in ("withdrawn", "conflicting"):
            self.doc["evidence"]["head-cursor"]["status"] = state
            answer = Engine(self.doc).run("retrieve", **dict.fromkeys(studies.FILTERS, "*"))
            self.assertIn("head-cursor", answer["value"]["unresolved"])
            self.assertNotIn("head-cursor", answer["value"]["matched"])
        self.doc["evidence"]["head-cursor"]["status"] = "provisional"
        self.doc["evidence"]["typing-transition"]["status"] = "withdrawn"
        answer = Engine(self.doc).run("retrieve", **self.search)
        self.assertEqual(answer["status"], "unresolved")
        self.assertIn("typing-transition", answer["value"]["unresolved"])
        self.assertEqual(answer["value"]["matched"], [])

    def test_invalid_missing_request(self):
        for args in (dict(id="bad", condition="geometry"), dict(id="head-cursor", condition=4)):
            with self.assertRaises(ValueError):
                studies.query("applicable", args)
        self.assertEqual(studies.query("applicable", dict(id="head-cursor", condition="geometry",
                                                          proposed=" "))["missing"], ["geometry"])
