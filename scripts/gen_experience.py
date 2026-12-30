"""Experience timeline — glass cards on a colour-coded vertical rail."""

from __future__ import annotations

from xml.sax.saxutils import escape

from gen_common import (
    BLUE, FONT, GRAY, GREEN, INDIGO, MONO, ORANGE, PINK, PURPLE, SILVER, TEAL, WHITE, YELLOW,
    card_gradients, chip_markup, text_width,
)

W = 880
PAD = 24
RAIL_X = 38
CARD_X = 66
CARD_W = W - CARD_X - PAD  # 790
TOP_FIRST = 62

CARD_R = 20
CHIP_SIZE = 44
CHIP_X = 22
CHIP_Y = 20
TITLE_X = 80
TITLE_SIZE = 17.6
COMPANY_SIZE = 13.2
BULLET_SIZE = 13.2
LINE_H = 19.2
BULLET_GAP = 5.2
BOTTOM_PAD = 22


def _mono_width(text: str, size: float, spacing: float) -> float:
    return len(text) * size * 0.61 + max(0, len(text) - 1) * spacing


ROLES = [
    {
        "company": "Allence Tunisie",
        "title": "Full-Stack, Generative AI & DevOps Engineer",
        "period": "JUL. 2026 — PRESENT",
        "current": True,
        "icon": ("briefcase-duotone", BLUE, INDIGO),
        "accent": BLUE,
        "light": "#6DB4FF",
        "bullets": [
            (
                "DevOps & infrastructure migration:",
                "migrating the infrastructure and its Terraform state, adapting tooling and "
                "GitLab CI/CD pipelines to the migrated environments, and fixing version "
                "reports and archive dependency/metadata packaging.",
            ),
            (
                "Career (AI-assisted recruitment platform):",
                "CV analysis, job matching, AI-assisted interviews, candidate search and "
                "quizzes — full-stack contributions with a Python back-end and Angular front-end.",
            ),
            (
                "Moveo (HR skills & internal mobility platform):",
                "generative-AI features and integration of the Model Context Protocol (MCP).",
            ),
        ],
    },
    {
        "company": "ACTIA Engineering Services",
        "title": "End-of-Studies Intern — Cross-Platform Mobile",
        "period": "FEB. 2025 — AUG. 2025",
        "current": False,
        "icon": ("device-mobile-duotone", PURPLE, PINK),
        "accent": PURPLE,
        "light": "#D3A6FF",
        "bullets": [
            (
                None,
                "Developed a Kotlin Multiplatform + Jetpack Compose app for real-time "
                "monitoring of an electric bike.",
            ),
            (
                None,
                "Implemented Bluetooth Low Energy (BLE) communication for diagnostics and live "
                "data, backed by Firebase and REST APIs.",
            ),
        ],
    },
    {
        "company": "ACTIA Engineering Services",
        "title": "Software Development Intern",
        "period": "JUL. 2024 — SEPT. 2024",
        "current": False,
        "icon": ("code-duotone", TEAL, BLUE),
        "accent": TEAL,
        "light": "#8BE0FF",
        "bullets": [
            (
                None,
                "Built a Flutter app for testing and validating embedded e-bike systems; "
                "worked in Agile/Scrum sprints.",
            ),
        ],
    },
    {
        "company": "Capgemini Tunis",
        "title": "Immersion Intern",
        "period": "JUL. 2023 — SEPT. 2023",
        "current": False,
        "icon": ("eye-duotone", ORANGE, PINK),
        "accent": ORANGE,
        "light": "#FFC15E",
        "bullets": [
            (
                None,
                "Designed a driver-drowsiness detection model using Python and OpenCV.",
            ),
        ],
    },
]


# --------------------------------------------------------------------------- #
# Text layout
# --------------------------------------------------------------------------- #

