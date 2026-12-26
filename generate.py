"""Generate the complete burgundy editorial GitHub profile README and animated SVGs.

Usage:
    python generate.py

Edit `config.json` with your details, optionally set `avatar_path` to a local
PNG/JPG portrait, and re-run `python generate.py`. Zero external packages needed!
"""

from __future__ import annotations

import base64
import json
import mimetypes
import urllib.parse
from pathlib import Path
from typing import Any

from svg_theme import (
    COLORS,
    FONT_MONO,
    FONT_SANS,
    FONT_SERIF,
    esc,
    render_contribution_svg,
    render_github_stats_svg,
    render_section_header,
)

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
CONFIG_PATH = ROOT / "config.json"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_avatar_data_uri(avatar_path: str) -> str:
    if not avatar_path:
        return ""
    p = Path(avatar_path)
    if not p.is_absolute():
        p = ROOT / p
    if not p.exists():
        print(f"Warning: avatar_path not found: {p}; using monogram portrait.")
        return ""
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "image/png"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def shield_badge(label: str, value: str, url: str, logo: str = "") -> str:
    """Create a burgundy/rose flat-square clickable shields.io badge."""
    enc_label = urllib.parse.quote(label.replace("-", "--").replace("_", "__").replace(" ", "%20"))
    enc_value = urllib.parse.quote(value.replace("-", "--").replace("_", "__").replace(" ", "%20"))
    params = [
        "style=flat-square",
        "labelColor=240B14",
        "color=D41E5C",
    ]
    if logo:
        params.append(f"logo={urllib.parse.quote(logo)}")
        params.append("logoColor=F7ECEF")
    img_url = f"https://img.shields.io/badge/{enc_label}-{enc_value}-D41E5C?{'&'.join(params)}"
    return f'<a href="{esc(url)}" target="_blank"><img src="{img_url}" alt="{esc(label)}: {esc(value)}" height="28"/></a>'


# ---------------------------------------------------------------------------
# Hero Banner SVG
# ---------------------------------------------------------------------------

