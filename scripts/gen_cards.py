"""Bento 'About' grid and tech-stack glass cards."""

from __future__ import annotations

from xml.sax.saxutils import escape

from gen_common import (
    BLUE, FONT, GRAY, GREEN, INDIGO, MONO, ORANGE, PINK, PURPLE, SILVER, TEAL, WHITE,
    card_gradients, chip_markup, text_width,
)

# --------------------------------------------------------------------------- #
# Bento grid (880 x 488) — four 432 x 236 cards with 16px gutters
# --------------------------------------------------------------------------- #

BENTO_W, BENTO_H = 432, 236
BENTO_GAP = 16

BENTO_CSS = f"""
    .eyebrow {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.6px; fill: {GRAY}; }}
    .mono {{ font-family: {MONO}; font-size: 10.5px; font-weight: 500; letter-spacing: 1.2px; fill: {GRAY}; }}
    .row-t {{ font-family: {FONT}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.1px; fill: {WHITE}; }}
    .row-d {{ font-family: {FONT}; font-size: 12.5px; font-weight: 500; fill: {GRAY}; }}
    .title {{ font-family: {FONT}; font-size: 26px; font-weight: 700; letter-spacing: -0.4px; fill: {WHITE}; }}
    .sub {{ font-family: {FONT}; font-size: 14.5px; font-weight: 500; fill: {SILVER}; }}
    .school {{ font-family: {FONT}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.1px; fill: {WHITE}; }}
    .place {{ font-family: {FONT}; font-size: 12.5px; font-weight: 500; fill: {SILVER}; }}
    .lang {{ font-family: {FONT}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.1px; fill: {WHITE}; }}
    .level {{ font-family: {FONT}; font-size: 13px; font-weight: 500; fill: {SILVER}; }}
    .remote {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 1.2px; fill: {GREEN}; }}
"""

RIGHT = BENTO_W - 28  # 404


def _bento_card(prefix: str, x: int, y: int, accent: str, body: str) -> str:
    return f"""  <g transform="translate({x} {y})">
    <defs>
      {card_gradients(prefix)}
      <radialGradient id="{prefix}-glow">
        <stop offset="0" stop-color="{accent}" stop-opacity="0.26"/>
        <stop offset="0.55" stop-color="{accent}" stop-opacity="0.07"/>
        <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
      </radialGradient>
      <clipPath id="{prefix}-clip"><rect x="0.75" y="0.75" width="{BENTO_W - 1.5}" height="{BENTO_H - 1.5}" rx="24"/></clipPath>
    </defs>
    <g clip-path="url(#{prefix}-clip)">
      <rect x="0.75" y="0.75" width="{BENTO_W - 1.5}" height="{BENTO_H - 1.5}" fill="url(#{prefix}-bg)"/>
      <circle cx="380" cy="42" r="150" fill="url(#{prefix}-glow)">
        <animate attributeName="opacity" values="0.55;1;0.55" dur="5.5s" repeatCount="indefinite"/>
      </circle>
      <rect x="0.75" y="0.75" width="{BENTO_W - 1.5}" height="{BENTO_H - 1.5}" fill="url(#{prefix}-gloss)"/>
    </g>
    <rect x="0.75" y="0.75" width="{BENTO_W - 1.5}" height="{BENTO_H - 1.5}" rx="24" fill="none" stroke="url(#{prefix}-border)" stroke-width="1.5"/>
{body}
  </g>"""


def card_currently() -> str:
    chip = chip_markup("briefcase-duotone", BLUE, INDIGO, 360, 24, size=44, radius=12, glyph=30, prefix="cur-chip")
    return f"""    {chip}
    <circle cx="31" cy="37" r="3" fill="{GREEN}">
      <animate attributeName="r" values="3;3.8;3" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="1;0.6;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="31" cy="37" r="3" fill="none" stroke="{GREEN}" stroke-width="1">
      <animate attributeName="r" values="3;10" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.5;0" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="41" y="41" class="eyebrow">CURRENTLY</text>
    <text x="28" y="112" class="title">Allence Tunisie</text>
    <text x="28" y="141" class="sub">Full-Stack · Generative AI · DevOps</text>
    <line x1="28" y1="174" x2="{RIGHT}" y2="174" stroke="#FFFFFF" stroke-opacity="0.08"/>
    <text x="28" y="203" class="mono">SINCE SEPT. 2025</text>
    <text x="{RIGHT}" y="203" text-anchor="end" class="mono">TUNIS, TUNISIA</text>"""


