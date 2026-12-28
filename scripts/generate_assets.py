#!/usr/bin/env python3
"""Generate the animated SVG assets used by the profile README.

Design language: Apple-style dark glass cards — deep black backgrounds, soft
aurora gradients, SF-style system typography, hairline borders, rounded corners.

Usage:
    python scripts/generate_assets.py
"""

from __future__ import annotations

import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

FONT = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', "
    "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
)

# Apple system colours (dark mode)
BLUE = "#0A84FF"
INDIGO = "#5E5CE6"
PURPLE = "#BF5AF2"
PINK = "#FF375F"
ORANGE = "#FF9F0A"
YELLOW = "#FFD60A"
GREEN = "#30D158"
TEAL = "#64D2FF"
GRAY = "#8E8E93"
SILVER = "#A1A1AA"
WHITE = "#F5F5F7"

NARROW = set("iljtfrI1.,:;'|!()[]·-– ")


def text_width(text: str, size: float, weight: int = 600, letter_spacing: float = 0.0) -> float:
    """Rough advance-width estimate (px) for the system UI font stack."""
    total = 0.0
    for ch in text:
        if ch == " ":
            w = 0.30
        elif ch in NARROW:
            w = 0.36
        elif ch in "mwMW@":
            w = 0.90
        elif ch.isupper():
            w = 0.70
        elif ch.isdigit():
            w = 0.60
        else:
            w = 0.58
        total += w
    weight_scale = 1.04 if weight >= 700 else (0.98 if weight <= 500 else 1.0)
    return total * size * weight_scale + max(0, len(text) - 1) * letter_spacing


def write_asset(name: str, svg: str) -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    path = ASSETS / name
    path.write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"  wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


# --------------------------------------------------------------------------- #
# Hero banner
# --------------------------------------------------------------------------- #