def render_hero(cfg: dict[str, Any]) -> str:
    w, h = 1100, 386
    handle = cfg.get("terminal_handle", "yourname")
    cmd = cfg.get("terminal_command", "build --intelligent")
    eyebrow = cfg.get("eyebrow_pillars", "AI · ENGINEERING · CREATIVE TECHNOLOGY")
    first = cfg.get("first_name", "Your")
    last = cfg.get("last_name", "Name")
    role_line = cfg.get("role_line", "")
    tagline = cfg.get("tagline", "")
    cred_l = cfg.get("credentials_left", "")
    cred_r = cfg.get("credentials_right", "")
    orbit = cfg.get("orbit_labels", ["LLM", "API", "DATA"])
    avatar_uri = load_avatar_data_uri(cfg.get("avatar_path", ""))
    monogram = cfg.get("avatar_monogram", (first[:1] + last[:1]).upper())

    cx, cy, r = 875, 196, 86

    if avatar_uri:
        portrait_inner = (
            f'<image href="{avatar_uri}" x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>'
        )
    else:
        portrait_inner = f'''
      <g clip-path="url(#avatarClip)">
        <rect x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}" fill="url(#monogramBg)"/>
        <circle cx="{cx}" cy="{cy - 26}" r="34" fill="{COLORS["rose_bright"]}" opacity="0.24"/>
        <circle cx="{cx + 22}" cy="{cy + 34}" r="42" fill="{COLORS["rose"]}" opacity="0.22"/>
        <text x="{cx}" y="{cy + 20}" text-anchor="middle" font-family="{FONT_SERIF}" font-size="60" font-weight="700" font-style="italic" fill="{COLORS["ivory"]}" letter-spacing="2">{esc(monogram)}</text>
        <text x="{cx}" y="{cy + 52}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="2" fill="{COLORS["rose_soft"]}">PHOTO SLOT</text>
      </g>'''

    orb_l0 = orbit[0] if len(orbit) > 0 else "LLM"
    orb_l1 = orbit[1] if len(orbit) > 1 else "API"
    orb_l2 = orbit[2] if len(orbit) > 2 else "DATA"

    term_text = f"~/{handle} $ {cmd}"
    # Estimate pill width
    pill_w = max(250, 26 + len(term_text) * 7.4 + 26)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1A070E"/>
      <stop offset="48%" stop-color="#220913"/>
      <stop offset="100%" stop-color="#3C0F21"/>
    </linearGradient>
    <radialGradient id="heroGlowMain" cx="0.78" cy="0.48" r="0.52">
      <stop offset="0%" stop-color="#C81D5A" stop-opacity="0.52">
        <animate attributeName="stop-opacity" values="0.44;0.58;0.44" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="45%" stop-color="#6B1333" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#1A070E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="heroGlowTop" cx="0.18" cy="0.06" r="0.42">
      <stop offset="0%" stop-color="#8A1A42" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#1A070E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="monogramBg" cx="0.35" cy="0.25" r="0.8">
      <stop offset="0%" stop-color="#58142E"/>
      <stop offset="100%" stop-color="#1E0811"/>
    </radialGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{COLORS["rose_soft"]}"/>
      <stop offset="50%" stop-color="{COLORS["rose_bright"]}"/>
      <stop offset="100%" stop-color="#7B1D40"/>
    </linearGradient>
    <linearGradient id="heroSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FF9EC0" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="glowSoft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="10" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="heroClip">
      <rect x="8" y="8" width="{w - 16}" height="{h - 16}" rx="22"/>
    </clipPath>
    <clipPath id="avatarClip">
      <circle cx="{cx}" cy="{cy}" r="{r}"/>
    </clipPath>
  </defs>

  <rect x="8" y="8" width="{w - 16}" height="{h - 16}" rx="22" fill="url(#heroBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#heroClip)">
    <rect x="8" y="8" width="{w - 16}" height="{h - 16}" fill="url(#heroGlowMain)"/>
    <rect x="8" y="8" width="{w - 16}" height="{h - 16}" fill="url(#heroGlowTop)"/>

    <!-- Subtle editorial diagonal curves matching video -->
    <path d="M 480 -40 Q 740 160 1120 40" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.14" stroke-width="1.2" fill="none"/>
    <path d="M 520 420 Q 760 220 1130 280" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.1" stroke-width="1" fill="none"/>
    <line x1="56" y1="8" x2="56" y2="{h - 8}" stroke="{COLORS["border"]}" stroke-opacity="0.18" stroke-width="1"/>

    <!-- Subtle sweeping sheen -->
    <rect x="-320" y="0" width="280" height="{h}" fill="url(#heroSheen)" transform="skewX(-18)">
      <animate attributeName="x" values="-360;1360" dur="9s" repeatCount="indefinite"/>
    </rect>

    <!-- Terminal pill top-left -->
    <g transform="translate(52, 34)">
      <rect x="0" y="0" width="{pill_w:.0f}" height="32" rx="16" fill="#17060C" fill-opacity="0.88" stroke="{COLORS["border_bright"]}" stroke-width="0.9"/>
      <text x="16" y="20.5" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["cream"]}">
        <tspan fill="{COLORS["rose_bright"]}">~/</tspan>{esc(handle)} <tspan fill="{COLORS["rose_soft"]}">$</tspan> {esc(cmd)}
      </text>
      <rect x="{pill_w - 22:.0f}" y="10" width="7" height="12" rx="1" fill="{COLORS["rose_bright"]}">
        <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.48;0.5;1" dur="1.1s" repeatCount="indefinite"/>
      </rect>
    </g>

    <!-- Eyebrow -->
    <line x1="52" y1="100" x2="78" y2="100" stroke="{COLORS["rose_bright"]}" stroke-width="1.4"/>
    <text x="88" y="104" font-family="{FONT_MONO}" font-size="11" letter-spacing="2.4" fill="{COLORS["rose_soft"]}">{esc(eyebrow)}</text>

    <!-- Big editorial serif name -->
    <text x="50" y="176" font-family="{FONT_SERIF}" font-size="68" font-weight="700" letter-spacing="-1.6" fill="{COLORS["ivory"]}">{esc(first)}</text>
    <text x="50" y="242" font-family="{FONT_SERIF}" font-size="68" font-weight="700" letter-spacing="-1.6" fill="{COLORS["ivory"]}">{esc(last)}<tspan fill="{COLORS["rose_bright"]}">.</tspan></text>

    <!-- Roles & italic tagline -->
    <text x="52" y="278" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.8" fill="{COLORS["cream"]}">{esc(role_line)}</text>
    <text x="52" y="305" font-family="{FONT_SERIF}" font-size="17" font-style="italic" fill="{COLORS["rose_soft"]}">{esc(tagline)}</text>

    <!-- Bottom metadata divider -->
    <line x1="52" y1="330" x2="715" y2="330" stroke="{COLORS["border_bright"]}" stroke-opacity="0.45" stroke-width="0.9"/>
    <text x="52" y="352" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.3" fill="{COLORS["muted"]}">{esc(cred_l)}</text>
    <text x="715" y="352" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.2" fill="{COLORS["dim"]}">{esc(cred_r)}</text>

    <!-- Right portrait with animated orbital rings -->
    <circle cx="{cx}" cy="{cy}" r="{r + 48}" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.16" stroke-width="1" fill="none"/>
    <g>
      <circle cx="{cx}" cy="{cy}" r="{r + 28}" stroke="{COLORS["rose_bright"]}" stroke-opacity="0.34" stroke-width="1.2" stroke-dasharray="6 9" fill="none"/>
      <circle cx="{cx + r + 28}" cy="{cy}" r="3.2" fill="{COLORS["rose_soft"]}"/>
      <circle cx="{cx - r - 28}" cy="{cy}" r="2.6" fill="{COLORS["rose_bright"]}"/>
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="34s" repeatCount="indefinite"/>
    </g>

    <!-- Orbit labels -->
    <g font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.5" fill="{COLORS["rose_soft"]}" opacity="0.9">
      <circle cx="{cx - 102}" cy="{cy - 84}" r="2.3" fill="{COLORS["rose_bright"]}"/>
      <text x="{cx - 94}" y="{cy - 81}">{esc(orb_l0)}</text>

      <circle cx="{cx + 96}" cy="{cy - 54}" r="2.3" fill="{COLORS["rose_bright"]}"/>
      <text x="{cx + 104}" y="{cy - 51}">{esc(orb_l1)}</text>

      <circle cx="{cx + 76}" cy="{cy + 94}" r="2.3" fill="{COLORS["rose_bright"]}"/>
      <text x="{cx + 84}" y="{cy + 97}">{esc(orb_l2)}</text>
    </g>

    <!-- Avatar halo & frame -->
    <circle cx="{cx}" cy="{cy}" r="{r + 8}" fill="{COLORS["rose"]}" opacity="0.22" filter="url(#glowSoft)"/>
    {portrait_inner}
    <circle cx="{cx}" cy="{cy}" r="{r + 2}" stroke="url(#ringGrad)" stroke-width="2.5" fill="none"/>
    <circle cx="{cx}" cy="{cy}" r="{r + 9}" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.32" stroke-width="0.9" fill="none"/>

    <!-- Top-right tiny spark accent -->
    <path d="M{w - 46} 34 L{w - 43} 42 L{w - 35} 45 L{w - 43} 48 L{w - 46} 56 L{w - 49} 48 L{w - 57} 45 L{w - 49} 42 Z" fill="{COLORS["rose_soft"]}" opacity="0.72">
      <animate attributeName="opacity" values="0.35;0.9;0.35" dur="3.6s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# Section 01: About Terminal + Right Focus Cards
# ---------------------------------------------------------------------------

