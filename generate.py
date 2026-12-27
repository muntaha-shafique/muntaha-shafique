"""Generate Muntaha Shafique's luxury espresso-brown GitHub profile README & SVGs.

Usage:
    python generate.py

Edit `config.json` anytime to update details, projects, or optional `avatar_path`.
Zero external Python packages required!
"""

from __future__ import annotations

import base64
import json
import mimetypes
from pathlib import Path
from typing import Any

from svg_theme import (
    COLORS,
    FONT_MONO,
    FONT_SANS,
    FONT_SERIF,
    esc,
    render_badge_svg,
    render_contribution_svg,
    render_github_stats_svg,
    render_section_header,
)
try:
    from particle_portrait import build_particle_portrait_svg
except ImportError:
    build_particle_portrait_svg = None

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
CONFIG_PATH = ROOT / "config.json"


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


def register_button(buttons: dict[str, str], slug: str, label: str, value: str, url: str, icon: str) -> str:
    svg, _ = render_badge_svg(label, value, icon)
    fname = f"btn-{slug}.svg"
    buttons[fname] = svg
    return f'<a href="{esc(url)}" target="_blank"><img src="./assets/{fname}" alt="{esc(label)}: {esc(value)}" height="32"/></a>'


# ---------------------------------------------------------------------------
# Hero Banner SVG (Espresso Brown & Antique Bronze)
# ---------------------------------------------------------------------------

