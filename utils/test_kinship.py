"""Focused fixtures for the story lint gate. Run with python utils/test_kinship.py."""
import unittest
from pathlib import Path

from canon_kinship import declarations, edge
from lint_story import check_kinship


def check(**people):
    return check_kinship({key: (Path(key + ".json"), {"type": "character", **data})
                          for key, data in people.items()})


class KinshipTest(unittest.TestCase):
    def test_reciprocal(self):
        people = dict(a={"relations": {"children": ["b"], "spouse": None}},
                      b={"relations": {"parent": "a"}})
        self.assertEqual(check(**people), ([], []))
        self.assertEqual({edge(s, k, t) for s, k, t, _ in declarations(people)},
                         {("a", "children", "b")})

    def test_missing_inverse(self):
        errors, warnings = check(a={"relations": {"siblings": ["b"]}}, b={})
        self.assertFalse(errors)
        self.assertIn("b.relations.siblings", warnings[0])

    def test_plural_spouse(self):
        self.assertEqual(check(a={"relations": {"spouse": ["b", "c"]}},
                               b={"relations": {"spouse": "a"}},
                               c={"relations": {"spouse": "a"}}), ([], []))

    def test_untyped_cycle(self):
        errors, warnings = check(a={"relations": {"parents": ["b"], "children": ["b"]}},
                                 b={"relations": {"parents": ["a"], "children": ["a"]}})
        self.assertFalse(errors)
        self.assertIn("untyped ancestry cycle", warnings[0])

    def test_isolation(self):
        self.assertEqual(check(a={"reincarnation_of": "b"}, b={},
                               c={"canon": "draft", "relations": {"parents": ["a"]}},
                               d={"sample": True, "relations": {"siblings": ["a"]}}), ([], []))

    def test_invalid_links(self):
        errors, _ = check(a={"relations": {"siblings": ["a", "b", "b", "e"]}},
                          b={}, e={"type": "event"})
        self.assertEqual(len(errors), 3)
        self.assertIn("self-link", errors[0])
        self.assertIn("duplicate", errors[1])
        self.assertIn("siblings[3] -> e: expected a character", errors[2])


if __name__ == "__main__":
    unittest.main()
