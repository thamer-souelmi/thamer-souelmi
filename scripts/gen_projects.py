"""Projects table — glass matrix of selected work with aligned columns and stack chips."""

from __future__ import annotations

from xml.sax.saxutils import escape

from gen_common import (
    BLUE,
    FONT,
    GRAY,
    GREEN,
    INDIGO,
    MONO,
    ORANGE,
    PINK,
    PURPLE,
    SILVER,
    TEAL,
    WHITE,
    YELLOW,
    card_gradients,
    chip_markup,
    text_width,
)

W = 880
PAD = 24
ROW_W = W - 2 * PAD  # 832
ROW_H = 86
ROW_GAP = 10
CARD_R = 16
TABLE_Y = 88
BOTTOM_PAD = 22

# Column layout relative to row card (0..832)
PROJ_TEXT_X = 66
DESC_X = 252
DESC_W = 340
STACK_X = 604
STACK_W = ROW_W - STACK_X - 16  # 212

CHIP_H = 21
CHIP_R = 10.5
CHIP_PAD_X = 8
CHIP_GAP_X = 6
CHIP_GAP_Y = 6
CHIP_FONT = 10.0

PROJ_NAME_SIZE = 14.8
META_SIZE = 11.0
DESC_SIZE = 12.2
DESC_LINE_H = 17.2

STACK_COLORS = {
    "blue": (BLUE, "#7DB8FF"),
    "indigo": (INDIGO, "#A7A4FF"),
    "purple": (PURPLE, "#D3A6FF"),
    "pink": (PINK, "#FF8FA8"),
    "orange": (ORANGE, "#FFC15E"),
    "yellow": (YELLOW, "#FFE066"),
    "green": (GREEN, "#6EE787"),
    "teal": (TEAL, "#8BE0FF"),
}

PROJECTS = [
    {
        "name": "Career",
        "meta": "Allence Tunisie",
        "desc": (
            "AI-assisted recruitment platform: CV analysis, job matching, AI-assisted "
            "interviews, candidate search and quizzes"
        ),
        "stack": [("Python", "blue"), ("Angular", "pink"), ("Generative AI", "green")],
        "icon": ("users-three-duotone", BLUE, INDIGO),
        "accent": BLUE,
        "light": "#6DB4FF",
    },
    {
        "name": "Moveo",
        "meta": "Allence Tunisie",
        "desc": (
            "HR skills & internal mobility platform with AI assistants (career paths, "
            "quizzes, career advice) and MCP integration"
        ),
        "stack": [
            ("Python", "blue"),
            ("Angular", "pink"),
            ("Generative AI", "green"),
            ("MCP", "teal"),
        ],
        "icon": ("compass-duotone", PURPLE, PINK),
        "accent": PURPLE,
        "light": "#D3A6FF",
    },
    {
        "name": "Esprit-Agri-Symfony",
        "meta": "Public repository",
        "desc": (
            "Web & desktop management system for users, products and markets, with "
            "database and access control"
        ),
        "stack": [("Symfony", "purple"), ("JavaFX", "orange")],
        "icon": ("plant-duotone", GREEN, TEAL),
        "accent": GREEN,
        "light": "#6EE787",
    },
    {
        "name": "ERP Platform",
        "meta": "Academic project",
        "desc": "Identity & access management (IAM) modules and real-time messaging",
        "stack": [("Spring Boot", "green"), ("Angular", "pink"), ("WebSocket", "teal")],
        "icon": ("shield-check-duotone", ORANGE, PINK),
        "accent": ORANGE,
        "light": "#FFC15E",
    },
    {
        "name": "DevOps CI/CD Pipeline",
        "meta": "Academic project",
        "desc": (
            "Automated tests, code-quality analysis, artifact publishing, containerization "
            "and monitoring of a Spring Boot application"
        ),
        "stack": [
            ("JUnit", "green"),
            ("SonarQube", "blue"),
            ("Nexus", "indigo"),
            ("Docker", "blue"),
            ("Prometheus", "orange"),
            ("Grafana", "yellow"),
        ],
        "icon": ("git-branch-duotone", TEAL, BLUE),
        "accent": TEAL,
        "light": "#8BE0FF",
    },
]


def _wrap_text(text: str, size: float, weight: int, max_w: float) -> list[str]:
    """Greedy word wrap for a single style."""
    lines: list[str] = []
    current: list[str] = []
    cur_w = 0.0
    space_w = text_width(" ", size, weight, -0.05)
    for word in text.split():
        ww = text_width(word, size, weight, -0.05)
        extra = 0.0 if not current else space_w
        if current and cur_w + extra + ww > max_w:
            lines.append(" ".join(current))
            current = [word]
            cur_w = ww
        else:
            current.append(word)
            cur_w += extra + ww
    if current:
        lines.append(" ".join(current))
    return lines


