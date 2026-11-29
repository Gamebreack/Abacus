"""Tests for the skill-specific content check in scripts/validate.py."""

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import test_validate as tv

validate = tv.validate
SKILL = validate.SKILL


class ContentTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for rel in tv.tracked_files():
            if (tv.ROOT / rel).is_file():
                (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(tv.ROOT / rel, self.root / rel)

    def tearDown(self):
        self._tmp.cleanup()

    def edit(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture text not found in {rel}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def errors(self, check):
        with contextlib.redirect_stdout(io.StringIO()):
            return check(self.root)

    def assertReports(self, check, fragment):
        errors = self.errors(check)
        self.assertTrue(any(fragment in e for e in errors), errors)

    BAR = "2/6 steps [\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591\u2591] 33%"

    def test_repository_passes(self):
        self.assertEqual([], self.errors(validate.check_bars))

    def test_wrong_fill_fails(self):
        bad = self.BAR.replace("\u2588\u2591", "\u2591\u2591", 1)
        self.edit(SKILL, self.BAR, bad)
        self.assertReports(validate.check_bars, "filled cells")

    def test_wrong_width_fails(self):
        self.edit(SKILL, self.BAR, self.BAR.replace("\u2591]", "]", 1))
        self.assertReports(validate.check_bars, "exactly 20 cells")

    def test_wrong_percent_fails(self):
        self.edit(SKILL, self.BAR, self.BAR.replace("33%", "34%"))
        self.assertReports(validate.check_bars, "expected 33%")

    def test_missing_example_fails(self):
        self.edit(SKILL, self.BAR, "2/6 steps")
        self.assertReports(validate.check_bars, "no example header bar")

    def test_half_rounds_up(self):
        self.assertEqual(3, validate.half_up(1, 8, 20))
        self.assertEqual(13, validate.half_up(1, 8, 100))

    def test_nonzero_done_with_zero_total_fails(self):
        self.edit(SKILL, self.BAR, "1/0 steps [" + "\u2591" * 20 + "] 0%")
        self.assertReports(validate.check_bars, "total is 0")

    def test_zero_total_passes(self):
        self.edit(SKILL, self.BAR, "0/0 steps [" + "\u2591" * 20 + "] 0%")
        self.assertEqual([], self.errors(validate.check_bars))

    def test_done_over_total_fails(self):
        self.edit(SKILL, self.BAR, "7/6 steps [" + "\u2588" * 20 + "] 100%")
        self.assertReports(validate.check_bars, "exceeds total")

    README = validate.Path("README.md")

    def readme_bar(self):
        text = (self.root / self.README).read_text(encoding="utf-8")
        return validate.BAR_RE.search(text).group(0)

    def test_readme_sample_drift_fails(self):
        bar = self.readme_bar()
        self.edit(self.README, bar, bar.replace("57%", "58%"))
        self.assertReports(validate.check_bars, "README.md: 4/7: expected 57%")

    def test_readme_malformed_header_fails(self):
        bar = self.readme_bar()
        self.edit(self.README, bar, bar.replace(" 57%", " 57"))
        self.assertReports(validate.check_bars, "header-like line")

    def test_readme_sample_removed_fails(self):
        self.edit(self.README, self.readme_bar(), "Sample removed.")
        self.assertReports(validate.check_bars, "README.md: no example header bar found")

    def test_missing_state_suffix_fails(self):
        text = (self.root / self.README).read_text(encoding="utf-8")
        line = next(l for l in text.splitlines() if validate.BAR_RE.search(l))
        self.edit(self.README, line, line[: line.index("%") + 1])
        self.assertReports(validate.check_bars, "header-like line")