def card_focus() -> str:
    chip = chip_markup("sparkle-duotone", PURPLE, PINK, 360, 24, size=44, radius=12, glyph=30, prefix="foc-chip")
    rows = [
        (BLUE, "DevOps & Infrastructure", "Terraform · Docker · GitLab CI/CD"),
        (PURPLE, "Full-Stack Engineering", "Python · Angular · REST & WebSocket APIs"),
        (ORANGE, "Generative AI", "MCP · AI assistants · OpenCV"),
    ]
    rows_svg = []
    for i, (accent, title, detail) in enumerate(rows):
        y = 94 + i * 46
        rows_svg.append(
            f'    <circle cx="32" cy="{y - 5}" r="3.5" fill="{accent}"/>\n'
            f'    <text x="45" y="{y}" class="row-t">{escape(title)}</text>\n'
            f'    <text x="45" y="{y + 19}" class="row-d">{escape(detail)}</text>'
        )
    return f"""    {chip}
    <text x="28" y="41" class="eyebrow">FOCUS</text>
{chr(10).join(rows_svg)}"""


def card_education() -> str:
    chip = chip_markup("graduation-cap-duotone", ORANGE, PINK, 360, 24, size=44, radius=12, glyph=30, prefix="edu-chip")
    return f"""    {chip}
    <text x="28" y="41" class="eyebrow">EDUCATION</text>
    <text x="28" y="104" class="school">Engineering Degree in Computer Science</text>
    <text x="28" y="126" class="place">ESPRIT · Tunis</text>
    <text x="{RIGHT}" y="126" text-anchor="end" class="mono">2022 – 2025</text>
    <line x1="28" y1="150" x2="{RIGHT}" y2="150" stroke="#FFFFFF" stroke-opacity="0.08"/>
    <text x="28" y="182" class="school">Applied Licence in Electrical Engineering</text>
    <text x="28" y="204" class="place">ISET Sousse · Sousse</text>
    <text x="{RIGHT}" y="204" text-anchor="end" class="mono">2018 – 2022</text>"""


def card_languages() -> str:
    chip = chip_markup("globe-duotone", TEAL, BLUE, 360, 24, size=44, radius=12, glyph=30, prefix="lan-chip")
    rows = [
        (TEAL, "Arabic", "Native"),
        (PURPLE, "French", "Fluent"),
        (ORANGE, "English", "Professional"),
    ]
    rows_svg = []
    for i, (accent, lang, level) in enumerate(rows):
        y = 98 + i * 34
        rows_svg.append(
            f'    <circle cx="32" cy="{y - 5}" r="3.5" fill="{accent}"/>\n'
            f'    <text x="45" y="{y}" class="lang">{escape(lang)}</text>\n'
            f'    <text x="{RIGHT}" y="{y}" text-anchor="end" class="level">{escape(level)}</text>'
        )
    return f"""    {chip}
    <text x="28" y="41" class="eyebrow">LANGUAGES &amp; BASE</text>
{chr(10).join(rows_svg)}
    <line x1="28" y1="190" x2="{RIGHT}" y2="190" stroke="#FFFFFF" stroke-opacity="0.08"/>
    <text x="28" y="215" class="mono">ARIANA, TUNIS · UTC+1</text>
    <text x="{RIGHT}" y="215" text-anchor="end" class="remote">REMOTE-FRIENDLY</text>"""