def _chip_width(label: str) -> int:
    return round(text_width(label, CHIP_FONT, 600, 0.02) + 2 * CHIP_PAD_X)


def _layout_chips(stack: list[tuple[str, str]]) -> list[list[tuple[str, str, int, int]]]:
    """Return rows of (label, colour, x, width) for stack chips."""
    rows: list[list[tuple[str, str, int, int]]] = []
    current: list[tuple[str, str, int, int]] = []
    x = 0
    for label, color in stack:
        w = _chip_width(label)
        if w > STACK_W:
            print(f"  WARN chip too wide: {label} ({w} > {STACK_W})")
        if current and x + w > STACK_W:
            rows.append(current)
            current = []
            x = 0
        current.append((label, color, x, w))
        x += w + CHIP_GAP_X
    if current:
        rows.append(current)
    return rows


def _build_row(project: dict, idx: int, y: int) -> str:
    prefix = f"prj{idx}"
    accent = project["accent"]
    light = project["light"]
    name = project["name"]

    if text_width(name, PROJ_NAME_SIZE, 700, -0.2) > DESC_X - 12 - PROJ_TEXT_X:
        print(f"  WARN project name may collide: {name}")

    desc_lines = _wrap_text(project["desc"], DESC_SIZE, 500, DESC_W)
    if len(desc_lines) > 3:
        print(f"  WARN description wraps to {len(desc_lines)} lines: {name}")

    chip_rows = _layout_chips(project["stack"])
    chips_h = len(chip_rows) * CHIP_H + (len(chip_rows) - 1) * CHIP_GAP_Y
    chips_top = (ROW_H - chips_h) / 2

    icon = project["icon"]
    icon_size = 40
    icon_y = (ROW_H - icon_size) / 2
    icon_svg = chip_markup(
        icon[0], icon[1], icon[2],
        16, icon_y, size=icon_size, radius=11, glyph=26, prefix=f"{prefix}-icon",
    )

    # Description: vertically centre the block of lines.
    desc_first = (ROW_H - (len(desc_lines) - 1) * DESC_LINE_H) / 2 + 3.1
    desc_svg = "\n".join(
        f'    <text x="{DESC_X}" y="{desc_first + i * DESC_LINE_H:.1f}" class="desc">'
        f'{escape(line)}</text>'
        for i, line in enumerate(desc_lines)
    )

    chips_svg = []
    for row_i, row in enumerate(chip_rows):
        row_y = chips_top + row_i * (CHIP_H + CHIP_GAP_Y)
        for label, color, x, w in row:
            chip_accent, chip_light = STACK_COLORS[color]
            chips_svg.append(
                f'    <rect x="{STACK_X + x}" y="{row_y:.1f}" width="{w}" height="{CHIP_H}" '
                f'rx="{CHIP_R}" fill="{chip_accent}" fill-opacity="0.12" '
                f'stroke="{chip_accent}" stroke-opacity="0.32" stroke-width="1"/>\n'
                f'    <text x="{STACK_X + x + CHIP_PAD_X}" y="{row_y + 14.1:.1f}" '
                f'class="chip" fill="{chip_light}">{escape(label)}</text>'
            )
    chips_markup = "\n".join(chips_svg)

    return f"""  <g transform="translate({PAD} {y})">
    <defs>
      <radialGradient id="{prefix}-glow">
        <stop offset="0" stop-color="{accent}" stop-opacity="0.17"/>
        <stop offset="0.55" stop-color="{accent}" stop-opacity="0.05"/>
        <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
      </radialGradient>
      <clipPath id="{prefix}-clip">
        <rect x="0.75" y="0.75" width="{ROW_W - 1.5}" height="{ROW_H - 1.5}" rx="{CARD_R}"/>
      </clipPath>
    </defs>
    <g clip-path="url(#{prefix}-clip)">
      <rect x="0.75" y="0.75" width="{ROW_W - 1.5}" height="{ROW_H - 1.5}" fill="url(#prj-rowFill)"/>
      <rect x="0.75" y="0.75" width="{ROW_W - 1.5}" height="{ROW_H - 1.5}" fill="url(#prj-rowGloss)"/>
      <circle cx="48" cy="{ROW_H / 2:g}" r="132" fill="url(#{prefix}-glow)">
        <animate attributeName="opacity" values="0.65;1;0.65" dur="{5.0 + idx * 0.35:.2f}s" repeatCount="indefinite"/>
      </circle>
      <rect x="0.75" y="22" width="2.6" height="42" rx="1.3" fill="{accent}" fill-opacity="0.9"/>
    </g>
    <rect x="0.75" y="0.75" width="{ROW_W - 1.5}" height="{ROW_H - 1.5}" rx="{CARD_R}" fill="none" stroke="url(#prj-rowBorder)" stroke-width="1.25"/>
    {icon_svg}
    <text x="{PROJ_TEXT_X}" y="39" class="proj-name">{escape(name)}</text>
    <text x="{PROJ_TEXT_X}" y="55.5" class="proj-meta" fill="{light}">{escape(project["meta"])}</text>
{desc_svg}
{chips_markup}
  </g>"""


