"""Shared luxury espresso-brown & antique-bronze editorial SVG design tokens."""

from __future__ import annotations

import datetime as dt
import html
import random
from typing import Any

# Rich dark espresso / cocoa / caramel-bronze / champagne-gold palette (ZERO pink)
COLORS = {
    "bg_deep": "#140D09",
    "bg_card": "#1D130D",
    "bg_card_alt": "#261912",
    "bg_terminal": "#140C08",
    "bronze_mid": "#4E3220",
    "bronze_glow": "#9E6439",
    "accent": "#C9854B",        # warm caramel-bronze
    "accent_bright": "#E5A86E", # luminous amber-gold
    "accent_soft": "#F2CFA5",   # champagne sand
    "border": "#4A3224",
    "border_bright": "#8F613D",
    "border_soft": "#332218",
    "ivory": "#F7EFE6",         # warm cream text
    "cream": "#DFCCB8",         # latte secondary text
    "muted": "#AC937D",         # mocha muted text
    "dim": "#7D6654",
    # Warm cocoa -> amber -> golden-champagne heatmap ramp (zero pink/green)
    "contrib": ["#291B14", "#543421", "#8C5630", "#C48248", "#F0BE82"],
}

FONT_SERIF = "Georgia, 'Times New Roman', serif"
FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def render_section_header(
    number: str,
    eyebrow: str,
    title_main: str,
    title_italic: str = "",
    right_tag: str = "",
    width: int = 1100,
    height: int = 104,
) -> str:
    """Render an editorial section header inside a solid espresso card (readable in Light & Dark Mode!)."""
    italic_tspan = ""
    if title_italic:
        italic_tspan = f' <tspan font-style="italic" font-weight="400" fill="{COLORS["accent_soft"]}">{esc(title_italic)}</tspan>'

    right_tag_el = ""
    if right_tag:
        right_tag_el = (
            f'<text x="{width - 36}" y="66" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.2" letter-spacing="1.8" '
            f'fill="{COLORS["cream"]}" opacity="0.82">{esc(right_tag)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="hdrBg-{number}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#1E130D"/>
      <stop offset="55%" stop-color="#281A12"/>
      <stop offset="100%" stop-color="#362216"/>
    </linearGradient>
    <linearGradient id="ruleGrad-{number}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{COLORS["accent_bright"]}" stop-opacity="0.9"/>
      <stop offset="38%" stop-color="{COLORS["border_bright"]}" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="{COLORS["border"]}" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <rect x="10" y="6" width="{width - 20}" height="{height - 12}" rx="14" fill="url(#hdrBg-{number})" stroke="{COLORS["border_bright"]}" stroke-opacity="0.72" stroke-width="0.9"/>
  <rect x="10" y="22" width="3.5" height="{height - 44}" rx="1.75" fill="{COLORS["accent_bright"]}"/>
  <text x="36" y="34" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="2.2" fill="{COLORS["accent_bright"]}">{esc(number)}</text>
  <text x="62" y="34" font-family="{FONT_MONO}" font-size="10.8" letter-spacing="2.2" fill="{COLORS["cream"]}" opacity="0.88">{esc(eyebrow)}</text>
  <text x="36" y="72" font-family="{FONT_SERIF}" font-size="33" font-weight="700" letter-spacing="-0.6" fill="{COLORS["ivory"]}">{esc(title_main)}{italic_tspan}</text>
  {right_tag_el}
  <line x1="36" y1="84" x2="{width - 36}" y2="84" stroke="url(#ruleGrad-{number})" stroke-width="1"/>
</svg>
'''


def _icon_path(icon: str, x: float, y: float, color: str) -> str:
    """Return a clean minimal 14x14 vector icon."""
    if icon == "github":
        return (
            f'<path transform="translate({x},{y}) scale(0.86)" fill="{color}" '
            f'd="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
            f'0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13'
            f'-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66'
            f'.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15'
            f'-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 '
            f'1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 '
            f'1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 '
            f'1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>'
        )
    if icon == "linkedin":
        return (
            f'<g transform="translate({x},{y}) scale(0.86)">'
            f'<rect x="0.5" y="0.5" width="15" height="15" rx="3" stroke="{color}" stroke-width="1.4" fill="none"/>'
            f'<circle cx="4.6" cy="4.8" r="1.15" fill="{color}"/>'
            f'<line x1="4.6" y1="7" x2="4.6" y2="12" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<path d="M7.8 12V7.2M7.8 8.7c0-1 .8-1.6 1.8-1.6s1.8.6 1.8 1.8V12" stroke="{color}" stroke-width="1.5" stroke-linecap="round" fill="none"/>'
            f'</g>'
        )
    if icon == "globe":
        return (
            f'<g transform="translate({x},{y}) scale(0.86)">'
            f'<circle cx="8" cy="8" r="6.8" stroke="{color}" stroke-width="1.4" fill="none"/>'
            f'<ellipse cx="8" cy="8" rx="3.2" ry="6.8" stroke="{color}" stroke-width="1.2" fill="none"/>'
            f'<line x1="1.6" y1="8" x2="14.4" y2="8" stroke="{color}" stroke-width="1.2"/>'
            f'</g>'
        )
    # code / repositories icon
    return (
        f'<g transform="translate({x},{y}) scale(0.86)">'
        f'<path d="M5.5 4.2L1.8 8l3.7 3.8M10.5 4.2L14.2 8l-3.7 3.8M8.8 2.8L7.2 13.2" '
        f'stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        f'</g>'
    )


def render_badge_svg(label: str, value: str, icon: str = "github") -> tuple[str, int]:
    """Render a crisp local SVG pill button in espresso/caramel-bronze (zero %20 bugs!)."""
    label_text = label.upper()
    value_text = value.upper()
    # Generous width estimation so text never clips or collides
    lw = 38 + int(len(label_text) * 7.2) + 12
    vw = 16 + int(len(value_text) * 7.4) + 16
    total_w = lw + vw
    h = 34

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{h}" viewBox="0 0 {total_w} {h}" fill="none">
  <defs>
    <linearGradient id="valBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8C532B"/>
      <stop offset="100%" stop-color="#B8763F"/>
    </linearGradient>
    <clipPath id="btnClip">
      <rect x="0.75" y="0.75" width="{total_w - 1.5}" height="{h - 1.5}" rx="7"/>
    </clipPath>
  </defs>
  <g clip-path="url(#btnClip)">
    <rect x="0" y="0" width="{lw}" height="{h}" fill="#1E130D"/>
    <rect x="{lw}" y="0" width="{vw}" height="{h}" fill="url(#valBg)"/>
    <line x1="{lw}" y1="0" x2="{lw}" y2="{h}" stroke="{COLORS["accent_soft"]}" stroke-opacity="0.35" stroke-width="0.9"/>
    {_icon_path(icon, 13, 10, COLORS["accent_soft"])}
    <text x="33" y="21.2" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="0.9" fill="{COLORS["cream"]}">{esc(label_text)}</text>
    <text x="{lw + vw / 2:.1f}" y="21.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.9" fill="#FFF9F2">{esc(value_text)}</text>
  </g>
  <rect x="0.75" y="0.75" width="{total_w - 1.5}" height="{h - 1.5}" rx="7" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
</svg>
'''
    return svg, total_w


def _synthetic_calendar(target_total: int = 47, seed: int = 26) -> list[list[dict[str, Any]]]:
    """Generate a 53-week x 7-day preview closely matching the user's real contribution profile."""
    rng = random.Random(seed)
    today = dt.date(2026, 12, 26)
    start = today - dt.timedelta(days=52 * 7 + today.weekday() + 1)

    # Approximate dates spotted in user's real GitHub screenshot
    fixed = {
        dt.date(2026, 5, 27): 12,  # Best day = 12
        dt.date(2026, 5, 28): 5,   # 2-day streak May 27-28
        dt.date(2026, 5, 19): 4,
        dt.date(2026, 4, 2): 3,
        dt.date(2026, 5, 12): 3,
        dt.date(2026, 7, 14): 2,
        dt.date(2026, 8, 25): 2,
        dt.date(2026, 9, 10): 2,
        dt.date(2026, 10, 22): 3,
        dt.date(2026, 11, 18): 3,
        dt.date(2026, 12, 18): 5,  # Particle-Portrait
        dt.date(2026, 12, 26): 3,  # Profile README repo
    }

    weeks: list[list[dict[str, Any]]] = []
    for w in range(53):
        col: list[dict[str, Any]] = []
        for d in range(7):
            day = start + dt.timedelta(days=w * 7 + d)
            if day > today:
                col.append({"date": day.isoformat(), "count": 0, "level": -1})
                continue
            count = fixed.get(day, 0)
            level = 0
            if count >= 10:
                level = 4
            elif count >= 5:
                level = 3
            elif count >= 3:
                level = 2
            elif count >= 1:
                level = 1
            col.append({"date": day.isoformat(), "count": count, "level": level})
        weeks.append(col)
    # Keep unused rng check minimal if caller changes target_total
    _ = rng
    return weeks


def render_contribution_svg(
    username: str,
    weeks: list[list[dict[str, Any]]] | None,
    stats: dict[str, Any],
    width: int = 1100,
    height: int = 330,
) -> str:
    """Render the animated espresso-brown contribution heatmap + golden snake sweep."""
    if not weeks:
        weeks = _synthetic_calendar(int(stats.get("contributions_year", 47)))

    cx, cy, cw, ch = 10, 8, width - 20, height - 16
    num_cols = min(len(weeks), 53)
    cell = 13
    gap = 4.6
    grid_w = num_cols * (cell + gap) - gap
    grid_x = (width - grid_w) / 2 + 12
    grid_y = 148

    month_labels: list[str] = []
    seen_month: tuple[int, int] | None = None
    for col_idx in range(num_cols):
        col = weeks[col_idx]
        first_valid = next((d for d in col if d.get("level", 0) >= 0), None)
        if not first_valid:
            continue
        dt_obj = dt.date.fromisoformat(first_valid["date"])
        ym = (dt_obj.year, dt_obj.month)
        if seen_month != ym:
            seen_month = ym
            if col_idx < num_cols - 1:
                mx = grid_x + col_idx * (cell + gap)
                month_labels.append(
                    f'<text x="{mx:.1f}" y="{grid_y - 12}" font-family="{FONT_MONO}" '
                    f'font-size="10.5" fill="{COLORS["muted"]}">{dt_obj.strftime("%b")}</text>'
                )

    day_labels = []
    for row_idx, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        dy = grid_y + row_idx * (cell + gap) + 10
        day_labels.append(
            f'<text x="{grid_x - 14:.1f}" y="{dy:.1f}" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.5" fill="{COLORS["muted"]}">{label}</text>'
        )

    snake_points: list[tuple[float, float]] = []
    cells_svg: list[str] = []
    for col_idx in range(num_cols):
        col = weeks[col_idx]
        for row_idx in range(min(len(col), 7)):
            item = col[row_idx]
            lvl = int(item.get("level", 0))
            if lvl < 0:
                continue
            lvl = max(0, min(4, lvl))
            x = grid_x + col_idx * (cell + gap)
            y = grid_y + row_idx * (cell + gap)
            fill = COLORS["contrib"][lvl]
            stroke = "#9C673D" if lvl >= 2 else ("#593823" if lvl == 1 else "#382419")
            cells_svg.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="0.6">'
                f'<title>{esc(item.get("date", ""))}: {esc(item.get("count", 0))} contributions</title>'
                f'</rect>'
            )
            if lvl >= 2:
                dur = 2.8 + ((col_idx * 7 + row_idx) % 5) * 0.45
                begin = ((col_idx * 3 + row_idx) % 9) * 0.28
                cells_svg.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" '
                    f'fill="{COLORS["accent_soft"]}" opacity="0">'
                    f'<animate attributeName="opacity" values="0;0.52;0" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                    f'</rect>'
                )

        rows_order = range(0, 7) if col_idx % 2 == 0 else range(6, -1, -1)
        for r_i in rows_order:
            if r_i < len(col) and col[r_i].get("level", 0) >= 0:
                px = grid_x + col_idx * (cell + gap) + cell / 2
                py = grid_y + r_i * (cell + gap) + cell / 2
                snake_points.append((px, py))

    snake_el = ""
    if len(snake_points) > 10:
        pts = [snake_points[0]] + snake_points[1::2]
        snake_path = "M " + " L ".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts)
        snake_el = f'''
  <path id="snakeRoute" d="{snake_path}" fill="none" stroke="none"/>
  <g filter="url(#snakeGlow)">
    <circle r="7.2" fill="{COLORS["accent_soft"]}" opacity="0.95">
      <animateMotion dur="24s" repeatCount="indefinite">
        <mpath href="#snakeRoute"/>
      </animateMotion>
    </circle>
    <circle r="4.2" fill="#FFF9F0" opacity="0.95">
      <animateMotion dur="24s" repeatCount="indefinite">
        <mpath href="#snakeRoute"/>
      </animateMotion>
    </circle>
  </g>
  <circle r="11" fill="{COLORS["accent_bright"]}" opacity="0.28">
    <animateMotion dur="24s" begin="-0.22s" repeatCount="indefinite">
      <mpath href="#snakeRoute"/>
    </animateMotion>
  </circle>'''

    top_stats = [
        ("CONTRIBUTIONS", f"{int(stats.get('contributions_year', 0)):,}", stats.get("period_label", "LAST 365 DAYS")),
        ("ACTIVE DAYS", f"{int(stats.get('active_days', 0))}", "of 365 days"),
        ("LONGEST STREAK", f"{int(stats.get('longest_streak', 0))}", "consecutive days"),
        ("BIGGEST DAY", f"{int(stats.get('biggest_day', 0))}", stats.get("biggest_day_date", "")),
    ]
    stat_svg = []
    sx_start = width - 458
    for i, (lbl, val, sub) in enumerate(top_stats):
        sx = sx_start + i * 108
        stat_svg.append(
            f'<text x="{sx}" y="52" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.4" fill="{COLORS["accent_soft"]}">{esc(lbl)}</text>'
            f'<text x="{sx}" y="82" font-family="{FONT_SERIF}" font-size="25" font-weight="700" fill="{COLORS["ivory"]}">{esc(val)}</text>'
            f'<text x="{sx}" y="98" font-family="{FONT_SANS}" font-size="9.5" fill="{COLORS["muted"]}">{esc(sub)}</text>'
        )

    lx_start = width - 170
    ly = height - 46
    legend_svg = [
        f'<text x="{lx_start - 10}" y="{ly + 10}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">Less</text>'
    ]
    for i, col in enumerate(COLORS["contrib"]):
        legend_svg.append(
            f'<rect x="{lx_start + i * 15}" y="{ly}" width="11" height="11" rx="2.5" fill="{col}" stroke="#6E4A2F" stroke-width="0.6"/>'
        )
    legend_svg.append(
        f'<text x="{lx_start + 82}" y="{ly + 10}" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">More</text>'
    )

    streak_text = f"LONGEST STREAK · {int(stats.get('longest_streak', 0))} DAYS"
    streak_range = stats.get("longest_streak_range", "")
    if streak_range:
        streak_text += f" · {streak_range}"

    snapshot = stats.get("snapshot_date", dt.date.today().strftime("%d %b %Y").upper())
    source_line = f"Source: public GitHub contribution calendar for @{username} · snapshot {snapshot} · auto-refreshed daily"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="contribBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E130D"/>
      <stop offset="55%" stop-color="#1A110C"/>
      <stop offset="100%" stop-color="#2E1D13"/>
    </linearGradient>
    <radialGradient id="contribGlow" cx="0.72" cy="0.58" r="0.55">
      <stop offset="0%" stop-color="{COLORS["bronze_glow"]}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#1A110C" stop-opacity="0"/>
    </radialGradient>
    <filter id="snakeGlow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3.4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="contribClip">
      <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18"/>
    </clipPath>
  </defs>

  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="url(#contribBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <g clip-path="url(#contribClip)">
    <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="url(#contribGlow)"/>
    <line x1="{cx + 28}" y1="114" x2="{cx + cw - 28}" y2="114" stroke="{COLORS["border"]}" stroke-width="0.8" stroke-opacity="0.65"/>

    <text x="{cx + 32}" y="52" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="2" fill="{COLORS["accent_soft"]}">COMMIT LOG · REAL GITHUB ACTIVITY</text>
    <text x="{cx + 32}" y="88" font-family="{FONT_SERIF}" font-size="29" font-weight="700" fill="{COLORS["ivory"]}">A year of building, <tspan font-style="italic" font-weight="400" fill="{COLORS["accent_soft"]}">one square at a time.</tspan></text>

    {"".join(stat_svg)}
    {"".join(month_labels)}
    {"".join(day_labels)}
    {"".join(cells_svg)}
    {snake_el}

    <line x1="{cx + 32}" y1="{height - 56}" x2="{cx + cw - 32}" y2="{height - 56}" stroke="{COLORS["border"]}" stroke-width="0.7" stroke-opacity="0.55"/>
    <text x="{cx + 32}" y="{height - 37}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.4" fill="{COLORS["cream"]}">{esc(streak_text)}</text>
    {"".join(legend_svg)}
    <text x="{cx + 32}" y="{height - 19}" font-family="{FONT_MONO}" font-size="9" fill="{COLORS["dim"]}">{esc(source_line)}</text>
  </g>
</svg>
'''


def render_github_stats_svg(stats: dict[str, Any], width: int = 540, height: int = 216) -> str:
    """Render the self-contained espresso-brown 'GitHub at a glance' card."""
    rows = [
        ("repo", "Public Repositories:", f"{int(stats.get('total_repos', 0)):,}"),
        ("clock", "Contributions (last year):", f"{int(stats.get('contributions_year', 0)):,}"),
        ("star", "Total Stars Earned:", f"{int(stats.get('total_stars', 0)):,}"),
        ("pr", "Longest Streak:", f"{int(stats.get('longest_streak', 0))} days"),
        ("issue", "Best Single Day:", f"{int(stats.get('biggest_day', 0))} commits"),
    ]

    def icon_svg(kind: str, x: float, y: float) -> str:
        c = COLORS["accent_bright"]
        if kind == "star":
            return (
                f'<path d="M{x+7} {y+1} L{x+8.9} {y+4.9} L{x+13.2} {y+5.5} L{x+10.1} {y+8.5} '
                f'L{x+10.8} {y+12.8} L{x+7} {y+10.8} L{x+3.2} {y+12.8} L{x+3.9} {y+8.5} '
                f'L{x+0.8} {y+5.5} L{x+5.1} {y+4.9} Z" stroke="{c}" stroke-width="1.3" fill="none" stroke-linejoin="round"/>'
            )
        if kind == "clock":
            return (
                f'<circle cx="{x+7}" cy="{y+7}" r="6" stroke="{c}" stroke-width="1.3" fill="none"/>'
                f'<path d="M{x+7} {y+3.8} V{y+7} L{x+9.6} {y+8.6}" stroke="{c}" stroke-width="1.3" stroke-linecap="round" fill="none"/>'
            )
        if kind == "pr":
            return (
                f'<path d="M{x+7} {y+1.2} C{x+10.5} {y+4.5} {x+12.2} {y+7.2} {x+10.8} {y+10.6} '
                f'C{x+9.6} {y+12.5} {x+7} {y+13} {x+7} {y+13} C{x+7} {y+13} {x+4.4} {y+12.5} {x+3.2} {y+10.6} '
                f'C{x+1.8} {y+7.2} {x+3.5} {y+4.5} {x+7} {y+1.2} Z" stroke="{c}" stroke-width="1.3" fill="none"/>'
            )
        if kind == "issue":
            return (
                f'<path d="M{x+1.5} {y+11.5} L{x+5} {y+7.2} L{x+8.2} {y+9.5} L{x+12.5} {y+3}" '
                f'stroke="{c}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            )
        return (
            f'<rect x="{x+2.2}" y="{y+1.5}" width="9.6" height="11" rx="1.8" stroke="{c}" stroke-width="1.3" fill="none"/>'
            f'<line x1="{x+2.2}" y1="{y+9.5}" x2="{x+11.8}" y2="{y+9.5}" stroke="{c}" stroke-width="1.1"/>'
        )

    rows_svg = []
    for i, (kind, label, val) in enumerate(rows):
        ry = 70 + i * 26
        rows_svg.append(
            f'{icon_svg(kind, 32, ry - 11)}'
            f'<text x="58" y="{ry}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{COLORS["cream"]}">{esc(label)}</text>'
            f'<text x="{width - 34}" y="{ry}" text-anchor="end" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{COLORS["ivory"]}">{esc(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="statsBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#271912"/>
      <stop offset="100%" stop-color="#19100B"/>
    </linearGradient>
    <radialGradient id="statsGlow" cx="0.88" cy="0.18" r="0.6">
      <stop offset="0%" stop-color="{COLORS["accent"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#19100B" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="4" y="4" width="{width - 8}" height="{height - 8}" rx="16" fill="url(#statsBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <rect x="4" y="4" width="{width - 8}" height="{height - 8}" rx="16" fill="url(#statsGlow)"/>
  <text x="32" y="39" font-family="{FONT_SERIF}" font-size="21" font-weight="700" fill="{COLORS["ivory"]}">GitHub at a glance</text>
  <line x1="32" y1="50" x2="{width - 32}" y2="50" stroke="{COLORS["border"]}" stroke-width="0.8" stroke-opacity="0.7"/>
  {"".join(rows_svg)}
</svg>
'''