def build_hero() -> str:
    W, H = 880, 290
    cx = W / 2

    # "Open to opportunities" capsule
    label = "OPEN TO OPPORTUNITIES"
    label_w = text_width(label, 11.5, 600, 1.5)
    cap_h = 34
    cap_w = round(18 + 8 + 10 + label_w + 20)
    cap_x = round(cx - cap_w / 2)
    cap_y = 36
    cap_cy = cap_y + cap_h / 2
    dot_cx = cap_x + 22
    cap_text_x = dot_cx + 14
    cap_text_y = cap_cy + 4

    roles = [
        "Full-Stack & DevOps Engineer",
        "Python · Angular · Terraform · Docker",
        "Generative AI & MCP",
    ]
    roles_svg = []
    for i, role in enumerate(roles):
        # role 0 starts mid-fade-in so the line is already visible on first paint
        begin = f"{i * 4 - 0.6:g}s"
        roles_svg.append(
            f'  <text x="{cx:g}" y="208" text-anchor="middle" class="role" opacity="0">'
            f'{escape(role)}'
            f'<animate attributeName="opacity" values="0;1;1;0;0" '
            f'keyTimes="0;0.05;0.30;0.35;1" dur="12s" begin="{begin}" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="212;208;208;204;204" '
            f'keyTimes="0;0.05;0.30;0.35;1" dur="12s" begin="{begin}" repeatCount="indefinite" />'
            f"</text>"
        )
    roles_svg = "\n".join(roles_svg)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">Thamer Souelmi — Full-Stack &amp; DevOps Engineer</title>
  <desc id="desc">Open to opportunities. Full-Stack and DevOps engineer working with Python, Angular, Terraform, Docker, GitLab CI/CD, generative AI and MCP.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0C0C13"/>
      <stop offset="0.55" stop-color="#08080C"/>
      <stop offset="1" stop-color="#050507"/>
    </linearGradient>
    <radialGradient id="gBlue">
      <stop offset="0" stop-color="#0A84FF" stop-opacity="0.55"/>
      <stop offset="0.45" stop-color="#0A84FF" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#0A84FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPurple">
      <stop offset="0" stop-color="#BF5AF2" stop-opacity="0.44"/>
      <stop offset="0.45" stop-color="#BF5AF2" stop-opacity="0.13"/>
      <stop offset="1" stop-color="#BF5AF2" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gTeal">
      <stop offset="0" stop-color="#64D2FF" stop-opacity="0.26"/>
      <stop offset="0.5" stop-color="#64D2FF" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#64D2FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPink">
      <stop offset="0" stop-color="#FF375F" stop-opacity="0.30"/>
      <stop offset="0.5" stop-color="#FF375F" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#FF375F" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#C4C4CE"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.32"/>
      <stop offset="0.4" stop-color="#FFFFFF" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.15"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="#FFFFFF" fill-opacity="0.055"/>
    </pattern>
    <clipPath id="cardClip"><rect x="0" y="0" width="{W}" height="{H}" rx="28"/></clipPath>
  </defs>
  <style>
    .blob {{ will-change: transform; }}
    .b1 {{ transform-origin: 140px 26px; animation: d1 19s ease-in-out infinite alternate; }}
    .b2 {{ transform-origin: 742px 34px; animation: d2 23s ease-in-out infinite alternate; }}
    .b3 {{ transform-origin: 440px 296px; animation: d3 21s ease-in-out infinite alternate; }}
    .b4 {{ transform-origin: 700px 250px; animation: d4 17s ease-in-out infinite alternate; }}
    @keyframes d1 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(64px, 26px) scale(1.16); }} }}
    @keyframes d2 {{ from {{ transform: translate(0px, 0px) scale(1.04); }} to {{ transform: translate(-56px, 38px) scale(0.94); }} }}
    @keyframes d3 {{ from {{ transform: translate(-30px, 0px) scale(1); }} to {{ transform: translate(40px, -24px) scale(1.12); }} }}
    @keyframes d4 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(-44px, -20px) scale(1.1); }} }}
    .name {{ font-family: {FONT}; font-size: 64px; font-weight: 700; letter-spacing: -1.8px; fill: url(#nameGrad); }}
    .role {{ font-family: {FONT}; font-size: 21px; font-weight: 500; letter-spacing: 0.1px; fill: #D6D6DC; }}
    .caption {{ font-family: {FONT}; font-size: 14.5px; font-weight: 500; letter-spacing: 0.2px; fill: #6E6E73; }}
    .capsule-text {{ font-family: {FONT}; font-size: 11.5px; font-weight: 600; letter-spacing: 1.5px; fill: {GREEN}; }}
  </style>
  <g clip-path="url(#cardClip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <circle class="blob b1" cx="140" cy="26" r="250" fill="url(#gBlue)"/>
    <circle class="blob b2" cx="742" cy="34" r="240" fill="url(#gPurple)"/>
    <circle class="blob b3" cx="440" cy="296" r="230" fill="url(#gTeal)"/>
    <circle class="blob b4" cx="700" cy="250" r="190" fill="url(#gPink)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="27.25" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>

  <rect x="{cap_x}" y="{cap_y}" width="{cap_w}" height="{cap_h}" rx="17" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.34" stroke-width="1"/>
  <circle cx="{dot_cx}" cy="{cap_cy:g}" r="4" fill="{GREEN}">
    <animate attributeName="r" values="4;5;4" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0.65;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{dot_cx}" cy="{cap_cy:g}" r="4" fill="none" stroke="{GREEN}" stroke-width="1.2">
    <animate attributeName="r" values="4;11" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.55;0" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="{cap_text_x:g}" y="{cap_text_y:g}" class="capsule-text">{label}</text>

  <text x="{cx:g}" y="164" text-anchor="middle" class="name">Thamer Souelmi</text>

{roles_svg}

  <text x="{cx:g}" y="247" text-anchor="middle" class="caption">Allence Tunisie · Ariana, Tunis · Remote-friendly</text>
</svg>
"""


# --------------------------------------------------------------------------- #
# Contact pills
# --------------------------------------------------------------------------- #

def build_pill(label: str, dot_color: str) -> str:
    fs, h = 15, 36
    pad_l, dot_d, gap, pad_r = 16, 8, 10, 18
    tw = text_width(label, fs, 600)
    w = round(pad_l + dot_d + gap + tw + pad_r)
    cy = h / 2
    dot_cx = pad_l + dot_d / 2
    text_x = pad_l + dot_d + gap
    text_y = cy + fs * 0.35
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="pillBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#17171E"/>
      <stop offset="1" stop-color="#0C0C11"/>
    </linearGradient>
  </defs>
  <style>
    .pill-text {{ font-family: {FONT}; font-size: {fs}px; font-weight: 600; letter-spacing: 0.1px; fill: {WHITE}; }}
  </style>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 0.75:g}" fill="url(#pillBg)" stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="1.5"/>
  <circle cx="{dot_cx:g}" cy="{cy:g}" r="7" fill="{dot_color}" fill-opacity="0.22"/>
  <circle cx="{dot_cx:g}" cy="{cy:g}" r="4" fill="{dot_color}"/>
  <text x="{text_x:g}" y="{text_y:.1f}" class="pill-text">{escape(label)}</text>
</svg>
"""


# --------------------------------------------------------------------------- #
# Tech-stack cards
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


def build_stack_card(title: str, accent: str, items: list[tuple[str, str]]) -> str:
    W = 880
    pad_x, pad_top, pad_bottom = 26, 22, 24
    pill_h, gap_x, gap_y = 38, 10, 10
    fs, title_fs = 14.5, 17
    content_w = W - pad_x * 2

    # flow layout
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
    <linearGradient id="cardBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#111117"/>
      <stop offset="1" stop-color="#0A0A0E"/>
    </linearGradient>
    <linearGradient id="cardBorder" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.05"/>
    </linearGradient>
  </defs>
  <style>
    .title {{ font-family: {FONT}; font-size: {title_fs}px; font-weight: 700; letter-spacing: 0.1px; fill: {WHITE}; }}
    .pill-text {{ font-family: {FONT}; font-size: {fs}px; font-weight: 600; fill: #E8E8ED; }}
  </style>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#cardBg)" stroke="url(#cardBorder)" stroke-width="1.5"/>
  <rect x="{pad_x}" y="{pad_top + 4}" width="5" height="17" rx="2.5" fill="{accent}"/>
  <text x="{pad_x + 17}" y="{title_y}" class="title">{escape(title)}</text>
{pills_svg}
</svg>
"""


# --------------------------------------------------------------------------- #
# Call-to-action banner
# --------------------------------------------------------------------------- #

def build_cta() -> str:
    W, H = 880, 132
    cx = W / 2
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ctaTitle ctaDesc">
  <title id="ctaTitle">Let's build something great together</title>
  <desc id="ctaDesc">Open to DevOps, Full-Stack and AI engineering roles — remote or in Tunisia.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0C0C13"/>
      <stop offset="0.6" stop-color="#08080C"/>
      <stop offset="1" stop-color="#050507"/>
    </linearGradient>
    <radialGradient id="gBlue">
      <stop offset="0" stop-color="#0A84FF" stop-opacity="0.40"/>
      <stop offset="0.5" stop-color="#0A84FF" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#0A84FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPink">
      <stop offset="0" stop-color="#BF5AF2" stop-opacity="0.34"/>
      <stop offset="0.5" stop-color="#BF5AF2" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#BF5AF2" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.28"/>
      <stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.14"/>
    </linearGradient>
    <linearGradient id="ctaGrad" x1="0" y1="0" x2="1" y2="0" spreadMethod="pad">
      <stop offset="0" stop-color="#64D2FF"/>
      <stop offset="0.25" stop-color="#BF5AF2"/>
      <stop offset="0.5" stop-color="#FF375F"/>
      <stop offset="0.75" stop-color="#FF9F0A"/>
      <stop offset="1" stop-color="#64D2FF"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-0.22 0;0.22 0;-0.22 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="cardClip"><rect x="0" y="0" width="{W}" height="{H}" rx="28"/></clipPath>
  </defs>
  <style>
    .blob {{ will-change: transform; }}
    .b1 {{ transform-origin: 130px 30px; animation: d1 15s ease-in-out infinite alternate; }}
    .b2 {{ transform-origin: 760px 110px; animation: d2 18s ease-in-out infinite alternate; }}
    @keyframes d1 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(70px, 20px) scale(1.15); }} }}
    @keyframes d2 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(-60px, -24px) scale(1.12); }} }}
    .cta-title {{ font-family: {FONT}; font-size: 27px; font-weight: 700; letter-spacing: -0.4px; fill: url(#ctaGrad); }}
    .cta-sub {{ font-family: {FONT}; font-size: 15px; font-weight: 500; fill: {SILVER}; }}
  </style>
  <g clip-path="url(#cardClip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <circle class="blob b1" cx="130" cy="30" r="220" fill="url(#gBlue)"/>
    <circle class="blob b2" cx="760" cy="110" r="220" fill="url(#gPink)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="27.25" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>
  <text x="{cx:g}" y="58" text-anchor="middle" class="cta-title">Let&apos;s build something great together.</text>
  <text x="{cx:g}" y="88" text-anchor="middle" class="cta-sub">Open to DevOps, Full-Stack and AI engineering roles — remote or in Tunisia.</text>
</svg>
"""


# --------------------------------------------------------------------------- #
# Section icons (Phosphor duotone, Apple blue tint) from Iconify
# --------------------------------------------------------------------------- #

ICON_NAMES = {
    "about": "user-circle-duotone",
    "stack": "stack-duotone",
    "experience": "briefcase-duotone",
    "projects": "rocket-launch-duotone",
    "stats": "chart-line-up-duotone",
    "contributions": "code-duotone",
}


def fetch_icons() -> None:
    ICONS.mkdir(parents=True, exist_ok=True)
    for name, slug in ICON_NAMES.items():
        url = f"https://api.iconify.design/ph/{slug}.svg?color=%230A84FF"
        req = urllib.request.Request(url, headers={"User-Agent": "profile-assets-generator"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        if b"<svg" not in data:
            raise RuntimeError(f"Unexpected icon response for {slug}")
        path = ICONS / f"{name}.svg"
        path.write_bytes(data)
        print(f"  wrote {path.relative_to(ROOT)} ({len(data)} bytes)")


def main() -> None:
    print("Generating profile assets...")
    write_asset("hero.svg", build_hero())
    write_asset("cta.svg", build_cta())
    write_asset("pill-linkedin.svg", build_pill("LinkedIn", BLUE))
    write_asset("pill-email.svg", build_pill("Email", PINK))
    write_asset("pill-location.svg", build_pill("Ariana, Tunis · Tunisia", TEAL))
    for title, accent, items in STACK:
        slug = (
            title.lower()
            .replace(", ", "-")
            .replace(" & ", "-")
            .replace(" ", "-")
        )
        write_asset(f"stack-{slug}.svg", build_stack_card(title, accent, items))
    fetch_icons()
    print("Done.")


if __name__ == "__main__":
    main()
