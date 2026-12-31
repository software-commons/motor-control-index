import unittest
import hashlib
import re
import demo
import json
import jsonschema
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path

from commons_engine import DataError, Engine, encode

import motor


class MotorTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        package = Path(folder.name) / "knowledge.json"
        self.enterContext(patch.object(motor, "PACKAGE", package))
        self.doc = motor.build()
        package.write_bytes(encode(self.doc))
        self.proposal = motor.read("cases.json")[4]["inputs"]

    def test_consumer(self):
        result = demo.demonstrate()
        self.assertEqual(result["unresolved"], ["dispute"])
        self.assertEqual(result["original_differences"], [])
        self.assertEqual(result["changed_differences"], ["posture"])
        self.assertEqual(result["missing"], ["geometry"])
        self.assertEqual(result["comparison_status"], "unqualified")
        for key in ("alternate", "repeat"):
            self.assertEqual(result["matches"][key]["evidence"][key]["locator"],
                             "fixtures/movements.json#/" + key)

    def test_pre_adoption_coverage(self):
        folder = motor.ROOT / "registry/coverage"
        raw = (folder / "snapshots/0.1.0.json").read_bytes()
        coverage = json.loads(raw)
        self.assertEqual(coverage["edition"], "0.1.0")
        schema = json.loads((motor.ROOT / "schemas/domain/coverage.schema.json").read_bytes())
        jsonschema.validate(coverage, schema)
        for key in ("method", "measurement", "oracles"):
            ref = coverage[key]
            path = "docs/measurement-0.1.md" if key == "measurement" else ref["path"]
            data = (motor.ROOT / path).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), ref["sha256"])
        scope = (motor.ROOT / "research/scope.md").read_text(encoding="utf8")
        for name, row in coverage["areas"].items():
            self.assertIn(f"| {name} {row['query']} | {row['context']} | {row['challenge']} |", scope)
            self.assertEqual(row["status"], "unfinished")
            self.assertIn(row["reason"], coverage["blockers"])
            self.assertEqual(row["candidates"], row["included"] + row["excluded"] + row["unresolved"])
            self.assertEqual(row["candidates"], 0)
        self.assertFalse(any(coverage["findings"].values()))
        tests = (motor.ROOT / "docs/measurement.md").read_text(encoding="utf8")
        self.assertEqual(coverage["deferred"], re.findall(r"^\| (T\d+) ", tests, re.M))
        self.assertEqual(set(coverage["operations"]), set(self.doc["rules"]["operations"]))
        for name, row in coverage["operations"].items():
            self.assertCountEqual(row["cases"], [case["case"] for case in motor.read("cases.json")
                                                  if case["operation"] == name])

    def test_oracles(self):
        for case in motor.read("cases.json"):
            with self.subTest(case=case["case"], operation=case["operation"]):
                result = motor.query(case["operation"], case["inputs"])
                self.assertEqual({k: result[k] for k in ("value", "status")}, case["expect"])
                self.assertTrue(result["trace"][0]["evidence"])

    def test_missing(self):
        del self.proposal["geometry"]
        self.assertEqual(motor.query("applicable", self.proposal)["missing"], ["geometry"])
        result = motor.query("compare", dict(left="partial", right="repeat"))
        self.assertIsNone(result["value"]["geometry"]["equal"])
        self.assertEqual(result["unknown"], [dict(id="partial", field="geometry")])

    def test_no_extrapolation(self):
        for name, field, change in [("drill", "outcome", "long-term fatigue"),
                                    ("gaze", "task", "visual detection")]:
            row = motor.read("movements.json")[name]
            args = {k: row[k] for k in motor.read("profile.json")["applicable"]}
            args[field] = change
            result = motor.query("applicable", dict(args, id=name))
            self.assertEqual(result["value"].split(), [field])
            self.assertEqual(result["status"], "unqualified")

    def test_absent_and_unsupported_measurement(self):
        pair = dict(left="alternate", right="repeat")
        self.assertEqual(motor.query("compare", pair)["status"], "unqualified")
        for state in ("incompatible", "unqualified", "qualified"):
            with self.assertRaises(DataError):
                motor.query("compare", dict(pair, measurement=state))
        for name in ("rank", "comfort", "speed-error", "movement-cost", "convert"):
            with self.assertRaisesRegex(ValueError, "No ranking"):
                motor.query(name, dict(pair, travel=10))
        self.assertIn("No ranking", motor.query("compare", pair)["explanation"])

    def test_missing_does_not_hide_invalid_arguments(self):
        for name, args in (("retrieve", {"device": ""}),
                           ("applicable", dict(self.proposal, geometry=None)),
                           ("compare", {"left": "alternate"})):
            with self.subTest(name=name):
                with self.assertRaises(DataError):
                    motor.query(name, dict(args, measurement="qualified"))
        with self.assertRaises(DataError):
            motor.query("compare", {"left": False, "right": " "})
        with self.assertRaises(DataError):
            motor.query("describe", {"measurement": "qualified"})
        with self.assertRaises(DataError):
            motor.query("compare", [])

    def test_excess_arguments_refused_before_writing(self):
        extra = '{"measurement":"qualified"}'
        motor.PACKAGE.write_bytes(b"retain")
        for argv in (["build", extra], ["build", "{}"], ["describe", "{}", extra],
                     ["compare", "{}", extra], ["inspect", '{"id":"rest"}', extra]):
            with self.subTest(argv=argv):
                with self.assertRaises(DataError):
                    motor.main(argv)
                self.assertEqual(motor.PACKAGE.read_bytes(), b"retain")

    def test_inspection_refuses_missing_or_unrecognized_identity(self):
        for value in (None, False, "", " ", "not-a-movement", [], {}):
            with self.subTest(value=value), self.assertRaises(DataError):
                motor.query("inspect", {"id": value})

    def test_missing_string_inputs(self):
        for args in ({"left": "alternate"}, {"left": "alternate", "right": None},
                     {"left": "alternate", "right": " \t"}):
            with self.subTest(args=args):
                self.assertEqual(motor.query("compare", args),
                                 dict(status="unresolved", missing=["right"], value=None))

    def test_rebuild_and_tamper(self):
        self.assertEqual(motor.PACKAGE.read_bytes(), encode(motor.build()))
        self.doc["evidence"]["alternate"]["locator"] = "substitution"
        motor.PACKAGE.write_bytes(encode(self.doc))
        with self.assertRaises(DataError):
            motor.query("inspect", {"id": "alternate"})

    def test_inspection(self):
        record = motor.query("inspect", {"id": "rest"})
        self.assertEqual(record["evidence"]["rest-geometry"]["status"], "inapplicable")
        self.assertEqual(record["record"]["facts"]["basis"]["value"], "simulated")
        self.assertEqual(motor.query("inspect", {"id": "alternate"})["evidence"]["alternate"]
                         ["locator"], "fixtures/movements.json#/alternate")

    def test_discovery_and_extension(self):
        self.assertEqual(set(motor.query("describe", {})["operations"]),
                         {"retrieve", "applicable", "compare"})
        rows = motor.read("movements.json")
        rows["third"] = dict(rows["repeat"], strategy="middle-index-middle")
        profile = motor.read("profile.json")
        profile["edition"] = "0.2.0"
        extended = motor.project(rows, profile)
        extended["rules"]["operations"]["same-task"] = motor.operation(
            "rule", "Compare only task names", inputs={"task": "string"}, output="boolean",
            expression={"eq": [{"field": "task"}, {"input": "task"}]})
        reader = Engine(extended)
        self.assertTrue(reader.run("same-task", id="third", task="type")["value"])
        answer = reader.run("retrieve", **motor.read("cases.json")[3]["inputs"])
        self.assertIn("third", answer["value"]["matched"])
        rows["third"]["basis"] = "observed"
        with self.assertRaises(ValueError):
            motor.project(rows, profile)

    def test_schema(self):
        schema = json.loads((motor.ROOT / "schemas/domain/movements.schema.json").read_bytes())
        rows = motor.read("movements.json")
        jsonschema.validate(rows, schema)
        del rows["alternate"]["geometry"]
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(rows, schema)


if __name__ == "__main__":
    unittest.main()