def render_about_bento(cfg: dict[str, Any]) -> str:
    w, h = 1100, 314
    handle = cfg.get("terminal_handle", "yourname")
    about = cfg.get("about", {})
    lines = about.get("terminal_lines", [])
    cards = about.get("cards", [])

    term_x, term_y, term_w, term_h = 10, 8, 706, 298
    card_x, card_w = 736, 354

    # Terminal content rows
    term_rows = []
    y = term_y + 68
    for idx, item in enumerate(lines[:5]):
        ln_cmd = idx * 2 + 1
        ln_out = idx * 2 + 2
        term_rows.append(
            f'<text x="{term_x + 22}" y="{y}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">{ln_cmd}</text>'
            f'<text x="{term_x + 48}" y="{y}" font-family="{FONT_MONO}" font-size="12.2" fill="{COLORS["rose_bright"]}">$<tspan fill="{COLORS["ivory"]}" font-weight="600">  {esc(item["cmd"])}</tspan></text>'
            f'<text x="{term_x + 22}" y="{y + 19}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">{ln_out}</text>'
            f'<text x="{term_x + 48}" y="{y + 19}" font-family="{FONT_MONO}" font-size="11.6" fill="{COLORS["cream"]}">{esc(item["out"])}</text>'
        )
        y += 40

    # Blinking cursor on its own clean prompt line below output
    term_rows.append(
        f'<text x="{term_x + 22}" y="{y + 4}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">11</text>'
        f'<text x="{term_x + 48}" y="{y + 4}" font-family="{FONT_MONO}" font-size="12" fill="{COLORS["rose_bright"]}">$</text>'
        f'<rect x="{term_x + 62}" y="{y - 6}" width="7.5" height="12.5" rx="1" fill="{COLORS["rose_bright"]}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.48;0.5;1" dur="1.05s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    # Right 3 stacked cards
    cards_svg = []
    card_h = 92
    card_gap = 11
    for i, c in enumerate(cards[:3]):
        cy = term_y + i * (card_h + card_gap)
        cards_svg.append(f'''
    <rect x="{card_x}" y="{cy}" width="{card_w}" height="{card_h}" rx="14" fill="url(#focusCardBg)" stroke="{COLORS["border_bright"]}" stroke-width="0.9"/>
    <circle cx="{card_x + card_w - 28}" cy="{cy + 28}" r="36" fill="{COLORS["rose"]}" opacity="0.11"/>
    <text x="{card_x + 24}" y="{cy + 26}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.8" fill="{COLORS["rose_soft"]}">{esc(c["label"])}</text>
    <text x="{card_x + 24}" y="{cy + 57}" font-family="{FONT_SERIF}" font-size="25" font-weight="700" fill="{COLORS["ivory"]}">{esc(c["title"])}</text>
    <text x="{card_x + 24}" y="{cy + 76}" font-family="{FONT_SANS}" font-size="11.5" fill="{COLORS["muted"]}">{esc(c["subtitle"])}</text>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="termBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#17070D"/>
      <stop offset="100%" stop-color="#110409"/>
    </linearGradient>
    <linearGradient id="focusCardBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#270B16"/>
      <stop offset="100%" stop-color="#19070E"/>
    </linearGradient>
    <clipPath id="termClip">
      <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="16"/>
    </clipPath>
  </defs>

  <!-- Terminal Window -->
  <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="16" fill="url(#termBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#termClip)">
    <rect x="{term_x}" y="{term_y}" width="{term_w}" height="40" fill="#230A13"/>
    <line x1="{term_x}" y1="{term_y + 40}" x2="{term_x + term_w}" y2="{term_y + 40}" stroke="{COLORS["border"]}" stroke-width="0.9"/>
    <circle cx="{term_x + 22}" cy="{term_y + 20}" r="5" fill="#E11D62"/>
    <circle cx="{term_x + 39}" cy="{term_y + 20}" r="5" fill="#9D2952"/>
    <circle cx="{term_x + 56}" cy="{term_y + 20}" r="5" fill="#5A2237"/>
    <text x="{term_x + term_w / 2}" y="{term_y + 24}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["muted"]}">{esc(handle)}@portfolio: ~</text>
    {"".join(term_rows)}
  </g>

  <!-- Right Stacked Focus Cards -->
  {"".join(cards_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 02: Recognition Board
# ---------------------------------------------------------------------------

def render_recognition_board(cfg: dict[str, Any]) -> str:
    w, h = 1100, 294
    rec = cfg.get("recognition", {})
    featured = rec.get("featured", [])
    stats = rec.get("stats", [])

    bx, by, bw, bh = 10, 8, w - 20, h - 16
    top_h = 152

    # Two top featured cards with giant translucent watermarks
    feat_svg = []
    fw = (bw - 56 - 18) / 2
    for i, item in enumerate(featured[:2]):
        fx = bx + 28 + i * (fw + 18)
        fy = by + 24
        cid = f"recClip{i}"
        feat_svg.append(f'''
    <clipPath id="{cid}">
      <rect x="{fx:.1f}" y="{fy}" width="{fw:.1f}" height="{top_h - 16}" rx="12"/>
    </clipPath>
    <rect x="{fx:.1f}" y="{fy}" width="{fw:.1f}" height="{top_h - 16}" rx="12" fill="url(#featGrad{i})" stroke="{COLORS["border_bright"]}" stroke-width="0.9"/>
    <g clip-path="url(#{cid})">
      <text x="{fx + fw - 14:.1f}" y="{fy + 68}" text-anchor="end" font-family="{FONT_SERIF}" font-size="76" font-weight="700" fill="{COLORS["ivory"]}" opacity="0.14" letter-spacing="-2">{esc(item["watermark"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 62}" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.8" fill="{COLORS["rose_soft"]}">{esc(item["eyebrow"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 96}" font-family="{FONT_SERIF}" font-size="31" font-weight="700" fill="{COLORS["ivory"]}">{esc(item["title"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 118}" font-family="{FONT_SANS}" font-size="11.8" fill="{COLORS["cream"]}" opacity="0.88">{esc(item["subtitle"])}</text>
    </g>''')

    # Bottom 5-column stats row
    stat_svg = []
    n_stats = max(1, min(len(stats), 5))
    sw = (bw - 56) / n_stats
    sy = by + top_h + 22
    for i, s in enumerate(stats[:5]):
        sx = bx + 28 + i * sw
        if i > 0:
            stat_svg.append(
                f'<line x1="{sx - 12:.1f}" y1="{sy + 4}" x2="{sx - 12:.1f}" y2="{sy + 78}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.8"/>'
            )
        stat_svg.append(
            f'<text x="{sx + 6:.1f}" y="{sy + 18}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.6" fill="{COLORS["rose_soft"]}">{esc(s["label"])}</text>'
            f'<text x="{sx + 6:.1f}" y="{sy + 54}" font-family="{FONT_SERIF}" font-size="30" font-weight="700" fill="{COLORS["ivory"]}">{esc(s["value"])}</text>'
            f'<text x="{sx + 6:.1f}" y="{sy + 74}" font-family="{FONT_SANS}" font-size="10.8" fill="{COLORS["muted"]}">{esc(s["sub"])}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="recBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1B0810"/>
      <stop offset="100%" stop-color="#220A14"/>
    </linearGradient>
    <linearGradient id="featGrad0" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#310D1B"/>
      <stop offset="100%" stop-color="#6B1434"/>
    </linearGradient>
    <linearGradient id="featGrad1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2A0C18"/>
      <stop offset="100%" stop-color="#58122C"/>
    </linearGradient>
  </defs>

  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#recBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  {"".join(feat_svg)}
  <line x1="{bx + 28}" y1="{by + top_h + 16}" x2="{bx + bw - 28}" y2="{by + top_h + 16}" stroke="{COLORS["border"]}" stroke-opacity="0.65" stroke-width="0.8"/>
  {"".join(stat_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 03: Project Showcase Cards with Animated Architecture Diagrams
# ---------------------------------------------------------------------------

def _diagram_docs(notes: list[str], x: float, y: float) -> str:
    n0 = notes[0] if len(notes) > 0 else "1 · key clauses"
    n1 = notes[1] if len(notes) > 1 else "2 · highlights"
    n2 = notes[2] if len(notes) > 2 else "3 · citations"
    return f'''
  <g transform="translate({x}, {y})">
    <!-- Stacked floating document cards -->
    <g>
      <rect x="74" y="28" width="128" height="156" rx="10" fill="#2A0E19" stroke="{COLORS["border_bright"]}" stroke-width="1" opacity="0.72" transform="rotate(-10 138 106)"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="5.2s" repeatCount="indefinite"/>
    </g>
    <g>
      <rect x="112" y="22" width="128" height="156" rx="10" fill="#3D1223" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.45" stroke-width="1" opacity="0.85" transform="rotate(-4 176 100)"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-6;0,0" dur="4.6s" begin="0.4s" repeatCount="indefinite"/>
    </g>
    <g>
      <rect x="150" y="18" width="132" height="160" rx="10" fill="#2A0B17" stroke="{COLORS["rose_bright"]}" stroke-opacity="0.85" stroke-width="1.2"/>
      <rect x="168" y="38" width="66" height="7" rx="3.5" fill="{COLORS["ivory"]}" opacity="0.88"/>
      <rect x="168" y="56" width="96" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="69" width="84" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="88" width="94" height="14" rx="4" fill="{COLORS["rose"]}" opacity="0.34" stroke="{COLORS["rose_bright"]}" stroke-opacity="0.7" stroke-width="0.8"/>
      <rect x="168" y="112" width="88" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="125" width="76" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="142" width="52" height="12" rx="6" fill="{COLORS["rose_bright"]}" opacity="0.85"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-7;0,0" dur="4.1s" repeatCount="indefinite"/>
    </g>
    <!-- Legend notes -->
    <g font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["rose_soft"]}">
      <text x="154" y="196">{esc(n0)}</text>
      <text x="154" y="210" opacity="0.82">{esc(n1)}</text>
      <text x="154" y="224" opacity="0.68">{esc(n2)}</text>
    </g>
  </g>'''


def _diagram_state_machine(notes: list[str], x: float, y: float) -> str:
    top_note = notes[0] if len(notes) > 0 else "UPI · CARD · HOSTED CHECKOUT"
    bot_note = notes[1] if len(notes) > 1 else "API key + secret · validation"
    return f'''
  <g transform="translate({x}, {y})">
    <text x="190" y="26" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.8" fill="{COLORS["rose_soft"]}">{esc(top_note)}</text>

    <!-- Connector curves -->
    <path id="smSuccess" d="M 118 112 C 165 112, 185 82, 232 82" stroke="{COLORS["rose_bright"]}" stroke-width="1.6" fill="none" stroke-opacity="0.8"/>
    <path id="smFail" d="M 118 120 C 165 120, 185 154, 232 154" stroke="{COLORS["muted"]}" stroke-dasharray="4 4" stroke-width="1.3" fill="none" stroke-opacity="0.65"/>

    <!-- Animated signal dots traveling along state edges -->
    <circle r="3.6" fill="{COLORS["rose_soft"]}">
      <animateMotion dur="2.6s" repeatCount="indefinite">
        <mpath href="#smSuccess"/>
      </animateMotion>
    </circle>
    <circle r="2.6" fill="{COLORS["muted"]}" opacity="0.82">
      <animateMotion dur="3.4s" begin="-1.3s" repeatCount="indefinite">
        <mpath href="#smFail"/>
      </animateMotion>
    </circle>

    <!-- Processing node -->
    <rect x="20" y="96" width="102" height="40" rx="10" fill="#2A0C18" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.65" stroke-width="1.1"/>
    <text x="71" y="120" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["ivory"]}">processing</text>

    <!-- SUCCESS node -->
    <rect x="232" y="60" width="112" height="44" rx="10" fill="#631434" stroke="{COLORS["rose_bright"]}" stroke-width="1.5">
      <animate attributeName="stroke-opacity" values="0.6;1;0.6" dur="2.4s" repeatCount="indefinite"/>
    </rect>
    <text x="288" y="86" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{COLORS["ivory"]}">SUCCESS</text>

    <!-- failed node -->
    <rect x="232" y="134" width="112" height="40" rx="10" fill="#1F0A13" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
    <text x="288" y="158" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["muted"]}">failed</text>

    <!-- Bottom micro caption -->
    <text x="190" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">{esc(bot_note)}</text>
  </g>'''


def _diagram_pipeline(prompt: str, steps: list[str], notes: list[str], x: float, y: float) -> str:
    steps = (steps or ["Understand", "Retrieve", "Rank", "Diversify", "Explain"])[:5]
    n0 = notes[0] if len(notes) > 0 else "occasion · weather · affinity 0.88"
    n1 = notes[1] if len(notes) > 1 else "GEMINI OPTIONAL · RULES FIRST"
    boxes = []
    bw = 62
    bgap = 8
    sx0 = 18
    for i, st in enumerate(steps):
        bx = sx0 + i * (bw + bgap)
        delay = i * 0.65
        boxes.append(f'''
      <rect x="{bx}" y="102" width="{bw}" height="46" rx="8" fill="#290C18" stroke="{COLORS["border_bright"]}" stroke-width="1">
        <animate attributeName="stroke" values="{COLORS["border_bright"]};{COLORS["rose_bright"]};{COLORS["border_bright"]}" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
        <animate attributeName="fill" values="#290C18;#5A1430;#290C18" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
      </rect>
      <text x="{bx + bw / 2}" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{COLORS["rose_soft"]}">0{i + 1}</text>
      <text x="{bx + bw / 2}" y="136" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" fill="{COLORS["ivory"]}">{esc(st)}</text>''')
        if i < len(steps) - 1:
            boxes.append(
                f'<line x1="{bx + bw + 1}" y1="125" x2="{bx + bw + bgap - 1}" y2="125" stroke="{COLORS["rose_bright"]}" stroke-width="1.2"/>'
            )

    return f'''
  <g transform="translate({x}, {y})">
    <!-- Prompt pill -->
    <rect x="64" y="34" width="248" height="36" rx="18" fill="#260A15" stroke="{COLORS["rose_bright"]}" stroke-opacity="0.7" stroke-width="1"/>
    <text x="188" y="56" text-anchor="middle" font-family="{FONT_SERIF}" font-size="13.5" font-style="italic" fill="{COLORS["ivory"]}">{esc(prompt)}</text>
    <line x1="188" y1="70" x2="188" y2="96" stroke="{COLORS["rose_bright"]}" stroke-width="1.2" stroke-dasharray="3 3"/>
    <polygon points="184,94 192,94 188,101" fill="{COLORS["rose_bright"]}"/>

    {"".join(boxes)}

    <text x="188" y="198" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" fill="{COLORS["rose_soft"]}">{esc(n0)}</text>
    <text x="188" y="216" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" letter-spacing="1.2" fill="{COLORS["muted"]}">{esc(n1)}</text>
  </g>'''


def _diagram_layers(notes: list[str], x: float, y: float) -> str:
    n0 = notes[0] if len(notes) > 0 else "WHERE tenant_id = :tenant  ·  4-LEVEL JWT / RBAC"
    layers = [
        (36, "tenant_id = A1", "#FF4D88", 0.0),
        (78, "tenant_id = B2", "#D92662", 0.4),
        (120, "tenant_id = C3", "#9F1D4A", 0.8),
        (162, "shared Postgres", "#6E1A39", 1.2),
    ]
    planes = []
    for ly, lbl, stroke, delay in layers:
        planes.append(f'''
      <g>
        <polygon points="190,{ly} 312,{ly + 24} 190,{ly + 48} 68,{ly + 24}" fill="#2E0E1B" fill-opacity="0.72" stroke="{stroke}" stroke-width="1.2"/>
        <text x="190" y="{ly + 28}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["ivory"]}">{esc(lbl)}</text>
        <animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="4.2s" begin="{delay:.1f}s" repeatCount="indefinite"/>
      </g>''')

    return f'''
  <g transform="translate({x}, {y})">
    {"".join(reversed(planes))}
    <text x="190" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" letter-spacing="0.8" fill="{COLORS["rose_soft"]}">{esc(n0)}</text>
  </g>'''


def render_project_card(proj: dict[str, Any]) -> str:
    w, h = 1100, 276
    idx = proj.get("index", "01")
    meta = proj.get("meta", "")
    title = proj.get("title", "Project")
    title_accent = proj.get("title_accent", "")
    desc = proj.get("description", "")
    built = proj.get("built", "")
    metrics = proj.get("metrics", [])
    tags = proj.get("tags", [])
    diag = proj.get("diagram", "docs")
    notes = proj.get("diagram_notes", [])

    accent_span = ""
    if title_accent:
        accent_span = f'  <tspan font-size="21" font-style="italic" font-weight="400" fill="{COLORS["rose_soft"]}">{esc(title_accent)}</tspan>'

    # Metrics row (3 columns)
    metrics_svg = []
    for i, m in enumerate(metrics[:3]):
        mx = 42 + i * 195
        if i > 0:
            metrics_svg.append(
                f'<line x1="{mx - 20}" y1="158" x2="{mx - 20}" y2="202" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.8"/>'
            )
        metrics_svg.append(
            f'<text x="{mx}" y="185" font-family="{FONT_SERIF}" font-size="27" font-weight="700" fill="{COLORS["ivory"]}">{esc(m["value"])}</text>'
            f'<text x="{mx}" y="203" font-family="{FONT_SANS}" font-size="10.2" fill="{COLORS["muted"]}">{esc(m["label"])}</text>'
        )

    # Tech pill tags
    tags_svg = []
    tx = 42
    for t in tags[:6]:
        tw = max(48, 22 + len(t) * 6.5)
        if tx + tw > 650:
            break
        tags_svg.append(
            f'<rect x="{tx}" y="224" width="{tw:.0f}" height="24" rx="12" fill="#2A0C18" stroke="{COLORS["border_bright"]}" stroke-width="0.8"/>'
            f'<text x="{tx + tw / 2:.0f}" y="240" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["cream"]}">{esc(t)}</text>'
        )
        tx += tw + 8

    # Right diagram
    dx, dy = 682, 16
    if diag == "state_machine":
        diag_svg = _diagram_state_machine(notes, dx, dy)
    elif diag == "pipeline":
        diag_svg = _diagram_pipeline(
            proj.get("diagram_prompt", '"smart prompt"'),
            proj.get("diagram_steps", []),
            notes,
            dx,
            dy,
        )
    elif diag == "layers":
        diag_svg = _diagram_layers(notes, dx, dy)
    else:
        diag_svg = _diagram_docs(notes, dx, dy)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="projBg-{idx}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1D0810"/>
      <stop offset="56%" stop-color="#210913"/>
      <stop offset="100%" stop-color="#481026"/>
    </linearGradient>
    <radialGradient id="projGlow-{idx}" cx="0.84" cy="0.46" r="0.46">
      <stop offset="0%" stop-color="{COLORS["rose"]}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#210913" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="projClip-{idx}">
      <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="18"/>
    </clipPath>
  </defs>

  <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="18" fill="url(#projBg-{idx})" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#projClip-{idx})">
    <rect x="10" y="8" width="{w - 20}" height="{h - 16}" fill="url(#projGlow-{idx})"/>
    <!-- Subtle vertical divider between text and diagram -->
    <line x1="668" y1="28" x2="668" y2="{h - 28}" stroke="{COLORS["border"]}" stroke-opacity="0.45" stroke-width="0.9"/>

    <text x="42" y="42" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="1.8" fill="{COLORS["rose_soft"]}"><tspan fill="{COLORS["rose_bright"]}" font-weight="700">{esc(idx)}</tspan>  ·  {esc(meta)}</text>
    <text x="42" y="86" font-family="{FONT_SERIF}" font-size="38" font-weight="700" letter-spacing="-0.8" fill="{COLORS["ivory"]}">{esc(title)}{accent_span}</text>
    <text x="42" y="114" font-family="{FONT_SANS}" font-size="13.5" fill="{COLORS["cream"]}">{esc(desc)}</text>
    <text x="42" y="136" font-family="{FONT_MONO}" font-size="10.5" fill="{COLORS["muted"]}"><tspan fill="{COLORS["rose_bright"]}" font-weight="700">BUILT » </tspan>{esc(built)}</text>

    <line x1="42" y1="150" x2="640" y2="150" stroke="{COLORS["border"]}" stroke-opacity="0.5" stroke-width="0.7"/>
    {"".join(metrics_svg)}
    {"".join(tags_svg)}
    {diag_svg}
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# Section 04: Toolkit Bento Grid with Diamond Intersection Nodes
# ---------------------------------------------------------------------------

def render_toolkit(cfg: dict[str, Any]) -> str:
    w, h = 1100, 326
    cells = cfg.get("toolkit", {}).get("cells", [])
    bx, by, bw, bh = 10, 8, w - 20, h - 16
    cw = bw / 3
    ch = bh / 2

    items_svg = []
    for idx, c in enumerate(cells[:6]):
        col = idx % 3
        row = idx // 3
        cx = bx + col * cw + 30
        cy = by + row * ch + 30
        items_svg.append(
            f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.7" fill="{COLORS["rose_soft"]}">'
            f'<tspan fill="{COLORS["rose_bright"]}" font-weight="700">{esc(c["num"])}</tspan>  {esc(c["label"])}</text>'
        )
        ly = cy + 32
        for line in c.get("lines", []):
            sz = line.get("size", "md")
            if sz == "lg":
                fs, ff, fw, col_txt = 24, FONT_SERIF, 700, COLORS["ivory"]
                step = 29
            elif sz == "md":
                fs, ff, fw, col_txt = 19, FONT_SERIF, 600, COLORS["cream"]
                step = 25
            elif sz == "xs":
                fs, ff, fw, col_txt = 9.2, FONT_MONO, 500, COLORS["rose_soft"]
                step = 18
            else:
                fs, ff, fw, col_txt = 12.8, FONT_SANS, 500, COLORS["muted"]
                step = 21

            items_svg.append(
                f'<text x="{cx:.1f}" y="{ly:.1f}" font-family="{ff}" font-size="{fs}" font-weight="{fw}" fill="{col_txt}">{esc(line["text"])}</text>'
            )
            if line.get("badge"):
                bx_badge = cx + len(line["text"]) * 14 + 14
                items_svg.append(
                    f'<rect x="{bx_badge:.1f}" y="{ly - 13:.1f}" width="58" height="16" rx="4" fill="#4E1429" stroke="{COLORS["rose_bright"]}" stroke-width="0.7"/>'
                    f'<text x="{bx_badge + 29:.1f}" y="{ly - 2:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" letter-spacing="1" fill="{COLORS["rose_soft"]}">{esc(line["badge"])}</text>'
                )
            ly += step

    # Diamond nodes at grid intersections (signature detail from video)
    diamonds = []
    for ix in (bx + cw, bx + 2 * cw):
        iy = by + ch
        diamonds.append(
            f'<rect x="{ix - 5:.1f}" y="{iy - 5:.1f}" width="10" height="10" fill="{COLORS["bg_card"]}" stroke="{COLORS["rose_bright"]}" stroke-width="1.2" transform="rotate(45 {ix:.1f} {iy:.1f})"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="tkBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1C0810"/>
      <stop offset="50%" stop-color="#17060D"/>
      <stop offset="100%" stop-color="#270A16"/>
    </linearGradient>
    <radialGradient id="tkGlow" cx="0.5" cy="0.5" r="0.6">
      <stop offset="0%" stop-color="{COLORS["wine_glow"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#17060D" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#tkBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#tkGlow)"/>

  <!-- Internal grid lines -->
  <line x1="{bx + cw:.1f}" y1="{by + 16}" x2="{bx + cw:.1f}" y2="{by + bh - 16}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>
  <line x1="{bx + 2 * cw:.1f}" y1="{by + 16}" x2="{bx + 2 * cw:.1f}" y2="{by + bh - 16}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>
  <line x1="{bx + 18}" y1="{by + ch:.1f}" x2="{bx + bw - 18}" y2="{by + ch:.1f}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>

  {"".join(diamonds)}
  {"".join(items_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 06: Certifications 4x2 Grid inside Burgundy Frame
# ---------------------------------------------------------------------------

def render_certifications(cfg: dict[str, Any]) -> str:
    w, h = 1100, 276
    cards = cfg.get("certifications", {}).get("cards", [])
    fx, fy, fw, fh = 10, 8, w - 20, h - 16
    pad = 22
    gap = 14
    cw = (fw - pad * 2 - gap * 3) / 4
    ch = (fh - pad * 2 - gap) / 2

    grid_svg = []
    for i, c in enumerate(cards[:8]):
        col = i % 4
        row = i // 4
        cx = fx + pad + col * (cw + gap)
        cy = fy + pad + row * (ch + gap)
        dots = int(c.get("dots", 1))
        dot_els = []
        for d in range(min(dots, 5)):
            dx = cx + cw - 16 - d * 9
            dot_els.append(f'<circle cx="{dx:.1f}" cy="{cy + 20:.1f}" r="2.6" fill="{COLORS["rose_soft"]}" opacity="{0.95 - d * 0.12:.2f}"/>')

        lines_els = []
        for li, text in enumerate(c.get("items", [])[:3]):
            lines_els.append(
                f'<text x="{cx + 18:.1f}" y="{cy + 52 + li * 17:.1f}" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{COLORS["ivory"]}">{esc(text)}</text>'
            )

        grid_svg.append(f'''
    <rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="12" fill="#1C0911" stroke="{COLORS["border_bright"]}" stroke-opacity="0.82" stroke-width="0.9"/>
    <text x="{cx + 18:.1f}" y="{cy + 24:.1f}" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.8" fill="{COLORS["rose_soft"]}">{esc(c["issuer"])}</text>
    {"".join(dot_els)}
    {"".join(lines_els)}''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="certFrame" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4A1127"/>
      <stop offset="50%" stop-color="#751638"/>
      <stop offset="100%" stop-color="#3E0F21"/>
    </linearGradient>
  </defs>
  <rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="18" fill="url(#certFrame)" stroke="{COLORS["rose_bright"]}" stroke-opacity="0.45" stroke-width="1"/>
  {"".join(grid_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 07: Footer Banner
# ---------------------------------------------------------------------------

def render_footer_banner(cfg: dict[str, Any]) -> str:
    w, h = 1100, 212
    name = cfg.get("footer_name", cfg.get("first_name", "Your Name"))
    ft = cfg.get("footer", {})
    tagline = ft.get("tagline", "Building systems that can explain themselves.")
    caption = ft.get("caption", "ENGINEERING INTELLIGENCE  ·  DESIGNING EXPERIENCES")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="footBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#220812"/>
      <stop offset="50%" stop-color="#6B1434"/>
      <stop offset="100%" stop-color="#260914"/>
    </linearGradient>
    <radialGradient id="footGlow" cx="0.5" cy="0.42" r="0.52">
      <stop offset="0%" stop-color="{COLORS["rose_bright"]}" stop-opacity="0.42">
        <animate attributeName="stop-opacity" values="0.34;0.5;0.34" dur="5.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#220812" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="footSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FF9EC0" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="footClip">
      <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="20"/>
    </clipPath>
  </defs>

  <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="20" fill="url(#footBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#footClip)">
    <rect x="10" y="8" width="{w - 20}" height="{h - 16}" fill="url(#footGlow)"/>
    <rect x="-320" y="0" width="260" height="{h}" fill="url(#footSheen)" transform="skewX(-18)">
      <animate attributeName="x" values="-360;1360" dur="8s" repeatCount="indefinite"/>
    </rect>
    <line x1="64" y1="36" x2="{w - 64}" y2="36" stroke="{COLORS["rose_soft"]}" stroke-opacity="0.22" stroke-width="0.8"/>
    <text x="{w / 2}" y="114" text-anchor="middle" font-family="{FONT_SERIF}" font-size="60" font-weight="700" letter-spacing="-1" fill="{COLORS["ivory"]}">{esc(name)}</text>
    <text x="{w / 2}" y="148" text-anchor="middle" font-family="{FONT_SERIF}" font-size="16" font-style="italic" fill="{COLORS["rose_soft"]}">{esc(tagline)}</text>
    <text x="{w / 2}" y="176" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2.8" fill="{COLORS["cream"]}" opacity="0.72">{esc(caption)}</text>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# README.md Assembly
# ---------------------------------------------------------------------------

def render_readme(cfg: dict[str, Any]) -> str:
    s = cfg.get("social_links", {})
    projects = cfg.get("projects", [])

    # Hero 2x2 badge rows matching the video
    hero_row1 = " ".join([
        shield_badge("PORTFOLIO", s.get("portfolio_label", "PORTFOLIO"), s.get("portfolio_url", "#"), "globe"),
        shield_badge("LINKEDIN", s.get("linkedin_label", "LINKEDIN"), s.get("linkedin_url", "#"), "linkedin"),
    ])
    hero_row2 = " ".join([
        shield_badge("LEETCODE", s.get("leetcode_label", "LEETCODE"), s.get("leetcode_url", "#"), "leetcode"),
        shield_badge("EMAIL", s.get("email_label", "EMAIL"), s.get("email_url", "#"), "gmail"),
    ])

    # Project blocks
    project_blocks = []
    for i, proj in enumerate(projects, start=1):
        links_html = " ".join(
            shield_badge(lk["label"], lk["value"], lk["url"], lk.get("icon", "github"))
            for lk in proj.get("links", [])
        )
        project_blocks.append(
            f'<p align="center">\n'
            f'  <img src="./assets/project-{i:02d}.svg" width="100%" alt="{esc(proj["title"])}"/>\n'
            f'</p>\n'
            f'<p align="center">\n'
            f'  {links_html}\n'
            f'</p>'
        )

    connect_row = " ".join([
        shield_badge("EMAIL", s.get("email_label", "EMAIL"), s.get("email_url", "#"), "gmail"),
        shield_badge("LINKEDIN", s.get("linkedin_label", "LINKEDIN"), s.get("linkedin_url", "#"), "linkedin"),
        shield_badge("LEETCODE", s.get("leetcode_label", "LEETCODE"), s.get("leetcode_url", "#"), "leetcode"),
        shield_badge("PORTFOLIO", s.get("portfolio_label", "PORTFOLIO"), s.get("portfolio_url", "#"), "globe"),
        shield_badge("VIDEO PORTFOLIO", s.get("video_portfolio_label", "VERCEL.APP"), s.get("video_portfolio_url", "#"), "vercel"),
    ])

    return f'''<div align="center">

<!-- HERO BANNER -->
<img src="./assets/hero-banner.svg" width="100%" alt="{esc(cfg.get("first_name", "Your"))} {esc(cfg.get("last_name", "Name"))} — Burgundy Editorial Profile"/>

<br/>

<p align="center">
  {hero_row1}
  <br/>
  {hero_row2}
</p>

<!-- 01 · ABOUT -->
<br/>
<img src="./assets/section-01-header.svg" width="100%" alt="01 About"/>
<img src="./assets/about-bento.svg" width="100%" alt="About terminal and focus areas"/>

<!-- 02 · RECOGNITION -->
<br/>
<img src="./assets/section-02-header.svg" width="100%" alt="02 Recognition"/>
<img src="./assets/recognition-board.svg" width="100%" alt="Recognition and stats"/>

<!-- 03 · SELECTED WORK -->
<br/>
<img src="./assets/section-03-header.svg" width="100%" alt="03 Selected Work"/>

{chr(10).join(project_blocks)}

<!-- 04 · TOOLKIT -->
<br/>
<img src="./assets/section-04-header.svg" width="100%" alt="04 Toolkit"/>
<img src="./assets/tech-stack.svg" width="100%" alt="Tech Stack Bento Grid"/>

<!-- 05 · COMMIT LOG -->
<br/>
<img src="./assets/section-05-header.svg" width="100%" alt="05 Commit Log"/>
<img src="./assets/contribution-snake.svg" width="100%" alt="Animated burgundy GitHub contribution calendar"/>

<br/>
<p align="center">
  <img src="./assets/github-stats.svg" width="52%" alt="GitHub at a glance"/>
</p>

<!-- 06 · CERTIFICATIONS -->
<br/>
<img src="./assets/section-06-header.svg" width="100%" alt="06 Certifications"/>
<img src="./assets/certifications.svg" width="100%" alt="Verified Certifications Grid"/>

<!-- 07 · CONNECT -->
<br/>
<img src="./assets/section-07-header.svg" width="100%" alt="07 Connect"/>

<p align="center">
  {connect_row}
</p>

<br/>
<img src="./assets/footer-banner.svg" width="100%" alt="{esc(cfg.get("footer_name", "Your Name"))} Footer"/>

</div>
'''


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)

    # Headers
    headers = {
        "section-01-header.svg": render_section_header(
            "01", "ABOUT", f"Hello, I'm", f"{cfg.get('greeting_name', 'Developer')}.",
            cfg.get("about", {}).get("section_tag", "VOL I · AI"),
        ),
        "section-02-header.svg": render_section_header(
            "02", "RECOGNITION", "Proof, on the record.", "",
            cfg.get("recognition", {}).get("section_tag", ""),
        ),
        "section-03-header.svg": render_section_header(
            "03", "SELECTED WORK", "Products, not assignments.", "",
            "FOUR SYSTEMS · REAL CONSTRAINTS",
        ),
        "section-04-header.svg": render_section_header(
            "04", "TOOLKIT", "The tools I reach for.", "",
            cfg.get("toolkit", {}).get("section_tag", ""),
        ),
        "section-05-header.svg": render_section_header(
            "05", "COMMIT LOG", "A year of building.", "",
            "REAL DATA · REFRESHED DAILY",
        ),
        "section-06-header.svg": render_section_header(
            "06", "CERTIFICATIONS",
            cfg.get("certifications", {}).get("title_main", "Sixteen credentials,"),
            cfg.get("certifications", {}).get("title_italic", "verified."),
            cfg.get("certifications", {}).get("section_tag", ""),
        ),
        "section-07-header.svg": render_section_header(
            "07", "CONNECT",
            cfg.get("footer", {}).get("connect_title", "Let's build something"),
            cfg.get("footer", {}).get("connect_italic", "worth explaining."),
            cfg.get("footer", {}).get("section_tag", "OPEN INBOX"),
        ),
    }

    outputs: dict[str, str] = {
        "hero-banner.svg": render_hero(cfg),
        "about-bento.svg": render_about_bento(cfg),
        "recognition-board.svg": render_recognition_board(cfg),
        "tech-stack.svg": render_toolkit(cfg),
        "contribution-snake.svg": render_contribution_svg(
            username=cfg.get("github_username", "YOUR_GITHUB_USERNAME"),
            weeks=None,
            stats=cfg.get("github_stats_fallback", {}),
        ),
        "github-stats.svg": render_github_stats_svg(cfg.get("github_stats_fallback", {})),
        "certifications.svg": render_certifications(cfg),
        "footer-banner.svg": render_footer_banner(cfg),
        **headers,
    }

    for i, proj in enumerate(cfg.get("projects", []), start=1):
        outputs[f"project-{i:02d}.svg"] = render_project_card(proj)

    for fname, svg in outputs.items():
        (ASSETS / fname).write_text(svg, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme_path.write_text(render_readme(cfg), encoding="utf-8")

    print(f"Generated {len(outputs)} SVGs in {ASSETS}")
    print(f"Generated {readme_path}")


if __name__ == "__main__":
    main()
