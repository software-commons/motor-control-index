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
        for proposal, expected in (("French-AZERTY-reference", None), ("19 mm pitch", None)):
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

    def consumers(self):
        raw = Engine(self.doc)
        return (lambda op, args: raw.run(op, **args)), studies.inspection(self.doc)

    def test_unknown_matrix(self):
        for call in self.consumers():
            for row in self.doc["records"]:
                for key in studies.SETUP:
                    for token in ("unknown", "", " ", " UNKNOWN ", "\t"):
                        args = dict(id=row["id"], condition=key, proposed=token)
                        result = call("applicable", args)
                        self.assertEqual((result["status"], result["value"]), ("unresolved", None))
                        if "missing" in result:
                            self.assertEqual(result["missing"], [key])
                        else:
                            reason = key if row["facts"][key]["value"] is None else "unresolved_proposal"
                            self.assertEqual(result["unknown"], [dict(id=row["id"], field=reason)])
            for token in (False, 1, [], None):
                with self.assertRaises(DataError):
                    call("applicable", dict(id="foot-geometry", condition="posture", proposed=token))
        with self.assertRaises(DataError):
            Engine(self.doc).run("applicable", id="foot-geometry", condition="posture")

    def test_ordered_pairs(self):
        rows = {r["id"]: r["facts"] for r in self.doc["records"]}
        for call in self.consumers():
            for left in rows:
                for right in rows:
                    result = call("compare", dict(left=left, right=right))
                    self.assertEqual(result["status"], "unresolved")
                    missing = set()
                    for key in studies.COMPARE:
                        a, b = (rows[i][key]["value"] for i in (left, right))
                        for i in (left, right):
                            if rows[i][key]["value"] is None:
                                missing.add((i, key))
                        equal = None if None in (a, b) else a == b
                        self.assertEqual(result["value"][key], dict(left=a, right=b, equal=equal))
                    self.assertEqual({(v["id"], v["field"]) for v in result["unknown"]}, missing)

    def test_conditions_and_controls(self):
        for call in self.consumers():
            for key in ("geometry", "pitch", "travel", "layout", "digit_sequence", "grip", "practice"):
                for proposal in ("19 mm pitch", "French-AZERTY-reference", "ABA"):
                    result = call("applicable", dict(id="typing-transition", condition=key, proposed=proposal))
                    self.assertIsNone(result["value"])
                    self.assertEqual(result["unknown"], [dict(id="typing-transition", field=key)])
            for name, key, value, expected in (
                ("typing-transition", "classification", "French-AZERTY-reference", "same"),
                ("foot-geometry", "geometry", "width-2-to-10cm-distance-10-to-100cm", "same"),
                ("foot-geometry", "posture", "seated", "different"),
                ("reach-preparation", "posture", "standing", "different"),
                ("reach-preparation", "posture", "sitting", None),
                ("reach-preparation", "unlisted", "a", "unsupported"),
                ("finger-repetition", "outcome", "typing-speed", None),
            ):
                answer = call("applicable", dict(id=name, condition=key, proposed=value))
                self.assertEqual(answer["value"], expected)
                if expected is None:
                    self.assertEqual(answer["unknown"], [dict(id=name, field="unresolved_proposal")])
        import motor
        examples = motor.read("movements.json")
        self.assertEqual(examples["alternate"]["sequence"], examples["repeat"]["sequence"])
        self.assertNotEqual(examples["alternate"]["strategy"], examples["repeat"]["strategy"])
        diff = Engine(motor.build()).run("compare", left="wide", right="narrow")
        self.assertIs(diff["value"]["geometry"]["equal"], False)

    def test_alternation(self):
        row = studies.query("inspect", dict(id="finger-repetition"))
        self.assertEqual(row["outcome"], "repetition-rate")
        self.assertEqual(row["formula"], "accumulative repetition/frequency")
        self.assertEqual(row["reported_unit"], "keys/s")
        self.assertIn("No conversion", row["unit_caveat"])
        for phrase in ("same correct key", "incorrect keys", "slope"):
            self.assertIn(phrase, row["definitions"])
        self.assertIsNone(row["digit_sequence"])
        self.assertEqual(row["sources"]["definitions"], ["alternation-method", "mapping"])
        for concept in ("speed", "comfort", "fatigue", "layout"):
            for call in self.consumers():
                with self.assertRaises(ValueError):
                    call("rank", dict(by=concept))

    def test_field_states(self):
        for state, status in (("withdrawn", "unresolved"), ("conflicting", "conflicting")):
            name = "foot-geometry"
            self.doc["evidence"][name]["status"] = state
            studies.STUDIES.write_bytes(encode(self.doc))
            for call in self.consumers():
                result = call("applicable", dict(id=name, condition="posture", proposed="seated"))
                self.assertIsNone(result["value"])
                self.assertEqual(result["status"], status)
                self.assertEqual(result["unknown"], [dict(id=name, field="posture")])
                self.assertEqual(result["trace"][0]["evidence"][name]["status"], state)
