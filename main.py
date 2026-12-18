#!/usr/bin/env python3
"""Save the Burnt Rice — a three-step kitchen rescue.

Mechanism: scorched flavour lives in the crust and in the smoky steam
trapped above it, not evenly through the pot. So the entry never stirs
(stirring mixes burnt grains upward) and instead lifts only the clean
top layer, leaving a pale buffer layer as a sacrificial barrier over
the crust. Spreading that rice thin and uncovered on a cold plate
stops residual cooking and vents the smoky steam outward instead of
letting it condense and rain back onto the grains. Finally, a halved
onion rested cut-side down acts as an absorbent deodoriser, pulling
the remaining burnt smell out of the rice before it is removed and
the rice is fluffed and served.

The program is deterministic and standard-library only: it writes the
fixed entry text as UTF-8 to /output/entry.txt, or to the path given
as the first command-line argument.
"""

import re
import sys
from pathlib import Path

ENTRY = (
    "1. Off heat, don't stir: spoon clean top rice onto a cold plate, "
    "leaving a pale buffer over the crust. "
    "2. Spread thin, uncovered, 2 minutes so smoky steam escapes, "
    "not rains back. "
    "3. Rest halved onion cut-side down on it 5 minutes to absorb "
    "burnt smell; remove, fluff, serve."
)


def check_steps(text: str) -> list[str]:
    """Return the 3 step bodies, asserting order and no missing rescue.

    Each step must carry its mechanism, in order: (1) lift clean top
    rice to a cold plate leaving a buffer over the crust, (2) spread
    thin and uncovered so smoky steam vents, (3) rest halved onion
    cut-side down to absorb burnt smell. A missing keyword means a
    step was dropped or reordered, which would break the rescue.
    """
    parts = re.split(r"(?:^|\s)([123])\.\s", text)
    # re.split with one group yields ['', '1', body1, '2', body2, ...]
    labels = parts[1::2]
    bodies = [body.strip() for body in parts[2::2]]
    assert labels == ["1", "2", "3"], (
        f"step order broken: expected ['1', '2', '3'], found {labels}"
    )
    assert len(bodies) == 3 and all(bodies), f"empty step in {bodies!r}"
    required = [
        ("cold plate", "buffer", "crust"),
        ("spread thin", "uncovered", "steam escapes"),
        ("onion", "cut-side down", "absorb", "burnt smell"),
    ]
    for number, (body, keywords) in enumerate(zip(bodies, required), start=1):
        lowered = body.lower()
        missing = [word for word in keywords if word not in lowered]
        assert not missing, f"step {number} missing {missing}: {body!r}"
    return bodies


def self_check(text: str) -> None:
    """Assert the kit constraints: 1-280 chars, exactly 3 numbered steps."""
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in text, "entry must use single spaces (byte-exact output)"
    check_steps(text)


def main() -> None:
    self_check(ENTRY)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