def render_hero(cfg: dict[str, Any]) -> str:
    w, h = 1100, 386
    handle = cfg.get("terminal_handle", "muntaha")
    cmd = cfg.get("terminal_command", "craft --modern-web")
    eyebrow = cfg.get("eyebrow_pillars", "FOUNDER · FULL-STACK · UI/UX")
    first = cfg.get("first_name", "Muntaha")
    last = cfg.get("last_name", "Shafique")
    role_line = cfg.get("role_line", "")
    tagline = cfg.get("tagline", "")
    cred_l = cfg.get("credentials_left", "")
    cred_r = cfg.get("credentials_right", "")
    orbit = cfg.get("orbit_labels", ["WEB", "UI/UX", "GEN AI"])
    avatar_path_str = cfg.get("avatar_path", "")
    avatar_style = cfg.get("avatar_style", "photo")
    avatar_file = Path(avatar_path_str) if avatar_path_str else None
    if avatar_file and not avatar_file.is_absolute():
        avatar_file = ROOT / avatar_file

    avatar_uri = "" if avatar_style == "particles" else load_avatar_data_uri(avatar_path_str)
    monogram = cfg.get("avatar_monogram", (first[:1] + last[:1]).upper())

    cx, cy, r = 868, 194, 102
    ambient_particles_svg = ""

    if avatar_style == "particles" and avatar_file and avatar_file.exists() and build_particle_portrait_svg:
        particles_svg, ambient_particles_svg = build_particle_portrait_svg(
            avatar_file, cx=cx, cy=cy, radius=r, grid_n=72, seed=42
        )
        portrait_inner = f'''
      <g clip-path="url(#avatarClip)">
        <circle cx="{cx}" cy="{cy}" r="{r}" fill="#140C08"/>
        <circle cx="{cx}" cy="{cy}" r="{r * 0.88:.1f}" fill="url(#portraitBackGlow)"/>
        {particles_svg}
      </g>'''
    elif avatar_uri:
        portrait_inner = (
            f'<image href="{avatar_uri}" x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>'
        )
    else:
        portrait_inner = f'''
      <g clip-path="url(#avatarClip)">
        <rect x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}" fill="url(#monogramBg)"/>
        <circle cx="{cx - 12}" cy="{cy - 28}" r="36" fill="{COLORS["accent_bright"]}" opacity="0.22"/>
        <circle cx="{cx + 26}" cy="{cy + 36}" r="42" fill="{COLORS["accent"]}" opacity="0.2"/>
        <text x="{cx}" y="{cy + 19}" text-anchor="middle" font-family="{FONT_SERIF}" font-size="60" font-weight="700" font-style="italic" fill="{COLORS["ivory"]}" letter-spacing="2">{esc(monogram)}</text>
        <text x="{cx}" y="{cy + 50}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" letter-spacing="2" fill="{COLORS["accent_soft"]}">STUDIO · INDIE</text>
      </g>'''

    orb_l0 = orbit[0] if len(orbit) > 0 else "WEB"
    orb_l1 = orbit[1] if len(orbit) > 1 else "UI/UX"
    orb_l2 = orbit[2] if len(orbit) > 2 else "GEN AI"

    term_text = f"~/{handle} $ {cmd}"
    pill_w = max(250, 26 + len(term_text) * 7.4 + 26)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#170F0A"/>
      <stop offset="50%" stop-color="#22150E"/>
      <stop offset="100%" stop-color="#3C2416"/>
    </linearGradient>
    <radialGradient id="heroGlowMain" cx="0.78" cy="0.48" r="0.52">
      <stop offset="0%" stop-color="#B87641" stop-opacity="0.46">
        <animate attributeName="stop-opacity" values="0.38;0.52;0.38" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="45%" stop-color="#6B4226" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="#170F0A" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="heroGlowTop" cx="0.18" cy="0.06" r="0.42">
      <stop offset="0%" stop-color="#875431" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#170F0A" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="monogramBg" cx="0.35" cy="0.25" r="0.8">
      <stop offset="0%" stop-color="#523320"/>
      <stop offset="100%" stop-color="#1D120C"/>
    </radialGradient>
    <radialGradient id="portraitBackGlow" cx="0.5" cy="0.45" r="0.6">
      <stop offset="0%" stop-color="#A84F2A" stop-opacity="0.34"/>
      <stop offset="65%" stop-color="#3C2014" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#140C08" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{COLORS["accent_soft"]}"/>
      <stop offset="50%" stop-color="{COLORS["accent_bright"]}"/>
      <stop offset="100%" stop-color="#784B2A"/>
    </linearGradient>
    <linearGradient id="heroSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#F2CFA5" stop-opacity="0.08"/>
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

    <!-- Subtle editorial curves -->
    <path d="M 480 -40 Q 740 160 1120 40" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.14" stroke-width="1.2" fill="none"/>
    <path d="M 520 420 Q 760 220 1130 280" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.1" stroke-width="1" fill="none"/>
    <line x1="56" y1="8" x2="56" y2="{h - 8}" stroke="{COLORS["border"]}" stroke-opacity="0.2" stroke-width="1"/>

    <!-- Subtle sweeping sheen -->
    <rect x="-320" y="0" width="280" height="{h}" fill="url(#heroSheen)" transform="skewX(-18)">
      <animate attributeName="x" values="-360;1360" dur="9s" repeatCount="indefinite"/>
    </rect>

    <!-- Terminal pill top-left -->
    <g transform="translate(52, 34)">
      <rect x="0" y="0" width="{pill_w:.0f}" height="32" rx="16" fill="#160E09" fill-opacity="0.9" stroke="{COLORS["border_bright"]}" stroke-width="0.9"/>
      <text x="16" y="20.5" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["cream"]}">
        <tspan fill="{COLORS["accent_bright"]}">~/</tspan>{esc(handle)} <tspan fill="{COLORS["accent_soft"]}">$</tspan> {esc(cmd)}
      </text>
      <rect x="{pill_w - 22:.0f}" y="10" width="7" height="12" rx="1" fill="{COLORS["accent_bright"]}">
        <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.48;0.5;1" dur="1.1s" repeatCount="indefinite"/>
      </rect>
    </g>

    <!-- Eyebrow -->
    <line x1="52" y1="100" x2="78" y2="100" stroke="{COLORS["accent_bright"]}" stroke-width="1.4"/>
    <text x="88" y="104" font-family="{FONT_MONO}" font-size="11" letter-spacing="2.3" fill="{COLORS["accent_soft"]}">{esc(eyebrow)}</text>

    <!-- Big editorial serif name -->
    <text x="50" y="176" font-family="{FONT_SERIF}" font-size="68" font-weight="700" letter-spacing="-1.6" fill="{COLORS["ivory"]}">{esc(first)}</text>
    <text x="50" y="242" font-family="{FONT_SERIF}" font-size="68" font-weight="700" letter-spacing="-1.6" fill="{COLORS["ivory"]}">{esc(last)}<tspan fill="{COLORS["accent_bright"]}">.</tspan></text>

    <!-- Roles & italic tagline -->
    <text x="52" y="278" font-family="{FONT_MONO}" font-size="10.4" letter-spacing="1.6" fill="{COLORS["cream"]}">{esc(role_line)}</text>
    <text x="52" y="305" font-family="{FONT_SERIF}" font-size="17" font-style="italic" fill="{COLORS["accent_soft"]}">{esc(tagline)}</text>

    <!-- Bottom metadata divider -->
    <line x1="52" y1="330" x2="715" y2="330" stroke="{COLORS["border_bright"]}" stroke-opacity="0.45" stroke-width="0.9"/>
    <text x="52" y="352" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.3" fill="{COLORS["muted"]}">{esc(cred_l)}</text>
    <text x="715" y="352" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.2" fill="{COLORS["dim"]}">{esc(cred_r)}</text>

    <!-- Ambient floating particle field & constellation hairlines -->
    {ambient_particles_svg}

    <!-- Right portrait with animated orbital rings -->
    <circle cx="{cx}" cy="{cy}" r="{r + 42}" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.14" stroke-width="1" fill="none"/>
    <g>
      <circle cx="{cx}" cy="{cy}" r="{r + 22}" stroke="{COLORS["accent_bright"]}" stroke-opacity="0.38" stroke-width="1.2" stroke-dasharray="5 8" fill="none"/>
      <circle cx="{cx + r + 22}" cy="{cy}" r="3.2" fill="{COLORS["accent_soft"]}"/>
      <circle cx="{cx - r - 22}" cy="{cy}" r="2.6" fill="{COLORS["accent_bright"]}"/>
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="34s" repeatCount="indefinite"/>
    </g>

    <!-- Orbit labels -->
    <g font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.5" fill="{COLORS["accent_soft"]}" opacity="0.92">
      <circle cx="{cx - 124}" cy="{cy - 92}" r="2.3" fill="{COLORS["accent_bright"]}"/>
      <text x="{cx - 116}" y="{cy - 89}">{esc(orb_l0)}</text>

      <circle cx="{cx + 116}" cy="{cy - 56}" r="2.3" fill="{COLORS["accent_bright"]}"/>
      <text x="{cx + 124}" y="{cy - 53}">{esc(orb_l1)}</text>

      <circle cx="{cx + 90}" cy="{cy + 104}" r="2.3" fill="{COLORS["accent_bright"]}"/>
      <text x="{cx + 98}" y="{cy + 107}">{esc(orb_l2)}</text>
    </g>

    <!-- Avatar halo & frame -->
    <circle cx="{cx}" cy="{cy}" r="{r + 8}" fill="#C46A3B" opacity="0.22" filter="url(#glowSoft)"/>
    {portrait_inner}
    <circle cx="{cx}" cy="{cy}" r="{r + 2}" stroke="url(#ringGrad)" stroke-width="2.2" fill="none"/>
    <circle cx="{cx}" cy="{cy}" r="{r + 9}" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.32" stroke-width="0.9" fill="none"/>

    <!-- Top-right tiny spark accent -->
    <path d="M{w - 46} 34 L{w - 43} 42 L{w - 35} 45 L{w - 43} 48 L{w - 46} 56 L{w - 49} 48 L{w - 57} 45 L{w - 49} 42 Z" fill="{COLORS["accent_soft"]}" opacity="0.75">
      <animate attributeName="opacity" values="0.35;0.92;0.35" dur="3.6s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# Section 01: About Terminal + Right Focus Cards