def _wrap_bullet(label: str | None, detail: str, max_w: float) -> list[list[tuple[str, str]]]:
    """Greedy word-wrap returning lines of (text, style) runs.

    style is "label" (bold white) or "detail" (regular silver).
    """
    tokens: list[tuple[str, str]] = []
    if label:
        tokens.extend((w, "label") for w in label.split())
    tokens.extend((w, "detail") for w in detail.split())

    space_w = text_width(" ", BULLET_SIZE, 500)
    lines: list[list[tuple[str, str]]] = []
    current: list[tuple[str, str]] = []
    cur_w = 0.0
    for word, style in tokens:
        weight = 700 if style == "label" else 500
        ww = text_width(word, BULLET_SIZE, weight, -0.05)
        extra = 0.0 if not current else space_w
        if current and cur_w + extra + ww > max_w:
            lines.append(current)
            current = [(word, style)]
            cur_w = ww
        else:
            current.append((word, style))
            cur_w += extra + ww
    if current:
        lines.append(current)

    # Merge consecutive tokens of the same style into runs.
    merged: list[list[tuple[str, str]]] = []
    for line in lines:
        runs: list[tuple[str, str]] = []
        for word, style in line:
            if runs and runs[-1][1] == style:
                runs[-1] = (runs[-1][0] + " " + word, style)
            else:
                runs.append((word, style))
        merged.append(runs)
    return merged


def _date_pill(text: str, y: int, accent: str, current: bool, right_edge: int) -> tuple[int, str]:
    """Right-aligned pill. Returns (left_x, markup)."""
    size, spacing, h, pad = 9.8, 0.9, 24, 12
    tw = _mono_width(text, size, spacing)
    dot_extra = 11 if current else 0
    w = int(round(tw + 2 * pad + dot_extra))
    x = right_edge - w
    fill = GREEN if current else "#FFFFFF"
    fill_op = "0.13" if current else "0.055"
    stroke = GREEN if current else "#FFFFFF"
    stroke_op = "0.38" if current else "0.14"
    txt_fill = "#6EE787" if current else "#B8B8C2"
    dot = ""
    if current:
        dot = (
            f'<circle cx="{x + pad + 3}" cy="{y + h / 2:g}" r="3" fill="{GREEN}">'
            f'<animate attributeName="opacity" values="1;0.45;1" dur="2s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    tx = x + pad + dot_extra
    markup = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" fill-opacity="{fill_op}" '
        f'stroke="{stroke}" stroke-opacity="{stroke_op}"/>'
        f'{dot}'
        f'<text x="{tx}" y="{y + 15.8:g}" class="pill" fill="{txt_fill}">{escape(text)}</text>'
    )
    return x, markup


