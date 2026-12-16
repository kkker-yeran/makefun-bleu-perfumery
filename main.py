#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to a file."""

import argparse
import os
import sys
from pathlib import Path

ENTRY = """Inspired-by Bleu: Fresh-Woody Kitchen Perfume (10 g batch)
An original home blend evoking bright citrus, cool spice and dry woods—not the proprietary formula.
Weigh into a clean amber glass bottle on a 0.1 g scale:
Lemon oil 0.6 g; grapefruit oil 0.8 g; mint oil 0.2 g; ginger oil 0.3 g; cedarwood oil 1.2 g; sandalwood oil 0.9 g; incense oil 0.4 g; perfumer's alcohol 5.6 g. Total: 10.0 g.
Add the oils first and swirl gently, then add alcohol, cap tightly, and shake for 20 seconds. Label with the date. Macerate in a cool, dark cupboard for 14 days, shaking each day as citrus softens and woods deepen. Rest 2 more days, then decant into a spray bottle, leaving any sediment behind. Wear 1-2 sprays on wrists.
Safety: patch-test on your inner forearm for 24 hours; stop use if irritation occurs."""


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the perfumery entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if not 1 <= len(ENTRY) <= 800:
        print(f"Invalid entry length: {len(ENTRY)} characters", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    os.chmod(output, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
