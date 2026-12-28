"""Hero banner, ticker marquee, contact pills and CTA banner."""

from __future__ import annotations

from xml.sax.saxutils import escape

from gen_common import (
    BLUE, FONT, GRAY, GREEN, MONO, ORANGE, PINK, PURPLE, SILVER, TEAL, WHITE,
    card_gradients, icon_inner, text_width,
)

# --------------------------------------------------------------------------- #
# Hero banner — animated aurora, metallic name with sheen, rotating role pill
# --------------------------------------------------------------------------- #

def build_hero() -> str:
    W, H = 880, 300
    cx = W / 2

    label = "OPEN TO OPPORTUNITIES"
    label_w = text_width(label, 11.5, 600, 1.5)
    cap_h = 34
    cap_w = round(18 + 8 + 10 + label_w + 20)
    cap_x = round(cx - cap_w / 2)
    cap_y = 34
    cap_cy = cap_y + cap_h / 2
    dot_cx = cap_x + 22
    cap_text_x = dot_cx + 14
    cap_text_y = cap_cy + 4

    roles = [
        "Full-Stack & DevOps Engineer",
        "Python · Angular · Terraform · Docker",
        "Generative AI & MCP",
    ]
    widest = max(text_width(r, 21, 500, 0.1) for r in roles)
    pill_w = round(widest + 76)
    pill_x = round(cx - pill_w / 2)
    pill_y, pill_h = 180, 42
    role_base_y = 208

    roles_svg = []
    for i, role in enumerate(roles):
        # role 0 starts mid-fade-in so the line is already visible on first paint
        begin = f"{i * 4 - 0.6:g}s"
        roles_svg.append(
            f'  <text x="{cx:g}" y="{role_base_y}" text-anchor="middle" class="role" opacity="0">'
            f'{escape(role)}'
            f'<animate attributeName="opacity" values="0;1;1;0;0" '
            f'keyTimes="0;0.05;0.30;0.35;1" dur="12s" begin="{begin}" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{role_base_y + 4};{role_base_y};{role_base_y};{role_base_y - 4};{role_base_y - 4}" '
            f'keyTimes="0;0.05;0.30;0.35;1" dur="12s" begin="{begin}" repeatCount="indefinite"/>'
            f'</text>'
        )
    roles_svg = "\n".join(roles_svg)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">Thamer Souelmi — Full-Stack &amp; DevOps Engineer</title>
  <desc id="desc">Open to opportunities. Full-Stack and DevOps engineer working with Python, Angular, Terraform, Docker, GitLab CI/CD, generative AI and MCP. Based in Ariana, Tunis — remote-friendly, at Allence Tunisie.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0C0C13"/>
      <stop offset="0.55" stop-color="#08080C"/>
      <stop offset="1" stop-color="#050507"/>
    </linearGradient>
    <radialGradient id="gBlue">
      <stop offset="0" stop-color="#0A84FF" stop-opacity="0.58"/>
      <stop offset="0.45" stop-color="#0A84FF" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#0A84FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPurple">
      <stop offset="0" stop-color="#BF5AF2" stop-opacity="0.46"/>
      <stop offset="0.45" stop-color="#BF5AF2" stop-opacity="0.13"/>
      <stop offset="1" stop-color="#BF5AF2" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gTeal">
      <stop offset="0" stop-color="#64D2FF" stop-opacity="0.24"/>
      <stop offset="0.5" stop-color="#64D2FF" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#64D2FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPink">
      <stop offset="0" stop-color="#FF375F" stop-opacity="0.30"/>
      <stop offset="0.5" stop-color="#FF375F" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#FF375F" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gAmber">
      <stop offset="0" stop-color="#FF9F0A" stop-opacity="0.22"/>
      <stop offset="0.5" stop-color="#FF9F0A" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#FF9F0A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#BDBDC8"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="0.4" stop-color="#FFFFFF" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="topSheen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.075"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="#FFFFFF" fill-opacity="0.055"/>
    </pattern>
    <filter id="noise" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch" result="n"/>
      <feColorMatrix in="n" type="saturate" values="0"/>
    </filter>
    <clipPath id="cardClip"><rect x="0" y="0" width="{W}" height="{H}" rx="28"/></clipPath>
    <clipPath id="nameClip"><text x="{cx:g}" y="158" text-anchor="middle" class="name">Thamer Souelmi</text></clipPath>
  </defs>
  <style>
    .blob {{ will-change: transform; }}
    .b1 {{ transform-origin: 140px 24px; animation: d1 19s ease-in-out infinite alternate; }}
    .b2 {{ transform-origin: 746px 32px; animation: d2 23s ease-in-out infinite alternate; }}
    .b3 {{ transform-origin: 440px 306px; animation: d3 21s ease-in-out infinite alternate; }}
    .b4 {{ transform-origin: 716px 250px; animation: d4 17s ease-in-out infinite alternate; }}
    .b5 {{ transform-origin: 100px 280px; animation: d5 20s ease-in-out infinite alternate; }}
    @keyframes d1 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(64px, 26px) scale(1.16); }} }}
    @keyframes d2 {{ from {{ transform: translate(0px, 0px) scale(1.04); }} to {{ transform: translate(-56px, 38px) scale(0.94); }} }}
    @keyframes d3 {{ from {{ transform: translate(-30px, 0px) scale(1); }} to {{ transform: translate(40px, -24px) scale(1.12); }} }}
    @keyframes d4 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(-44px, -20px) scale(1.1); }} }}
    @keyframes d5 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(48px, -18px) scale(1.14); }} }}
    .name {{ font-family: {FONT}; font-size: 64px; font-weight: 700; letter-spacing: -1.8px; fill: url(#nameGrad); }}
    .role {{ font-family: {FONT}; font-size: 21px; font-weight: 500; letter-spacing: 0.1px; fill: #E8E8ED; }}
    .caption {{ font-family: {FONT}; font-size: 14.5px; font-weight: 500; letter-spacing: 0.2px; fill: #6E6E73; }}
    .capsule-text {{ font-family: {MONO}; font-size: 11px; font-weight: 600; letter-spacing: 1.5px; fill: {GREEN}; }}
  </style>
  <g clip-path="url(#cardClip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <circle class="blob b1" cx="140" cy="24" r="255" fill="url(#gBlue)"/>
    <circle class="blob b2" cx="746" cy="32" r="245" fill="url(#gPurple)"/>
    <circle class="blob b3" cx="440" cy="306" r="235" fill="url(#gTeal)"/>
    <circle class="blob b4" cx="716" cy="250" r="195" fill="url(#gPink)"/>
    <circle class="blob b5" cx="100" cy="280" r="185" fill="url(#gAmber)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" filter="url(#noise)" opacity="0.055"/>
    <rect x="0" y="0" width="{W}" height="170" fill="url(#topSheen)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="27.25" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>

  <rect x="{cap_x}" y="{cap_y}" width="{cap_w}" height="{cap_h}" rx="17" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.34" stroke-width="1"/>
  <circle cx="{dot_cx}" cy="{cap_cy:g}" r="4" fill="{GREEN}">
    <animate attributeName="r" values="4;5;4" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0.65;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{dot_cx}" cy="{cap_cy:g}" r="4" fill="none" stroke="{GREEN}" stroke-width="1.2">
    <animate attributeName="r" values="4;12" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.55;0" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="{cap_text_x:g}" y="{cap_text_y:g}" class="capsule-text">{label}</text>

  <text x="{cx:g}" y="158" text-anchor="middle" class="name">Thamer Souelmi</text>
  <g clip-path="url(#nameClip)">
    <g transform="skewX(-20)">
      <rect x="-480" y="96" width="150" height="96" fill="url(#sheen)">
        <animate attributeName="x" values="-480;-480;1340;1340" keyTimes="0;0.52;0.88;1" dur="9s" repeatCount="indefinite"/>
      </rect>
    </g>
  </g>

  <rect x="{pill_x}" y="{pill_y}" width="{pill_w}" height="{pill_h}" rx="21" fill="#FFFFFF" fill-opacity="0.045" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="1"/>
{roles_svg}

  <text x="{cx:g}" y="256" text-anchor="middle" class="caption">Allence Tunisie · Ariana, Tunis · Remote-friendly</text>
</svg>
"""


# --------------------------------------------------------------------------- #
# Infinite marquee ticker
# --------------------------------------------------------------------------- #

TICKER_ITEMS = [
    ("Python", "#4B8BBE"), ("Angular", "#DD0031"), ("Terraform", "#A067DA"),
    ("Docker", "#2496ED"), ("GitLab CI/CD", "#FC6D26"), ("Spring Boot", "#6DB33F"),
    ("Kotlin", "#7F52FF"), ("Flutter", "#54C5F8"), ("Generative AI", "#BF5AF2"),
    ("MCP", "#F5F5F7"), ("Symfony", "#E8E8ED"), ("Prometheus", "#E6522C"),
    ("Grafana", "#F46800"), ("Linux", "#FCC624"), ("Firebase", "#FFCA28"),
    ("TypeScript", "#3178C6"),
]


def build_ticker() -> str:
    W, H = 880, 46
    fs, ls = 12.5, 1.2

    def draw_seq(x0: float) -> tuple[str, float]:
        parts = []
        x = x0
        for label, color in TICKER_ITEMS:
            tw = text_width(label.upper(), fs, 600, ls)
            parts.append(f'<circle cx="{x + 3.5:.1f}" cy="{H / 2:g}" r="3" fill="{color}"/>')
            parts.append(
                f'<text x="{x + 14:.1f}" y="{H / 2 + 4.3:.1f}" class="tick">{escape(label.upper())}</text>'
            )
            x += 14 + tw + 30
        return "\n        ".join(parts), x - x0

    seq1, L = draw_seq(0)
    seq2, _ = draw_seq(L)
    dur = round(max(24.0, L / 48), 1)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack: Python, Angular, Terraform, Docker, GitLab CI/CD, Spring Boot, Kotlin, Flutter, Generative AI, MCP, Symfony, Prometheus, Grafana, Linux, Firebase, TypeScript">
  <defs>
    <linearGradient id="tickBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#121219"/>
      <stop offset="1" stop-color="#0A0A0F"/>
    </linearGradient>
    <linearGradient id="fadeGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.09" stop-color="#FFFFFF"/>
      <stop offset="0.91" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <mask id="edgeMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect width="{W}" height="{H}" fill="url(#fadeGrad)"/>
    </mask>
    <clipPath id="pillClip"><rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="22.25"/></clipPath>
  </defs>
  <style>
    .tick {{ font-family: {MONO}; font-size: {fs}px; font-weight: 600; letter-spacing: {ls}px; fill: #C7C7CC; }}
  </style>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="22.25" fill="url(#tickBg)" stroke="#FFFFFF" stroke-opacity="0.13" stroke-width="1.5"/>
  <g clip-path="url(#pillClip)">
    <g mask="url(#edgeMask)">
      <g>
        <animateTransform attributeName="transform" type="translate" from="0 0" to="{-L:.1f} 0" dur="{dur}s" repeatCount="indefinite"/>
        {seq1}
        {seq2}
      </g>
    </g>
  </g>
</svg>
"""


# --------------------------------------------------------------------------- #
# Contact pills
# --------------------------------------------------------------------------- #

def build_pill(label: str, icon_slug: str, icon_color: str) -> str:
    fs, h = 15, 36
    pad_l, gap, pad_r, icon_sz = 13, 8, 17, 15
    tw = text_width(label, fs, 600, 0.1)
    w = round(pad_l + icon_sz + gap + tw + pad_r)
    cy = h / 2
    inner = icon_inner(icon_slug, icon_color)
    scale = icon_sz / 256
    ix = pad_l
    iy = (h - icon_sz) / 2
    text_x = pad_l + icon_sz + gap
    text_y = cy + fs * 0.35
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="pillBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#18181F"/>
      <stop offset="1" stop-color="#0C0C11"/>
    </linearGradient>
  </defs>
  <style>
    .pill-text {{ font-family: {FONT}; font-size: {fs}px; font-weight: 600; letter-spacing: 0.1px; fill: {WHITE}; }}
  </style>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 0.75:g}" fill="url(#pillBg)" stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="1.5"/>
  <g transform="translate({ix} {iy:g}) scale({scale:.5f})" fill="{icon_color}">{inner}</g>
  <text x="{text_x}" y="{text_y:.1f}" class="pill-text">{escape(label)}</text>
</svg>
"""


# --------------------------------------------------------------------------- #
# CTA banner — rotating gradient beam border, animated title, glass button
# --------------------------------------------------------------------------- #

def build_cta() -> str:
    W, H = 880, 168
    cx = W / 2
    bw, bh = round(text_width("Connect on LinkedIn", 13, 600, 0.1) + 54), 34
    bx, by = round(cx - bw / 2), 118

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ctaTitle ctaDesc">
  <title id="ctaTitle">Let's build something great together — Connect on LinkedIn</title>
  <desc id="ctaDesc">Open to DevOps, Full-Stack and AI engineering roles — remote or in Tunisia.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0C0C13"/>
      <stop offset="0.6" stop-color="#08080C"/>
      <stop offset="1" stop-color="#050507"/>
    </linearGradient>
    <radialGradient id="gBlue">
      <stop offset="0" stop-color="#0A84FF" stop-opacity="0.42"/>
      <stop offset="0.5" stop-color="#0A84FF" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#0A84FF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPurple">
      <stop offset="0" stop-color="#BF5AF2" stop-opacity="0.38"/>
      <stop offset="0.5" stop-color="#BF5AF2" stop-opacity="0.09"/>
      <stop offset="1" stop-color="#BF5AF2" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="0" y1="{H / 2:g}" x2="{W}" y2="{H / 2:g}">
      <stop offset="0" stop-color="#64D2FF" stop-opacity="0"/>
      <stop offset="0.16" stop-color="#64D2FF" stop-opacity="0.95"/>
      <stop offset="0.32" stop-color="#BF5AF2" stop-opacity="0.95"/>
      <stop offset="0.48" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.64" stop-color="#FF9F0A" stop-opacity="0.95"/>
      <stop offset="0.82" stop-color="#FF375F" stop-opacity="0.95"/>
      <stop offset="1" stop-color="#FF375F" stop-opacity="0"/>
      <animateTransform attributeName="gradientTransform" type="rotate" from="0 {cx:g} {H / 2:g}" to="360 {cx:g} {H / 2:g}" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="ctaGrad" x1="0" y1="0" x2="1" y2="0" spreadMethod="pad">
      <stop offset="0" stop-color="#64D2FF"/>
      <stop offset="0.25" stop-color="#BF5AF2"/>
      <stop offset="0.5" stop-color="#FF375F"/>
      <stop offset="0.75" stop-color="#FF9F0A"/>
      <stop offset="1" stop-color="#64D2FF"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-0.22 0;0.22 0;-0.22 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="cardClip"><rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="26.5"/></clipPath>
  </defs>
  <style>
    .blob {{ will-change: transform; }}
    .b1 {{ transform-origin: 130px 20px; animation: d1 15s ease-in-out infinite alternate; }}
    .b2 {{ transform-origin: 760px 150px; animation: d2 18s ease-in-out infinite alternate; }}
    @keyframes d1 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(70px, 20px) scale(1.15); }} }}
    @keyframes d2 {{ from {{ transform: translate(0px, 0px) scale(1); }} to {{ transform: translate(-60px, -24px) scale(1.12); }} }}
    .cta-eyebrow {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; letter-spacing: 2.2px; fill: {GRAY}; }}
    .cta-title {{ font-family: {FONT}; font-size: 28px; font-weight: 700; letter-spacing: -0.4px; fill: url(#ctaGrad); }}
    .cta-sub {{ font-family: {FONT}; font-size: 14.5px; font-weight: 500; fill: {SILVER}; }}
    .cta-btn {{ font-family: {FONT}; font-size: 13px; font-weight: 600; letter-spacing: 0.1px; fill: #FFFFFF; }}
  </style>
  <g clip-path="url(#cardClip)">
    <rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" fill="url(#bg)"/>
    <circle class="blob b1" cx="130" cy="20" r="220" fill="url(#gBlue)"/>
    <circle class="blob b2" cx="760" cy="150" r="210" fill="url(#gPurple)"/>
    <rect x="1.5" y="1.5" width="{W - 3}" height="100" fill="url(#gloss)"/>
  </g>
  <rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="26.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="1.5"/>
  <rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="26.5" fill="none" stroke="url(#beam)" stroke-width="2"/>

  <text x="{cx:g}" y="38" text-anchor="middle" class="cta-eyebrow">LET&apos;S TALK</text>
  <text x="{cx:g}" y="77" text-anchor="middle" class="cta-title">Let&apos;s build something great together.</text>
  <text x="{cx:g}" y="102" text-anchor="middle" class="cta-sub">Open to DevOps, Full-Stack and AI engineering roles — remote or in Tunisia.</text>

  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh / 2:g}" fill="#FFFFFF" fill-opacity="0.10" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="1"/>
  <text x="{cx:g}" y="{by + bh / 2 + 4.6:.1f}" text-anchor="middle" class="cta-btn">Connect on LinkedIn</text>
</svg>
"""
