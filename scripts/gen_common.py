"""Shared design tokens and helpers for the profile asset generators."""

from __future__ import annotations

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

FONT = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', "
    "'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
)
MONO = (
    "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "
    "'Liberation Mono', monospace"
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
# Phosphor icons (Iconify) — cached, embedded as paths
# --------------------------------------------------------------------------- #

_ICON_CACHE: dict[tuple[str, str], str] = {}


def icon_inner(slug: str, color: str = "#FFFFFF") -> str:
    """Return the inner markup of a Phosphor icon with its fill colour applied."""
    key = (slug, color)
    if key not in _ICON_CACHE:
        url = f"https://api.iconify.design/ph/{slug}.svg"
        req = urllib.request.Request(url, headers={"User-Agent": "profile-assets-generator"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read().decode("utf-8")
        m = re.search(r"<svg[^>]*>(.*)</svg>", data, re.S)
        if not m:
            raise RuntimeError(f"Unexpected icon response for {slug}")
        _ICON_CACHE[key] = m.group(1).strip().replace("currentColor", color)
    return _ICON_CACHE[key]


def chip_markup(
    icon: str,
    c1: str,
    c2: str,
    x: float,
    y: float,
    size: float = 44,
    radius: float = 12,
    glyph: float = 30,
    prefix: str = "chip",
) -> str:
    """macOS-style rounded-square icon chip, embedded inside a card."""
    inner = icon_inner(icon)
    scale = glyph / 256
    off = (size - glyph) / 2
    bg, gl = f"{prefix}-bg", f"{prefix}-gl"
    return (
        f'<defs>'
        f'<linearGradient id="{bg}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
        f'<linearGradient id="{gl}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.32"/>'
        f'<stop offset="0.55" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
        f'</defs>'
        f'<g transform="translate({x} {y})">'
        f'<rect x="0.5" y="0.5" width="{size - 1}" height="{size - 1}" rx="{radius}" fill="url(#{bg})"/>'
        f'<rect x="0.5" y="0.5" width="{size - 1}" height="{size - 1}" rx="{radius}" fill="url(#{gl})"/>'
        f'<rect x="0.5" y="0.5" width="{size - 1}" height="{size - 1}" rx="{radius}" fill="none" stroke="#FFFFFF" stroke-opacity="0.28"/>'
        f'<g transform="translate({off} {off}) scale({scale:.5f})" fill="#FFFFFF">{inner}</g>'
        f'</g>'
    )


def chip_file(
    icon: str,
    c1: str,
    c2: str,
    size: int = 30,
    radius: int = 8,
    glyph: int = 21,
) -> str:
    """Standalone chip SVG used next to README section headings."""
    body = chip_markup(icon, c1, c2, 0, 0, size=size, radius=radius, glyph=glyph, prefix="chip")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" role="img">\n  {body}\n</svg>'
    )


# --------------------------------------------------------------------------- #
# Dark glass card gradients (shared look)
# --------------------------------------------------------------------------- #

def card_gradients(prefix: str) -> str:
    return (
        f'<linearGradient id="{prefix}-bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#121219"/><stop offset="1" stop-color="#0A0A0F"/></linearGradient>'
        f'<linearGradient id="{prefix}-gloss" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.075"/>'
        f'<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="{prefix}-border" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.22"/>'
        f'<stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0.06"/>'
        f'<stop offset="1" stop-color="#FFFFFF" stop-opacity="0.13"/></linearGradient>'
    )