def _build_card(role: dict, idx: int) -> tuple[int, str]:
    accent = role["accent"]
    light = role["light"]
    current = role["current"]
    c = CARD_W
    prefix = f"exp{idx}"

    # ---- measure content first ----
    text_x = 98  # relative to card
    bullet_cx = 84
    max_w = c - 22 - text_x  # 670

    wrapped = [_wrap_bullet(label, detail, max_w) for label, detail in role["bullets"]]
    total_lines = sum(len(lines) for lines in wrapped)
    n_bullets = len(wrapped)
    first_base = 106.0
    last_base = first_base + (total_lines - 1) * LINE_H + (n_bullets - 1) * BULLET_GAP
    card_h = int(round(last_base + BOTTOM_PAD))

    # ---- header ----
    chip = chip_markup(role["icon"][0], role["icon"][1], role["icon"][2],
                       CHIP_X, CHIP_Y, size=CHIP_SIZE, radius=12, glyph=29, prefix=f"{prefix}-chip")
    pill_x, pill_svg = _date_pill(role["period"], 20, accent, current, c - 22)
    title_w = text_width(role["title"], TITLE_SIZE, 700, -0.2)
    title_avail = pill_x - 14 - TITLE_X
    if title_w > title_avail:
        print(f"  WARN {prefix} title may collide with pill: {title_w:.0f} > {title_avail}")

    header = f"""    <text x="{TITLE_X}" y="38.5" class="role">{escape(role["title"])}</text>
    <text x="{TITLE_X}" y="61" class="company" fill="{light}">{escape(role["company"])}</text>
    <line x1="22" y1="82" x2="{c - 22}" y2="82" stroke="#FFFFFF" stroke-opacity="0.08"/>
    {pill_svg}"""

    # ---- bullets ----
    bullets_svg = []
    baseline = first_base
    for lines in wrapped:
        bullets_svg.append(
            f'    <circle cx="{bullet_cx}" cy="{baseline - 4.3:.1f}" r="5.4" fill="{accent}" fill-opacity="0.16"/>\n'
            f'    <circle cx="{bullet_cx}" cy="{baseline - 4.3:.1f}" r="2.5" fill="{light}"/>'
        )
        for runs in lines:
            spans = " ".join(
                f'<tspan class="{"b-label" if style == "label" else "b-detail"}">{escape(seg)}</tspan>'
                for seg, style in runs
            )
            bullets_svg.append(f'    <text x="{text_x}" y="{baseline:.1f}">{spans}</text>')
            baseline += LINE_H
        baseline += BULLET_GAP
    bullets_markup = "\n".join(bullets_svg)

    # ---- card shell ----
    border = (
        f'<rect x="0.75" y="0.75" width="{c - 1.5}" height="{card_h - 1.5}" rx="{CARD_R}" fill="none" '
        f'stroke="{accent}" stroke-opacity="0.42" stroke-width="1.5"/>'
        if current else
        f'<rect x="0.75" y="0.75" width="{c - 1.5}" height="{card_h - 1.5}" rx="{CARD_R}" fill="none" '
        f'stroke="url(#{prefix}-border)" stroke-width="1.5"/>'
    )
    border_defs = "" if current else card_gradients(prefix)
    glow_opacity = "0.34" if current else "0.20"
    return card_h, f"""  <g transform="translate({CARD_X} {role['_y']})">
    <defs>
      {border_defs}
      <linearGradient id="{prefix}-fill" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.07"/>
        <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.025"/>
      </linearGradient>
      <linearGradient id="{prefix}-gloss" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.06"/>
        <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0"/>
      </linearGradient>
      <radialGradient id="{prefix}-glow">
        <stop offset="0" stop-color="{accent}" stop-opacity="{glow_opacity}"/>
        <stop offset="0.55" stop-color="{accent}" stop-opacity="0.06"/>
        <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
      </radialGradient>
      <clipPath id="{prefix}-clip"><rect x="0.75" y="0.75" width="{c - 1.5}" height="{card_h - 1.5}" rx="{CARD_R}"/></clipPath>
    </defs>
    <g clip-path="url(#{prefix}-clip)">
      <rect x="0.75" y="0.75" width="{c - 1.5}" height="{card_h - 1.5}" fill="url(#{prefix}-fill)"/>
      <rect x="0.75" y="0.75" width="{c - 1.5}" height="{card_h - 1.5}" fill="url(#{prefix}-gloss)"/>
      <circle cx="{c - 90}" cy="6" r="190" fill="url(#{prefix}-glow)">
        <animate attributeName="opacity" values="0.6;1;0.6" dur="{5.2 + idx * 0.45:.2f}s" repeatCount="indefinite"/>
      </circle>
    </g>
    {border}
    {chip}
{header}
{bullets_markup}
  </g>"""