# ---------------------------------------------------------------------------

def render_about_bento(cfg: dict[str, Any]) -> str:
    w, h = 1100, 314
    handle = cfg.get("terminal_handle", "muntaha")
    about = cfg.get("about", {})
    lines = about.get("terminal_lines", [])
    cards = about.get("cards", [])

    term_x, term_y, term_w, term_h = 10, 8, 706, 298
    card_x, card_w = 736, 354

    term_rows = []
    y = term_y + 68
    for idx, item in enumerate(lines[:5]):
        ln_cmd = idx * 2 + 1
        ln_out = idx * 2 + 2
        term_rows.append(
            f'<text x="{term_x + 22}" y="{y}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">{ln_cmd}</text>'
            f'<text x="{term_x + 48}" y="{y}" font-family="{FONT_MONO}" font-size="12.2" fill="{COLORS["accent_bright"]}">$<tspan fill="{COLORS["ivory"]}" font-weight="600">  {esc(item["cmd"])}</tspan></text>'
            f'<text x="{term_x + 22}" y="{y + 19}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">{ln_out}</text>'
            f'<text x="{term_x + 48}" y="{y + 19}" font-family="{FONT_MONO}" font-size="11.6" fill="{COLORS["cream"]}">{esc(item["out"])}</text>'
        )
        y += 40

    term_rows.append(
        f'<text x="{term_x + 22}" y="{y + 4}" font-family="{FONT_MONO}" font-size="11.5" fill="{COLORS["dim"]}">11</text>'
        f'<text x="{term_x + 48}" y="{y + 4}" font-family="{FONT_MONO}" font-size="12" fill="{COLORS["accent_bright"]}">$</text>'
        f'<rect x="{term_x + 62}" y="{y - 6}" width="7.5" height="12.5" rx="1" fill="{COLORS["accent_bright"]}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.48;0.5;1" dur="1.05s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    cards_svg = []
    card_h = 92
    card_gap = 11
    for i, c in enumerate(cards[:3]):
        cy = term_y + i * (card_h + card_gap)
        cards_svg.append(f'''
    <rect x="{card_x}" y="{cy}" width="{card_w}" height="{card_h}" rx="14" fill="url(#focusCardBg)" stroke="{COLORS["border_bright"]}" stroke-width="0.9"/>
    <circle cx="{card_x + card_w - 28}" cy="{cy + 28}" r="36" fill="{COLORS["accent"]}" opacity="0.11"/>
    <text x="{card_x + 24}" y="{cy + 26}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.8" fill="{COLORS["accent_soft"]}">{esc(c["label"])}</text>
    <text x="{card_x + 24}" y="{cy + 57}" font-family="{FONT_SERIF}" font-size="25" font-weight="700" fill="{COLORS["ivory"]}">{esc(c["title"])}</text>
    <text x="{card_x + 24}" y="{cy + 76}" font-family="{FONT_SANS}" font-size="11.5" fill="{COLORS["muted"]}">{esc(c["subtitle"])}</text>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="termBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#19100B"/>
      <stop offset="100%" stop-color="#120B08"/>
    </linearGradient>
    <linearGradient id="focusCardBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#291A12"/>
      <stop offset="100%" stop-color="#1B110C"/>
    </linearGradient>
    <clipPath id="termClip">
      <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="16"/>
    </clipPath>
  </defs>

  <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="16" fill="url(#termBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#termClip)">
    <rect x="{term_x}" y="{term_y}" width="{term_w}" height="40" fill="#261912"/>
    <line x1="{term_x}" y1="{term_y + 40}" x2="{term_x + term_w}" y2="{term_y + 40}" stroke="{COLORS["border"]}" stroke-width="0.9"/>
    <circle cx="{term_x + 22}" cy="{term_y + 20}" r="5" fill="#D99B62"/>
    <circle cx="{term_x + 39}" cy="{term_y + 20}" r="5" fill="#9E6A40"/>
    <circle cx="{term_x + 56}" cy="{term_y + 20}" r="5" fill="#5D3D27"/>
    <text x="{term_x + term_w / 2}" y="{term_y + 24}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["muted"]}">{esc(handle)}@indie: ~</text>
    {"".join(term_rows)}
  </g>
  {"".join(cards_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 02: Highlights Board
# ---------------------------------------------------------------------------

def render_recognition_board(cfg: dict[str, Any]) -> str:
    w, h = 1100, 294
    rec = cfg.get("recognition", {})
    featured = rec.get("featured", [])
    stats = rec.get("stats", [])

    bx, by, bw, bh = 10, 8, w - 20, h - 16
    top_h = 152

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
      <text x="{fx + fw - 14:.1f}" y="{fy + 68}" text-anchor="end" font-family="{FONT_SERIF}" font-size="76" font-weight="700" fill="{COLORS["ivory"]}" opacity="0.13" letter-spacing="-2">{esc(item["watermark"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 62}" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.8" fill="{COLORS["accent_soft"]}">{esc(item["eyebrow"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 96}" font-family="{FONT_SERIF}" font-size="30" font-weight="700" fill="{COLORS["ivory"]}">{esc(item["title"])}</text>
      <text x="{fx + 26:.1f}" y="{fy + 118}" font-family="{FONT_SANS}" font-size="11.6" fill="{COLORS["cream"]}" opacity="0.9">{esc(item["subtitle"])}</text>
    </g>''')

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
            f'<text x="{sx + 6:.1f}" y="{sy + 18}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.6" fill="{COLORS["accent_soft"]}">{esc(s["label"])}</text>'
            f'<text x="{sx + 6:.1f}" y="{sy + 54}" font-family="{FONT_SERIF}" font-size="30" font-weight="700" fill="{COLORS["ivory"]}">{esc(s["value"])}</text>'
            f'<text x="{sx + 6:.1f}" y="{sy + 74}" font-family="{FONT_SANS}" font-size="10.8" fill="{COLORS["muted"]}">{esc(s["sub"])}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="recBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1C120C"/>
      <stop offset="100%" stop-color="#251811"/>
    </linearGradient>
    <linearGradient id="featGrad0" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2F1D13"/>
      <stop offset="100%" stop-color="#613B22"/>
    </linearGradient>
    <linearGradient id="featGrad1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2B1A11"/>
      <stop offset="100%" stop-color="#52321D"/>
    </linearGradient>
  </defs>

  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#recBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  {"".join(feat_svg)}
  <line x1="{bx + 28}" y1="{by + top_h + 16}" x2="{bx + bw - 28}" y2="{by + top_h + 16}" stroke="{COLORS["border"]}" stroke-opacity="0.65" stroke-width="0.8"/>
  {"".join(stat_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 03: Project Cards with Animated Brown/Bronze Diagrams
# ---------------------------------------------------------------------------

def _diagram_docs(notes: list[str], x: float, y: float) -> str:
    n0 = notes[0] if len(notes) > 0 else "1 · featured builds"
    n1 = notes[1] if len(notes) > 1 else "2 · skills & craft"
    n2 = notes[2] if len(notes) > 2 else "3 · Gen AI showcase"
    return f'''
  <g transform="translate({x}, {y})">
    <g>
      <rect x="74" y="28" width="128" height="152" rx="10" fill="#2A1B12" stroke="{COLORS["border_bright"]}" stroke-width="1" opacity="0.72" transform="rotate(-10 138 104)"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="5.2s" repeatCount="indefinite"/>
    </g>
    <g>
      <rect x="112" y="22" width="128" height="152" rx="10" fill="#3D2618" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.45" stroke-width="1" opacity="0.86" transform="rotate(-4 176 98)"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-6;0,0" dur="4.6s" begin="0.4s" repeatCount="indefinite"/>
    </g>
    <g>
      <rect x="150" y="18" width="132" height="156" rx="10" fill="#2B1B12" stroke="{COLORS["accent_bright"]}" stroke-opacity="0.85" stroke-width="1.2"/>
      <rect x="168" y="38" width="66" height="7" rx="3.5" fill="{COLORS["ivory"]}" opacity="0.9"/>
      <rect x="168" y="56" width="96" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="69" width="84" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="88" width="94" height="14" rx="4" fill="{COLORS["accent"]}" opacity="0.34" stroke="{COLORS["accent_bright"]}" stroke-opacity="0.7" stroke-width="0.8"/>
      <rect x="168" y="112" width="88" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="125" width="76" height="5" rx="2.5" fill="{COLORS["muted"]}" opacity="0.45"/>
      <rect x="168" y="142" width="52" height="12" rx="6" fill="{COLORS["accent_bright"]}" opacity="0.88"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-7;0,0" dur="4.1s" repeatCount="indefinite"/>
    </g>
    <g font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["accent_soft"]}">
      <text x="154" y="196">{esc(n0)}</text>
      <text x="154" y="210" opacity="0.84">{esc(n1)}</text>
      <text x="154" y="224" opacity="0.7">{esc(n2)}</text>
    </g>
  </g>'''


def _diagram_state_machine(nodes: list[str], notes: list[str], x: float, y: float) -> str:
    n_start = nodes[0] if len(nodes) > 0 else "visitor"
    n_top = nodes[1] if len(nodes) > 1 else "DASHBOARD"
    n_bot = nodes[2] if len(nodes) > 2 else "demo chat"
    top_note = notes[0] if len(notes) > 0 else "LANDING · LIVE CHAT · AUTH"
    bot_note = notes[1] if len(notes) > 1 else "AI SaaS product journey · clean UX"
    return f'''
  <g transform="translate({x}, {y})">
    <text x="190" y="26" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.8" fill="{COLORS["accent_soft"]}">{esc(top_note)}</text>

    <path id="smSuccess" d="M 118 112 C 165 112, 185 82, 232 82" stroke="{COLORS["accent_bright"]}" stroke-width="1.6" fill="none" stroke-opacity="0.85"/>
    <path id="smFail" d="M 118 120 C 165 120, 185 154, 232 154" stroke="{COLORS["muted"]}" stroke-dasharray="4 4" stroke-width="1.3" fill="none" stroke-opacity="0.65"/>

    <circle r="3.6" fill="{COLORS["accent_soft"]}">
      <animateMotion dur="2.6s" repeatCount="indefinite">
        <mpath href="#smSuccess"/>
      </animateMotion>
    </circle>
    <circle r="2.6" fill="{COLORS["cream"]}" opacity="0.8">
      <animateMotion dur="3.4s" begin="-1.3s" repeatCount="indefinite">
        <mpath href="#smFail"/>
      </animateMotion>
    </circle>

    <rect x="20" y="96" width="102" height="40" rx="10" fill="#2B1B12" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.65" stroke-width="1.1"/>
    <text x="71" y="120" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["ivory"]}">{esc(n_start)}</text>

    <rect x="232" y="60" width="114" height="44" rx="10" fill="#5E3921" stroke="{COLORS["accent_bright"]}" stroke-width="1.5">
      <animate attributeName="stroke-opacity" values="0.6;1;0.6" dur="2.4s" repeatCount="indefinite"/>
    </rect>
    <text x="289" y="86" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{COLORS["ivory"]}">{esc(n_top)}</text>

    <rect x="232" y="134" width="114" height="40" rx="10" fill="#21140E" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
    <text x="289" y="158" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{COLORS["cream"]}">{esc(n_bot)}</text>

    <text x="190" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">{esc(bot_note)}</text>
  </g>'''


def _diagram_pipeline(prompt: str, steps: list[str], notes: list[str], subnote: str, x: float, y: float) -> str:
    steps = (steps or ["Browse", "Explore", "Compare", "Animate", "Reserve"])[:5]
    n0 = notes[0] if len(notes) > 0 else "luxury listings · smooth motion"
    n1 = subnote or "MODERN SHOWROOM · CLEAN UI"
    boxes = []
    bw = 62
    bgap = 8
    sx0 = 18
    for i, st in enumerate(steps):
        bx = sx0 + i * (bw + bgap)
        delay = i * 0.65
        boxes.append(f'''
      <rect x="{bx}" y="102" width="{bw}" height="46" rx="8" fill="#2A1A11" stroke="{COLORS["border_bright"]}" stroke-width="1">
        <animate attributeName="stroke" values="{COLORS["border_bright"]};{COLORS["accent_bright"]};{COLORS["border_bright"]}" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
        <animate attributeName="fill" values="#2A1A11;#573520;#2A1A11" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
      </rect>
      <text x="{bx + bw / 2}" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{COLORS["accent_soft"]}">0{i + 1}</text>
      <text x="{bx + bw / 2}" y="136" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" fill="{COLORS["ivory"]}">{esc(st)}</text>''')
        if i < len(steps) - 1:
            boxes.append(
                f'<line x1="{bx + bw + 1}" y1="125" x2="{bx + bw + bgap - 1}" y2="125" stroke="{COLORS["accent_bright"]}" stroke-width="1.2"/>'
            )

    return f'''
  <g transform="translate({x}, {y})">
    <rect x="64" y="34" width="248" height="36" rx="18" fill="#281911" stroke="{COLORS["accent_bright"]}" stroke-opacity="0.72" stroke-width="1"/>
    <text x="188" y="56" text-anchor="middle" font-family="{FONT_SERIF}" font-size="13.5" font-style="italic" fill="{COLORS["ivory"]}">{esc(prompt)}</text>
    <line x1="188" y1="70" x2="188" y2="96" stroke="{COLORS["accent_bright"]}" stroke-width="1.2" stroke-dasharray="3 3"/>
    <polygon points="184,94 192,94 188,101" fill="{COLORS["accent_bright"]}"/>
    {"".join(boxes)}
    <text x="188" y="198" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" fill="{COLORS["accent_soft"]}">{esc(n0)}</text>
    <text x="188" y="216" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" letter-spacing="1.2" fill="{COLORS["muted"]}">{esc(n1)}</text>
  </g>'''


def _diagram_layers(layer_labels: list[str], notes: list[str], x: float, y: float) -> str:
    n0 = notes[0] if len(notes) > 0 else "RESPONSIVE LAYOUT · CLEAN STOREFRONT"
    lbls = (layer_labels or ["UI & Storefront", "Bootstrap Grid", "JS Interactivity", "HTML5 & CSS3"])[:4]
    strokes = ["#E5A86E", "#C9854B", "#9A6238", "#6E4427"]
    planes = []
    for i, lbl in enumerate(lbls):
        ly = 36 + i * 42
        planes.append(f'''
      <g>
        <polygon points="190,{ly} 312,{ly + 24} 190,{ly + 48} 68,{ly + 24}" fill="#2E1D13" fill-opacity="0.78" stroke="{strokes[i]}" stroke-width="1.2"/>
        <text x="190" y="{ly + 28}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["ivory"]}">{esc(lbl)}</text>
        <animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="4.2s" begin="{i * 0.4:.1f}s" repeatCount="indefinite"/>
      </g>''')

    return f'''
  <g transform="translate({x}, {y})">
    {"".join(reversed(planes))}
    <text x="190" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" letter-spacing="0.8" fill="{COLORS["accent_soft"]}">{esc(n0)}</text>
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
        accent_span = f'  <tspan font-size="21" font-style="italic" font-weight="400" fill="{COLORS["accent_soft"]}">{esc(title_accent)}</tspan>'

    metrics_svg = []
    for i, m in enumerate(metrics[:3]):
        mx = 42 + i * 195
        if i > 0:
            metrics_svg.append(
                f'<line x1="{mx - 20}" y1="158" x2="{mx - 20}" y2="202" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.8"/>'
            )
        metrics_svg.append(
            f'<text x="{mx}" y="185" font-family="{FONT_SERIF}" font-size="25" font-weight="700" fill="{COLORS["ivory"]}">{esc(m["value"])}</text>'
            f'<text x="{mx}" y="203" font-family="{FONT_SANS}" font-size="10.2" fill="{COLORS["muted"]}">{esc(m["label"])}</text>'
        )

    tags_svg = []
    tx = 42
    for t in tags[:6]:
        tw = max(48, 22 + len(t) * 6.6)
        if tx + tw > 650:
            break
        tags_svg.append(
            f'<rect x="{tx}" y="224" width="{tw:.0f}" height="24" rx="12" fill="#2A1A12" stroke="{COLORS["border_bright"]}" stroke-width="0.8"/>'
            f'<text x="{tx + tw / 2:.0f}" y="240" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["cream"]}">{esc(t)}</text>'
        )
        tx += tw + 8

    dx, dy = 682, 16
    if diag == "state_machine":
        diag_svg = _diagram_state_machine(proj.get("diagram_nodes", []), notes, dx, dy)
    elif diag == "pipeline":
        diag_svg = _diagram_pipeline(
            proj.get("diagram_prompt", '"find your dream ride"'),
            proj.get("diagram_steps", []),
            notes,
            proj.get("diagram_subnote", ""),
            dx,
            dy,
        )
    elif diag == "layers":
        diag_svg = _diagram_layers(proj.get("diagram_layers", []), notes, dx, dy)
    else:
        diag_svg = _diagram_docs(notes, dx, dy)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="projBg-{idx}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1C120C"/>
      <stop offset="56%" stop-color="#22160F"/>
      <stop offset="100%" stop-color="#442A1B"/>
    </linearGradient>
    <radialGradient id="projGlow-{idx}" cx="0.84" cy="0.46" r="0.46">
      <stop offset="0%" stop-color="{COLORS["accent"]}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#22160F" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="projClip-{idx}">
      <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="18"/>
    </clipPath>
  </defs>

  <rect x="10" y="8" width="{w - 20}" height="{h - 16}" rx="18" fill="url(#projBg-{idx})" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#projClip-{idx})">
    <rect x="10" y="8" width="{w - 20}" height="{h - 16}" fill="url(#projGlow-{idx})"/>
    <line x1="668" y1="28" x2="668" y2="{h - 28}" stroke="{COLORS["border"]}" stroke-opacity="0.48" stroke-width="0.9"/>

    <text x="42" y="42" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="1.8" fill="{COLORS["accent_soft"]}"><tspan fill="{COLORS["accent_bright"]}" font-weight="700">{esc(idx)}</tspan>  ·  {esc(meta)}</text>
    <text x="42" y="86" font-family="{FONT_SERIF}" font-size="36" font-weight="700" letter-spacing="-0.8" fill="{COLORS["ivory"]}">{esc(title)}{accent_span}</text>
    <text x="42" y="114" font-family="{FONT_SANS}" font-size="13.2" fill="{COLORS["cream"]}">{esc(desc)}</text>
    <text x="42" y="136" font-family="{FONT_MONO}" font-size="10.3" fill="{COLORS["muted"]}"><tspan fill="{COLORS["accent_bright"]}" font-weight="700">BUILT » </tspan>{esc(built)}</text>

    <line x1="42" y1="150" x2="640" y2="150" stroke="{COLORS["border"]}" stroke-opacity="0.5" stroke-width="0.7"/>
    {"".join(metrics_svg)}
    {"".join(tags_svg)}
    {diag_svg}
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# Section 04: Toolkit Bento Grid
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
            f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.7" fill="{COLORS["accent_soft"]}">'
            f'<tspan fill="{COLORS["accent_bright"]}" font-weight="700">{esc(c["num"])}</tspan>  {esc(c["label"])}</text>'
        )
        ly = cy + 32
        for line in c.get("lines", []):
            sz = line.get("size", "md")
            if sz == "lg":
                fs, ff, fw, col_txt = 23, FONT_SERIF, 700, COLORS["ivory"]
                step = 29
            elif sz == "md":
                fs, ff, fw, col_txt = 18.5, FONT_SERIF, 600, COLORS["cream"]
                step = 25
            elif sz == "xs":
                fs, ff, fw, col_txt = 9.2, FONT_MONO, 500, COLORS["accent_soft"]
                step = 18
            else:
                fs, ff, fw, col_txt = 12.6, FONT_SANS, 500, COLORS["muted"]
                step = 21

            items_svg.append(
                f'<text x="{cx:.1f}" y="{ly:.1f}" font-family="{ff}" font-size="{fs}" font-weight="{fw}" fill="{col_txt}">{esc(line["text"])}</text>'
            )
            if line.get("badge"):
                bx_badge = cx + len(line["text"]) * 14.8 + 18
                items_svg.append(
                    f'<rect x="{bx_badge:.1f}" y="{ly - 13:.1f}" width="50" height="16" rx="4" fill="#4B2F1D" stroke="{COLORS["accent_bright"]}" stroke-width="0.7"/>'
                    f'<text x="{bx_badge + 25:.1f}" y="{ly - 2:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" letter-spacing="1" fill="{COLORS["accent_soft"]}">{esc(line["badge"])}</text>'
                )
            ly += step

    diamonds = []
    for ix in (bx + cw, bx + 2 * cw):
        iy = by + ch
        diamonds.append(
            f'<rect x="{ix - 5:.1f}" y="{iy - 5:.1f}" width="10" height="10" fill="{COLORS["bg_card"]}" stroke="{COLORS["accent_bright"]}" stroke-width="1.2" transform="rotate(45 {ix:.1f} {iy:.1f})"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="tkBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1C120C"/>
      <stop offset="50%" stop-color="#170F0A"/>
      <stop offset="100%" stop-color="#291A11"/>
    </linearGradient>
    <radialGradient id="tkGlow" cx="0.5" cy="0.5" r="0.6">
      <stop offset="0%" stop-color="{COLORS["bronze_glow"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#170F0A" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#tkBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="url(#tkGlow)"/>

  <line x1="{bx + cw:.1f}" y1="{by + 16}" x2="{bx + cw:.1f}" y2="{by + bh - 16}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>
  <line x1="{bx + 2 * cw:.1f}" y1="{by + 16}" x2="{bx + 2 * cw:.1f}" y2="{by + bh - 16}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>
  <line x1="{bx + 18}" y1="{by + ch:.1f}" x2="{bx + bw - 18}" y2="{by + ch:.1f}" stroke="{COLORS["border"]}" stroke-opacity="0.7" stroke-width="0.9"/>

  {"".join(diamonds)}
  {"".join(items_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 06: More Builds & Creative Lab (4x2 Bronze Frame)
# ---------------------------------------------------------------------------

def render_more_builds(cfg: dict[str, Any]) -> str:
    w, h = 1100, 276
    cards = cfg.get("more_builds", {}).get("cards", [])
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
        dot_els = [
            f'<circle cx="{cx + cw - 16 - d * 9:.1f}" cy="{cy + 20:.1f}" r="2.6" fill="{COLORS["accent_soft"]}" opacity="{0.95 - d * 0.14:.2f}"/>'
            for d in range(min(dots, 5))
        ]
        lines_els = [
            f'<text x="{cx + 18:.1f}" y="{cy + 52 + li * 17:.1f}" font-family="{FONT_SANS}" font-size="11.6" font-weight="600" fill="{COLORS["ivory"]}">{esc(text)}</text>'
            for li, text in enumerate(c.get("items", [])[:3])
        ]
        grid_svg.append(f'''
    <rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="12" fill="#1B120C" stroke="{COLORS["border_bright"]}" stroke-opacity="0.82" stroke-width="0.9"/>
    <text x="{cx + 18:.1f}" y="{cy + 24:.1f}" font-family="{FONT_MONO}" font-size="9.6" font-weight="700" letter-spacing="1.7" fill="{COLORS["accent_soft"]}">{esc(c["issuer"])}</text>
    {"".join(dot_els)}
    {"".join(lines_els)}''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="certFrame" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#3E2618"/>
      <stop offset="50%" stop-color="#6B4226"/>
      <stop offset="100%" stop-color="#352014"/>
    </linearGradient>
  </defs>
  <rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="18" fill="url(#certFrame)" stroke="{COLORS["accent_bright"]}" stroke-opacity="0.48" stroke-width="1"/>
  {"".join(grid_svg)}
</svg>
'''


# ---------------------------------------------------------------------------
# Section 07: Footer Banner
# ---------------------------------------------------------------------------

def render_footer_banner(cfg: dict[str, Any]) -> str:
    w, h = 1100, 212
    name = cfg.get("footer_name", cfg.get("first_name", "Muntaha Shafique"))
    ft = cfg.get("footer", {})
    tagline = ft.get("tagline", "")
    caption = ft.get("caption", "")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="footBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E130D"/>
      <stop offset="50%" stop-color="#5E3921"/>
      <stop offset="100%" stop-color="#22150E"/>
    </linearGradient>
    <radialGradient id="footGlow" cx="0.5" cy="0.42" r="0.52">
      <stop offset="0%" stop-color="{COLORS["accent_bright"]}" stop-opacity="0.4">
        <animate attributeName="stop-opacity" values="0.32;0.48;0.32" dur="5.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#1E130D" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="footSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#F2CFA5" stop-opacity="0.1"/>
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
    <line x1="64" y1="36" x2="{w - 64}" y2="36" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.24" stroke-width="0.8"/>
    <text x="{w / 2}" y="114" text-anchor="middle" font-family="{FONT_SERIF}" font-size="56" font-weight="700" letter-spacing="-1" fill="{COLORS["ivory"]}">{esc(name)}</text>
    <text x="{w / 2}" y="148" text-anchor="middle" font-family="{FONT_SERIF}" font-size="16" font-style="italic" fill="{COLORS["accent_soft"]}">{esc(tagline)}</text>
    <text x="{w / 2}" y="176" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2.6" fill="{COLORS["cream"]}" opacity="0.78">{esc(caption)}</text>
  </g>
</svg>
'''


# ---------------------------------------------------------------------------
# README.md Assembly
# ---------------------------------------------------------------------------

def render_readme(cfg: dict[str, Any], buttons: dict[str, str]) -> str:
    socials = cfg.get("social_links", [])
    projects = cfg.get("projects", [])

    # Hero 2x2 local SVG buttons
    hero_btns = [
        register_button(buttons, f"social-{i}", s["label"], s["value"], s["url"], s.get("icon", "globe"))
        for i, s in enumerate(socials[:4], start=1)
    ]
    hero_row1 = " &nbsp; ".join(hero_btns[:2])
    hero_row2 = " &nbsp; ".join(hero_btns[2:4])

    # Project blocks with local SVG buttons
    project_blocks = []
    for i, proj in enumerate(projects, start=1):
        links_html = " &nbsp; ".join(
            register_button(buttons, f"proj-{i:02d}-{j}", lk["label"], lk["value"], lk["url"], lk.get("icon", "github"))
            for j, lk in enumerate(proj.get("links", []), start=1)
        )
        project_blocks.append(
            f'<p align="center">\n'
            f'  <img src="./assets/project-{i:02d}.svg" width="100%" alt="{esc(proj["title"])}"/>\n'
            f'</p>\n'
            f'<p align="center">\n'
            f'  {links_html}\n'
            f'</p>'
        )

    connect_row = " &nbsp; ".join(hero_btns)

    return f'''<div align="center">

<!-- HERO BANNER -->
<img src="./assets/hero-banner.svg" width="100%" alt="{esc(cfg.get("first_name", "Muntaha"))} {esc(cfg.get("last_name", "Shafique"))} — Espresso Editorial Profile"/>

<br/><br/>

<p align="center">
  {hero_row1}
  <br/>
  {hero_row2}
</p>

<!-- 01 · ABOUT -->
<br/>
<img src="./assets/section-01-header.svg" width="100%" alt="01 About"/>
<img src="./assets/about-bento.svg" width="100%" alt="About terminal and focus areas"/>

<!-- 02 · HIGHLIGHTS -->
<br/>
<img src="./assets/section-02-header.svg" width="100%" alt="02 Highlights"/>
<img src="./assets/recognition-board.svg" width="100%" alt="Highlights and stats"/>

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
<img src="./assets/contribution-snake.svg" width="100%" alt="Animated espresso-brown GitHub contribution calendar"/>

<br/>
<p align="center">
  <img src="./assets/github-stats.svg" width="52%" alt="GitHub at a glance"/>
</p>

<!-- 06 · MORE BUILDS -->
<br/>
<img src="./assets/section-06-header.svg" width="100%" alt="06 More Builds"/>
<img src="./assets/more-builds.svg" width="100%" alt="Experiments and creative lab"/>

<!-- 07 · CONNECT -->
<br/>
<img src="./assets/section-07-header.svg" width="100%" alt="07 Connect"/>

<p align="center">
  {connect_row}
</p>

<br/>
<img src="./assets/footer-banner.svg" width="100%" alt="{esc(cfg.get("footer_name", "Muntaha Shafique"))} Footer"/>

</div>
'''


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)

    # Remove stale old-theme files if present
    for old_name in ("certifications.svg",):
        old_p = ASSETS / old_name
        if old_p.exists():
            old_p.unlink()
    for old_btn in ASSETS.glob("btn-*.svg"):
        old_btn.unlink()

    headers = {
        "section-01-header.svg": render_section_header(
            "01", "ABOUT", "Hello, I'm", f"{cfg.get('greeting_name', 'Muntaha')}.",
            cfg.get("about", {}).get("section_tag", "KARACHI · PAKISTAN"),
        ),
        "section-02-header.svg": render_section_header(
            "02", "HIGHLIGHTS", "Proof, on the record.", "",
            cfg.get("recognition", {}).get("section_tag", ""),
        ),
        "section-03-header.svg": render_section_header(
            "03", "SELECTED WORK", "Projects,", "crafted with purpose.",
            "FOUR PINNED REPOSITORIES",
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
            "06", cfg.get("more_builds", {}).get("eyebrow", "MORE BUILDS"),
            cfg.get("more_builds", {}).get("title_main", "Experiments &"),
            cfg.get("more_builds", {}).get("title_italic", "creative lab."),
            cfg.get("more_builds", {}).get("section_tag", ""),
        ),
        "section-07-header.svg": render_section_header(
            "07", "CONNECT",
            cfg.get("footer", {}).get("connect_title", "Let's build something"),
            cfg.get("footer", {}).get("connect_italic", "worth remembering."),
            cfg.get("footer", {}).get("section_tag", "OPEN TO COLLAB"),
        ),
    }

    outputs: dict[str, str] = {
        "hero-banner.svg": render_hero(cfg),
        "about-bento.svg": render_about_bento(cfg),
        "recognition-board.svg": render_recognition_board(cfg),
        "tech-stack.svg": render_toolkit(cfg),
        "contribution-snake.svg": render_contribution_svg(
            username=cfg.get("github_username", "muntaha-shafique"),
            weeks=None,
            stats=cfg.get("github_stats_fallback", {}),
        ),
        "github-stats.svg": render_github_stats_svg(cfg.get("github_stats_fallback", {})),
        "more-builds.svg": render_more_builds(cfg),
        "footer-banner.svg": render_footer_banner(cfg),
        **headers,
    }

    for i, proj in enumerate(cfg.get("projects", []), start=1):
        outputs[f"project-{i:02d}.svg"] = render_project_card(proj)

    buttons: dict[str, str] = {}
    readme_text = render_readme(cfg, buttons)
    outputs.update(buttons)

    for fname, svg in outputs.items():
        (ASSETS / fname).write_text(svg, encoding="utf-8")

    readme_path = ROOT / "README.md"
    readme_path.write_text(readme_text, encoding="utf-8")

    print(f"Generated {len(outputs)} SVGs in {ASSETS}")
    print(f"Generated {readme_path}")


if __name__ == "__main__":
    main()