def build_bento() -> str:
    W = 2 * BENTO_W + BENTO_GAP  # 880
    H = 2 * BENTO_H + BENTO_GAP  # 488
    x2 = BENTO_W + BENTO_GAP    # 448
    y2 = BENTO_H + BENTO_GAP    # 252

    cards = "\n".join([
        _bento_card("cur", 0, 0, BLUE, card_currently()),
        _bento_card("foc", x2, 0, PURPLE, card_focus()),
        _bento_card("edu", 0, y2, ORANGE, card_education()),
        _bento_card("lan", x2, y2, TEAL, card_languages()),
    ])
    desc = (
        "Currently: Full-Stack, Generative AI and DevOps Engineer at Allence Tunisie since September 2025, Tunis, Tunisia. "
        "Focus: DevOps and Infrastructure (Terraform, Docker, GitLab CI/CD); Full-Stack Engineering (Python, Angular, REST and WebSocket APIs); "
        "Generative AI (MCP, AI assistants, OpenCV). "
        "Education: Engineering Degree in Computer Science, ESPRIT Tunis (2022–2025); Applied Licence in Electrical Engineering, ISET Sousse (2018–2022). "
        "Languages: Arabic (Native), French (Fluent), English (Professional). Based in Ariana, Tunis, UTC+1 — remote-friendly."
    )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="bentoTitle bentoDesc">
  <title id="bentoTitle">About Thamer Souelmi — currently, focus, education, languages</title>
  <desc id="bentoDesc">{escape(desc)}</desc>
  <style>{BENTO_CSS}</style>
{cards}
</svg>
"""


# --------------------------------------------------------------------------- #
# Tech-stack cards — glass pills with brand-coloured dots + slow gloss sweep
# --------------------------------------------------------------------------- #

STACK = [
    ("Languages", BLUE, [
        ("Python", "#4B8BBE"), ("Java", "#F89820"), ("Kotlin", "#7F52FF"),
        ("JavaScript", "#F7DF1E"), ("TypeScript", "#3178C6"), ("PHP", "#8892BF"),
        ("C", "#A8B9CC"), ("SQL", GRAY),
    ]),
    ("Backend", PURPLE, [
        ("Spring Boot", "#6DB33F"), ("Symfony", "#E8E8ED"),
        ("REST API", GREEN), ("WebSocket", TEAL),
    ]),
    ("Frontend & Mobile", ORANGE, [
        ("Angular", "#DD0031"), ("HTML5", "#E34F26"), ("CSS3", "#4DA3FF"),
        ("Kotlin Multiplatform", "#7F52FF"), ("Jetpack Compose", "#4285F4"),
        ("Compose Multiplatform", INDIGO), ("Flutter", "#54C5F8"),
        ("Android", "#3DDC84"), ("Firebase", "#FFCA28"),
    ]),
    ("DevOps & Infrastructure", TEAL, [
        ("Terraform", "#A067DA"), ("Docker", "#2496ED"), ("Docker Compose", "#2496ED"),
        ("GitLab CI/CD", "#FC6D26"), ("Jenkins", "#E85D4A"), ("Git", "#F05032"),
        ("Nexus", GRAY), ("Linux", "#FCC624"),
    ]),
    ("Quality, Observability & AI", PINK, [
        ("JUnit", GREEN), ("SonarQube", "#4E9BCD"), ("Prometheus", "#E6522C"),
        ("Grafana", "#F46800"), ("OpenCV", "#5C3EE8"), ("Generative AI", "#BF5AF2"),
        ("MCP", WHITE),
    ]),
]


def stack_slug(title: str) -> str:
    return title.lower().replace(", ", "-").replace(" & ", "-").replace(" ", "-")


def build_stack_card(title: str, accent: str, items: list[tuple[str, str]], idx: int) -> str:
    W = 880
    pad_x, pad_top, pad_bottom = 26, 22, 24
    pill_h, gap_x, gap_y = 38, 10, 10
    fs, title_fs = 14.5, 17
    content_w = W - pad_x * 2

    placements = []
    x = y = 0
    for label, color in items:
        tw = text_width(label, fs, 600)
        pw = round(15 + 8 + 9 + tw + 15)
        if x > 0 and x + pw > content_w:
            x = 0
            y += pill_h + gap_y
        placements.append((x, y, pw, label, color))
        x += pw + gap_x
    rows = y // (pill_h + gap_y) + 1
    pills_h = rows * pill_h + (rows - 1) * gap_y

    pills_top = pad_top + 36
    H = pills_top + pills_h + pad_bottom
    title_y = pad_top + 18

    pills_svg = []
    for px, py, pw, label, color in placements:
        ax = pad_x + px
        ay = pills_top + py
        pills_svg.append(
            f'  <g>\n'
            f'    <rect x="{ax}" y="{ay}" width="{pw}" height="{pill_h}" rx="{pill_h / 2:g}" fill="#FFFFFF" fill-opacity="0.055" stroke="#FFFFFF" stroke-opacity="0.10"/>\n'
            f'    <circle cx="{ax + 19}" cy="{ay + pill_h / 2:g}" r="4" fill="{color}"/>\n'
            f'    <text x="{ax + 32}" y="{ay + pill_h / 2 + 5.2:.1f}" class="pill-text">{escape(label)}</text>\n'
            f'  </g>'
        )
    pills_svg = "\n".join(pills_svg)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">
  <defs>
    {card_gradients("stk")}
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.065"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="stkClip"><rect x="0" y="0" width="{W}" height="{H}" rx="24"/></clipPath>
  </defs>
  <style>
    .title {{ font-family: {FONT}; font-size: {title_fs}px; font-weight: 700; letter-spacing: 0.1px; fill: {WHITE}; }}
    .idx {{ font-family: {MONO}; font-size: 11px; font-weight: 500; letter-spacing: 1.5px; fill: #55555C; }}
    .pill-text {{ font-family: {FONT}; font-size: {fs}px; font-weight: 600; fill: #E8E8ED; }}
  </style>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#stk-bg)"/>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#stk-gloss)"/>
  <g clip-path="url(#stkClip)">
    <g transform="skewX(-22)">
      <rect x="-620" y="-40" width="170" height="{H + 60}" fill="url(#sweep)">
        <animate attributeName="x" values="-620;-620;1500;1500" keyTimes="0;0.72;0.98;1" dur="13s" begin="{idx * 1.1:.1f}s" repeatCount="indefinite"/>
      </rect>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="none" stroke="url(#stk-border)" stroke-width="1.5"/>
  <rect x="{pad_x}" y="{pad_top + 4}" width="5" height="17" rx="2.5" fill="{accent}"/>
  <text x="{pad_x + 17}" y="{title_y}" class="title">{escape(title)}</text>
  <text x="{W - pad_x}" y="{title_y}" text-anchor="end" class="idx">{idx + 1:02d}</text>
{pills_svg}
</svg>
"""
