"""Suggest a single same-aspect crop for one verified, stable UI interaction."""

import argparse
import json
import math


def _box(values):
    if not isinstance(values, (list, tuple)) or len(values) != 4 or not all(
        type(v) in (int, float) and 0 <= v <= 1 for v in values
    ):
        raise ValueError("expected normalized x y width height")
    x, y, w, h = values
    if not (x < x + w <= 1 and y < y + h <= 1):
        raise ValueError("empty or out-of-frame rectangle")
    return x, y, w, h


def plan(actions, result, zoom, safe=(0, 0, 1, 1), keep=()):
    """Map source boxes into a visible output rectangle without exposing blank edges."""
    if not actions or not isinstance(actions, (tuple, list)):
        raise ValueError("at least one observed action region is required")
    if type(zoom) not in (int, float) or zoom < 1 or not math.isfinite(zoom):
        raise ValueError("zoom must be finite and >= 1")
    boxes = [_box(b) for b in (*actions, result, *keep)]
    safe = _box(safe)
    axes = []
    for i in (0, 1):
        first = min(b[i] for b in boxes)
        last = max(b[i] + b[i+2] for b in boxes)
        axes.append((first, last, safe[i], safe[i+2]))

    # For an isotropic crop, both axes must use the larger required span.
    span = max(1 / zoom, max((b - a) / width for a, b, _, width in axes))
    if span > 1 + 1e-10:
        return {"mode": "recompose"}
    span = min(span, 1.0)
    origin = []
    for a, b, start, width in axes:
        # start <= (a - origin) / span and (b - origin) / span <= start + width.
        low = max(0.0, b - span * (start + width))
        high = min(1 - span, a - span * start)
        if low > high + 1e-10:
            return {"mode": "recompose"}
        centered = (a + b - span * (2 * start + width)) / 2
        origin.append(max(0.0, min(high, max(low, centered))))
    return {
        "mode": "wider" if span > 1 / zoom + 1e-10 else "shared",
        "crop": [*origin, span, span],
        "zoom": 1 / span,
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    rect = dict(nargs=4, type=float, metavar=("X", "Y", "W", "H"))
    cli.add_argument("--action", action="append", required=True, **rect,
                     help="normalized source action box; repeat for related actions")
    cli.add_argument("--result", action="append", required=True, **rect,
                     help="normalized source feedback box; repeat for multiple results")
    cli.add_argument("--keep", action="append", default=[], **rect,
                     help="another source box to keep visible, not an obstruction")
    cli.add_argument("--safe", default=(0, 0, 1, 1), **rect,
                     help="normalized unobstructed output area in the same-aspect view")
    cli.add_argument("--zoom", required=True, type=float, help="maximum magnification (>= 1)")
    args = cli.parse_args()
    try:
        result, *others = args.result
        print(json.dumps(plan(args.action, result, args.zoom, args.safe, args.keep + others)))
    except ValueError as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
