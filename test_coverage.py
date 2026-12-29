import json
import unittest

import jsonschema
import studies


class CoverageTests(unittest.TestCase):
    def test_bindings(self):
        schema = json.loads((studies.ROOT / "schemas/domain/entity.schema.json").read_bytes())
        identities = set()
        for file in (studies.ROOT / "registry/entities").glob("*/*.json"):
            entity = json.loads(file.read_bytes())
            jsonschema.validate(entity, schema)
            self.assertEqual(entity["id"], file.stem)
            self.assertEqual(entity["id"][-2:], file.parent.name)
            for ref in entity["claims"]:
                name = ref["id"]
                path = studies.ROOT / "sces/records/claim" / f"{name}--{ref['revision']}.json"
                claim = json.loads(path.read_bytes())
                self.assertEqual(claim["subject"], entity["id"])
                self.assertNotIn(name, identities)
                identities.add(name)
        self.assertEqual(identities, {row["id"] for row in studies.build()["records"]} | {studies.METHOD})

    def test_search_and_coverage(self):
        def read(name):
            return json.loads((studies.ROOT / name).read_bytes())

        current = read("registry/coverage/current.json")
        self.assertEqual(current, read("registry/coverage/snapshots/0.3.0.json"))
        jsonschema.validate(current, read("schemas/domain/coverage-0.3.schema.json"))
        previous = read("registry/coverage/snapshots/0.2.0.json")
        for key in ("areas", "findings", "cutoff", "deferred"):
            self.assertEqual(current[key], previous[key])
        self.assertEqual([r["inputs"] for r in read("research/history/cases.json")],
                         [r["inputs"] for r in read("research/cases.json")[:12]])
        candidates = read("research/candidates.json")
        searches = read("research/search.json")
        self.assertEqual(len(searches), 19)
        slots = []
        for name, row in searches.items():
            dates = row["date_keys"]
            self.assertCountEqual(dates, row["returned"])
            eligible = [i for i in dates if dates[i][0] <= current["cutoff"].replace("-", "/")]
            expected = sorted(sorted(eligible, key=int), key=lambda i: dates[i][0], reverse=True)[:10]
            self.assertEqual(row["screened"], expected)
            self.assertEqual(row["dates"], [dates[i][0] for i in expected])
            for pmid in expected:
                self.assertIn(name, candidates[pmid]["passes"])
            slots.extend(expected)
        self.assertEqual((len(slots), len(set(slots)), len(candidates)), (129, 118, 136))
        self.assertEqual(set(slots), {k for k, v in candidates.items()
                                     if v["passes"] != ["targeted-challenge"]})
        projected = {row["id"]: row for row in studies.build()["records"]}
        for key, area in current["areas"].items():
            sample = [v for v in candidates.values() if v["area"] == key]
            self.assertEqual(area["candidates"], len(sample))
            self.assertEqual(area["passes"], sum(k.startswith(key) for k in searches))
            self.assertEqual(len(sample), area["context"] + area["excluded"] + len(area["claims"]))
            for status in ("context", "excluded"):
                self.assertEqual(area[status], sum(r["status"] == status for r in sample))
            self.assertCountEqual(area["claims"], [r["reason"] for r in sample if r["status"] == "included"])
            for claim in area["claims"]:
                self.assertEqual(projected[claim]["facts"]["area"]["value"], key)
        self.assertEqual(current["deferred"], [f"T{i}" for i in range(1, 11)])
        self.assertEqual(set(current["operations"]), set(studies.operations()))
        self.assertEqual(current["findings"]["supported"], len(projected))
        for name, details in current["operations"].items():
            self.assertTrue((studies.ROOT / details["review"]).is_file())
            for file, count in [("research", "study_cases"), ("fixtures", "synthetic_cases")]:
                self.assertEqual(details[count], sum(row["operation"] == name
                                                      for row in read(file + "/cases.json")))