def build_projects() -> str:
    rows = []
    y = TABLE_Y
    for idx, project in enumerate(PROJECTS):
        rows.append(_build_row(project, idx, y))
        y += ROW_H + ROW_GAP
    H = y - ROW_GAP + BOTTOM_PAD
    rows_svg = "\n".join(rows)

    desc_parts = []
    for project in PROJECTS:
        stack = ", ".join(label for label, _ in project["stack"])
        desc_parts.append(
            f"{project['name']} ({project['meta']}): {project['desc']} Stack: {stack}."
        )
    desc = "Projects table of Thamer Souelmi. " + " ".join(desc_parts)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="prjTitle prjDesc">
  <title id="prjTitle">Projects — Thamer Souelmi</title>
  <desc id="prjDesc">{escape(desc)}</desc>
  <defs>
    {card_gradients("prj")}
    <clipPath id="prjClip"><rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24"/></clipPath>
    <linearGradient id="prj-rowFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.055"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="prj-rowGloss" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.05"/>
      <stop offset="0.6" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="prj-rowBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.17"/>
      <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.055"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.11"/>
    </linearGradient>
    <linearGradient id="prj-hair" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.16"/>
      <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.16"/>
    </linearGradient>
    <radialGradient id="prjAuroraA">
      <stop offset="0" stop-color="{GREEN}" stop-opacity="0.19"/>
      <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="prjAuroraB">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.15"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="prjAuroraC">
      <stop offset="0" stop-color="{PURPLE}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .eyebrow {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {GRAY}; }}
    .eyebrow-r {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {SILVER}; fill-opacity: 0.85; }}
    .th {{ font-family: {MONO}; font-size: 9.6px; font-weight: 600; letter-spacing: 1.45px; fill: {GRAY}; }}
    .proj-name {{ font-family: {FONT}; font-size: {PROJ_NAME_SIZE}px; font-weight: 700; letter-spacing: -0.2px; fill: {WHITE}; }}
    .proj-meta {{ font-family: {FONT}; font-size: {META_SIZE}px; font-weight: 600; letter-spacing: 0.05px; }}
    .desc {{ font-family: {FONT}; font-size: {DESC_SIZE}px; font-weight: 500; letter-spacing: -0.05px; fill: #C7C7D1; }}
    .chip {{ font-family: {FONT}; font-size: {CHIP_FONT}px; font-weight: 600; letter-spacing: 0.02px; }}
  </style>

  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#prj-bg)"/>
  <g clip-path="url(#prjClip)">
    <circle cx="70" cy="0" r="330" fill="url(#prjAuroraA)">
      <animate attributeName="opacity" values="0.6;1;0.6" dur="7.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="850" cy="{H * 0.34:.0f}" r="340" fill="url(#prjAuroraB)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="8.4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="140" cy="{H}" r="320" fill="url(#prjAuroraC)"/>
    <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" fill="url(#prj-gloss)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="none" stroke="url(#prj-border)" stroke-width="1.5"/>

  <text x="{PAD}" y="38" class="eyebrow">PROJECT PORTFOLIO</text>
  <text x="{W - PAD}" y="38" text-anchor="end" class="eyebrow-r">5 PROJECTS · WORK &amp; ACADEMIC</text>
  <text x="{PROJ_TEXT_X}" y="65" class="th">PROJECT</text>
  <text x="{DESC_X}" y="65" class="th">WHAT IT DOES</text>
  <text x="{STACK_X}" y="65" class="th">STACK</text>
  <line x1="{PAD}" y1="76" x2="{W - PAD}" y2="76" stroke="url(#prj-hair)"/>

{rows_svg}
</svg>
"""
