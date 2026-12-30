#!/usr/bin/env python3
"""Generate the animated SVG assets used by the profile README.

Design language: Apple-style dark glass — deep black cards, soft aurora
gradients, SF-style system typography, mono eyebrows, hairline borders,
rounded corners, and subtle motion everywhere.

Usage:
    python scripts/generate_assets.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen_common import (  # noqa: E402
    ASSETS, BLUE, GREEN, ICONS, INDIGO, ORANGE, PINK, PURPLE, TEAL, YELLOW,
    chip_file, write_asset,
)
from gen_hero import build_cta, build_hero, build_pill, build_ticker  # noqa: E402
from gen_cards import STACK, build_bento, build_stack_card, stack_slug  # noqa: E402
from gen_pipeline import build_pipeline  # noqa: E402
from gen_experience import build_experience  # noqa: E402
from gen_projects import build_projects  # noqa: E402

SECTION_ICONS = {
    "about": ("user-circle-duotone", BLUE, INDIGO),
    "stack": ("stack-duotone", PURPLE, PINK),
    "ship": ("flow-arrow-duotone", TEAL, BLUE),
    "experience": ("briefcase-duotone", ORANGE, PINK),
    "projects": ("rocket-launch-duotone", GREEN, TEAL),
    "stats": ("chart-line-up-duotone", INDIGO, PURPLE),
    "contributions": ("code-duotone", PINK, ORANGE),
}


def main() -> None:
    print("Generating profile assets...")
    write_asset("hero.svg", build_hero())
    write_asset("ticker.svg", build_ticker())
    write_asset("pill-linkedin.svg", build_pill("LinkedIn", "linkedin-logo-fill", "#4DA3FF"))
    write_asset("pill-email.svg", build_pill("Email", "envelope-simple-fill", PINK))
    write_asset("pill-location.svg", build_pill("Ariana, Tunis · Tunisia", "map-pin-fill", TEAL))
    write_asset("bento.svg", build_bento())
    for idx, (title, accent, items) in enumerate(STACK):
        write_asset(f"stack-{stack_slug(title)}.svg", build_stack_card(title, accent, items, idx))
    write_asset("pipeline.svg", build_pipeline())
    write_asset("experience.svg", build_experience())
    write_asset("projects.svg", build_projects())
    write_asset("cta.svg", build_cta())

    ICONS.mkdir(parents=True, exist_ok=True)
    for name, (slug, c1, c2) in SECTION_ICONS.items():
        path = ICONS / f"{name}.svg"
        content = chip_file(slug, c1, c2).strip() + "\n"
        path.write_text(content, encoding="utf-8")
        print(f"  wrote {path.relative_to(ASSETS.parent)} ({len(content)} bytes)")
    print("Done.")


if __name__ == "__main__":
    main()
