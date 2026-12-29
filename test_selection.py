import unittest
import studies
from selection import select, identity
from commons_engine import parse


class SelectionTests(unittest.TestCase):
    def setUp(self):
        files = studies.inputs(studies.ROOT)
        self.rows = [parse((studies.ROOT / p).read_bytes()) for p in files if p.startswith("sces/records/")]
        self.name = "typing-transition"
        self.claim = self.get("claim", self.name)
        self.event = self.get("disposition", "decision-" + self.name)
        self.edge = self.get("dependency", "basis-" + self.name)

    def get(self, kind, name):
        return next(r for r in self.rows if identity(r) == (kind, name, 1))

    def picked(self):
        return {c["id"]: c["revision"] for c, _, _ in select(reversed(self.rows))}

    def replace(self, **changes):
        event = dict(self.event, revision=2, replaces={k: self.event[k] for k in ("kind", "id", "revision")})
        event.update(changes)
        self.rows.append(event)
        return event

    def test_conflicting_and_broken_history(self):
        event = self.replace(evidence="conflicting")
        self.assertNotIn(self.name, self.picked())
        event["revision"] = 4
        with self.assertRaises(ValueError):
            self.picked()

    def test_open_conflict_and_withdrawal(self):
        self.rows.append(dict(kind="conflict", id="c", revision=1, claim=self.edge["claim"], status="open"))
        self.assertNotIn(self.name, self.picked())
        self.rows.pop()
        self.replace(verification="invalidated")
        self.assertNotIn(self.name, self.picked())

    def test_source_withdrawal(self):
        self.rows.append(dict(self.event, id="source-event", target=self.edge["basis"],
                              verification="invalidated"))
        self.assertNotIn(self.name, self.picked())

    def test_correction(self):
        target = dict(self.edge["claim"], revision=2)
        self.rows.append(dict(self.claim, revision=2))
        self.assertNotIn(self.name, self.picked())
        self.replace(evidence="superseded", successor=target)
        self.assertNotIn(self.name, self.picked())
        self.rows.extend([dict(self.edge, revision=2, claim=target),
                          dict(self.event, id="decision-new", target=target)])
        self.assertEqual(self.picked()[self.name], 2)
        self.rows.pop()
        self.assertNotIn(self.name, self.picked())
