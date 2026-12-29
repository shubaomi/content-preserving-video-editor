import json
import subprocess
import sys
import unittest
from pathlib import Path

from scripts.focus_run import plan


class FocusRunTests(unittest.TestCase):
    def check_fit(self, proposal, boxes, safe):
        x, y, w, h = proposal["crop"]
        self.assertAlmostEqual(w, h)
        self.assertAlmostEqual(w * proposal["zoom"], 1)
        self.assertTrue(x >= 0 and y >= 0 and x + w <= 1.00000001 and y + h <= 1.00000001)
        for a, b, c, d in boxes:
            for left, size, offset, span, edge, width in (
                (a, c, x, w, safe[0], safe[2]), (b, d, y, h, safe[1], safe[3])
            ):
                self.assertGreaterEqual((left - offset) / span, edge - 1e-8)
                self.assertLessEqual((left + size - offset) / span, edge + width + 1e-8)

    def test_typing_and_confirmation_use_one_view(self):
        boxes = [(0.20, .24, .22, .12), (.29, .41, .12, .04), (.37, .32, .09, .07)]
        safe = (.1, .1, .7, .65)
        result = plan(boxes[:-1], boxes[-1], 2, safe)
        self.assertEqual(result["mode"], "shared")
        self.assertEqual(result["zoom"], 2)
        self.check_fit(result, boxes, safe)

    def test_far_result_and_context_limit_zoom(self):
        boxes = [(.10, .3, .10, .12), (.8, .32, .1, .1), (.5, .5, .1, .1)]
        result = plan(boxes[:1], boxes[1], 2, keep=boxes[2:])
        self.assertEqual(result["mode"], "wider")
        self.assertAlmostEqual(result["zoom"], 1.25)
        self.check_fit(result, boxes, (0, 0, 1, 1))
        self.assertEqual(plan(boxes[1:2], boxes[0], 2, keep=boxes[2:]), result)

    def test_obstruction_is_not_silently_cropped(self):
        result = plan([(0, 0, .1, .1)], (.5, .5, .2, .2), 2, (.1, .1, .8, .8))
        self.assertEqual(result["mode"], "recompose")
        self.assertNotIn("crop", result)

    def test_safe_window_reduces_zoom_or_requires_relayout(self):
        boxes = [(.1, .3, .08, .1), (.22, .3, .08, .1), (.8, .3, .1, .1)]
        safe = (.05, .1, .9, .8)
        result = plan(boxes[:-1], boxes[-1], 2, safe)
        self.assertAlmostEqual(result["zoom"], 1.125)
        self.check_fit(result, boxes, safe)
        blocked = plan(boxes[:-1], boxes[-1], 2, (.1, .1, .7, .8))
        self.assertEqual(blocked, {"mode": "recompose"})

    def test_invalid_or_missing_evidence(self):
        box = (.2, .2, .1, .1)
        for invalid in (None, (), (0, 0, 0, .3), (.8, .2, .3, .1), (0, 0, float("nan"), .2)):
            with self.assertRaises(ValueError):
                plan([box], invalid, 2)
        for zoom in (.9, float("inf")):
            with self.assertRaises(ValueError):
                plan([box], box, zoom)
        with self.assertRaises(ValueError):
            plan([], box, 2)

    def test_cli_keep_bounds(self):
        script = Path(__file__).parents[1] / "scripts" / "focus_run.py"
        out = subprocess.check_output([sys.executable, "-B", str(script),
            "--zoom", "2", "--action", ".12", ".2", ".1", ".1",
            "--result", ".4", ".2", ".05", ".05", "--keep", "0", "0", "1", "1"])
        self.assertEqual(json.loads(out)["crop"], [0, 0, 1, 1])

    def test_cli_keeps_early_feedback_when_there_are_two_results(self):
        script = Path(__file__).parents[1] / "scripts" / "focus_run.py"
        boxes = [(.2, .2, .1, .1), (.83, .30, .1, .1), (.25, .35, .13, .12)]
        out = subprocess.check_output([sys.executable, "-B", str(script),
            "--zoom", "2", "--action", ".2", ".2", ".1", ".1",
            "--result", ".83", ".30", ".1", ".1", "--result", ".25", ".35", ".13", ".12"])
        self.check_fit(json.loads(out), boxes, (0, 0, 1, 1))