def build_experience() -> str:
    # ---- first pass: lay out cards vertically ----
    y = TOP_FIRST
    for i, role in enumerate(ROLES):
        role["_y"] = y
        # card height depends only on wrapped bullets; compute via helper copy
        wrapped = [_wrap_bullet(label, detail, CARD_W - 22 - 98) for label, detail in role["bullets"]]
        total_lines = sum(len(lines) for lines in wrapped)
        last_base = 106.0 + (total_lines - 1) * LINE_H + (len(wrapped) - 1) * BULLET_GAP
        h = int(round(last_base + BOTTOM_PAD))
        y += h + 14
    H = y - 14 + 22

    cards = "\n".join(_build_card(role, i)[1] for i, role in enumerate(ROLES))

    # ---- timeline rail ----
    first_cy = TOP_FIRST + 42
    last_cy = ROLES[-1]["_y"] + 42
    rail_path = f"M {RAIL_X} {first_cy} L {RAIL_X} {last_cy}"
    nodes = []
    connectors = []
    for i, role in enumerate(ROLES):
        cy = role["_y"] + 42
        accent = role["accent"]
        light = role["light"]
        connectors.append(
            f'  <line x1="{RAIL_X + 8}" y1="{cy}" x2="{CARD_X - 2}" y2="{cy}" stroke="{accent}" '
            f'stroke-opacity="0.35" stroke-width="1.4"/>'
        )
        if role["current"]:
            nodes.append(f"""  <g>
    <circle cx="{RAIL_X}" cy="{cy}" r="9" fill="{GREEN}" fill-opacity="0.16">
      <animate attributeName="r" values="8;15;8" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0;0.7" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{RAIL_X}" cy="{cy}" r="6.5" fill="#0B0F0D" stroke="{GREEN}" stroke-width="2.2"/>
    <circle cx="{RAIL_X}" cy="{cy}" r="2.8" fill="{GREEN}"/>
  </g>""")
        else:
            nodes.append(f"""  <g>
    <circle cx="{RAIL_X}" cy="{cy}" r="10" fill="{accent}" fill-opacity="0.14"/>
    <circle cx="{RAIL_X}" cy="{cy}" r="6.5" fill="#0B0B11" stroke="{accent}" stroke-width="2.2"/>
    <circle cx="{RAIL_X}" cy="{cy}" r="2.4" fill="{light}"/>
  </g>""")
    nodes_svg = "\n".join(nodes)
    connectors_svg = "\n".join(connectors)

    # ---- outer panel ----
    outer_clip = (
        f'<clipPath id="expClip"><rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24"/></clipPath>'
    )
    desc_parts = []
    for role in ROLES:
        segment = f"{role['title']} at {role['company']} ({role['period'].title().replace('Jul.', 'Jul').replace('Sept.', 'Sept')})."
        for label, detail in role["bullets"]:
            segment += " " + ((label + " " if label else "") + detail)
        desc_parts.append(segment)
    desc = "Experience of Thamer Souelmi. " + " ".join(desc_parts)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="expTitle expDesc">
  <title id="expTitle">Experience — Thamer Souelmi</title>
  <desc id="expDesc">{escape(desc)}</desc>
  <defs>
    {card_gradients("exp")}
    {outer_clip}
    <linearGradient id="exp-rail" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.75"/>
      <stop offset="0.36" stop-color="{PURPLE}" stop-opacity="0.55"/>
      <stop offset="0.68" stop-color="{TEAL}" stop-opacity="0.5"/>
      <stop offset="1" stop-color="{ORANGE}" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="expAuroraA">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="expAuroraB">
      <stop offset="0" stop-color="{PURPLE}" stop-opacity="0.16"/>
      <stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="expAuroraC">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .eyebrow {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {GRAY}; }}
    .eyebrow-r {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {SILVER}; fill-opacity: 0.85; }}
    .role {{ font-family: {FONT}; font-size: {TITLE_SIZE}px; font-weight: 700; letter-spacing: -0.25px; fill: {WHITE}; }}
    .company {{ font-family: {FONT}; font-size: {COMPANY_SIZE}px; font-weight: 600; letter-spacing: -0.05px; }}
    .pill {{ font-family: {MONO}; font-size: 9.8px; font-weight: 600; letter-spacing: 0.9px; }}
    .b-label {{ font-family: {FONT}; font-size: {BULLET_SIZE}px; font-weight: 700; letter-spacing: -0.05px; fill: {WHITE}; }}
    .b-detail {{ font-family: {FONT}; font-size: {BULLET_SIZE}px; font-weight: 500; letter-spacing: -0.05px; fill: #C7C7D1; }}
  </style>

  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#exp-bg)"/>
  <g clip-path="url(#expClip)">
    <circle cx="70" cy="0" r="330" fill="url(#expAuroraA)">
      <animate attributeName="opacity" values="0.6;1;0.6" dur="7s" repeatCount="indefinite"/>
    </circle>
    <circle cx="860" cy="{H * 0.45:.0f}" r="340" fill="url(#expAuroraB)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="8.5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="140" cy="{H}" r="320" fill="url(#expAuroraC)"/>
    <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" fill="url(#exp-gloss)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="none" stroke="url(#exp-border)" stroke-width="1.5"/>

  <text x="{PAD}" y="38" class="eyebrow">CAREER TIMELINE</text>
  <text x="{W - PAD}" y="38" text-anchor="end" class="eyebrow-r">4 ROLES · 2023 — PRESENT</text>

  <!-- timeline rail -->
  <path d="{rail_path}" fill="none" stroke="url(#exp-rail)" stroke-width="2" stroke-linecap="round"/>
  <path id="expRail" d="{rail_path}" fill="none" stroke="none"/>
  <g>
    <circle r="6.5" fill="{TEAL}" opacity="0.22">
      <animateMotion dur="5.6s" repeatCount="indefinite" rotate="auto">
        <mpath href="#expRail" xlink:href="#expRail"/>
      </animateMotion>
    </circle>
    <circle r="2.4" fill="#DFF6FF">
      <animateMotion dur="5.6s" repeatCount="indefinite" rotate="auto">
        <mpath href="#expRail" xlink:href="#expRail"/>
      </animateMotion>
    </circle>
  </g>
{connectors_svg}
{nodes_svg}

{cards}
</svg>
"""
