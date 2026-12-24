import re
import unittest

from sync_labels import LABELS, changes

WANTED = [{"name": "needs: time", "color": "ffe9de", "description": "Waiting"}]


class Labels(unittest.TestCase):
    def test_github_accepts_every_label(self):
        for label in LABELS:
            self.assertRegex(label["color"], re.compile(r"^[0-9a-fA-F]{6}$"))
            self.assertLessEqual(len(label["description"]), 100)
        self.assertEqual(len(LABELS), len({label["name"].lower() for label in LABELS}))


class Changes(unittest.TestCase):
    def test_creates_a_missing_label(self):
        self.assertEqual([("create", None, WANTED[0])], list(changes(WANTED, [])))

    def test_leaves_a_matching_label_alone(self):
        existing = [{"name": "needs: time", "color": "FFE9DE", "description": "Waiting"}]
        self.assertEqual([], list(changes(WANTED, existing)))

    def test_corrects_colour_description_and_case(self):
        for change in ({"color": "000000"}, {"description": None}, {"name": "Needs: Time"}):
            existing = WANTED[0] | change
            self.assertEqual([("correct", existing["name"], WANTED[0])], list(changes(WANTED, [existing])))

    def test_ignores_other_labels(self):
        existing = [*WANTED, {"name": "aws", "color": "000000", "description": None}]
        self.assertEqual([], list(changes(WANTED, existing)))


if __name__ == "__main__":
    unittest.main()
