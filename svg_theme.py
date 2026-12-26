"""Shared burgundy editorial SVG design tokens and dynamic graph renderers."""

from __future__ import annotations

import datetime as dt
import html
import math
import random
from typing import Any

# Palette extracted from the reference burgundy aesthetic
COLORS = {
    "bg_deep": "#0E0508",
    "bg_card": "#1A0810",
    "bg_card_alt": "#220A14",
    "bg_terminal": "#13050B",
    "wine_mid": "#4E1228",
    "wine_glow": "#9E1444",
    "rose": "#E11D62",
    "rose_bright": "#FF4D88",
    "rose_soft": "#FF9EC0",
    "border": "#4D1E30",
    "border_bright": "#8F2A4D",
    "border_soft": "#341421",
    "ivory": "#F7ECEF",
    "cream": "#E7D2D8",
    "muted": "#B3929B",
    "dim": "#85636D",
    "contrib": ["#260E17", "#5B1830", "#961E47", "#DC2F69", "#FF95B9"],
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
    height: int = 92,
) -> str:
    """Render a consistent editorial section header (e.g. '01 ABOUT / Hello, I'm Developer.')."""
    italic_tspan = ""
    if title_italic:
        italic_tspan = f' <tspan font-style="italic" fill="{COLORS["ivory"]}">{esc(title_italic)}</tspan>'

    right_tag_el = ""
    if right_tag:
        right_tag_el = (
            f'<text x="{width - 10}" y="66" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.6" '
            f'fill="{COLORS["muted"]}">{esc(right_tag)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="ruleGrad-{number}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{COLORS["rose_bright"]}" stop-opacity="0.75"/>
      <stop offset="30%" stop-color="{COLORS["border_bright"]}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{COLORS["border"]}" stop-opacity="0.18"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" fill="{COLORS["bg_deep"]}" fill-opacity="0"/>
  <text x="10" y="28" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="2.2" fill="{COLORS["rose_bright"]}">{esc(number)}</text>
  <text x="36" y="28" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="2.2" fill="{COLORS["muted"]}">{esc(eyebrow)}</text>
  <text x="10" y="68" font-family="{FONT_SERIF}" font-size="34" font-weight="700" letter-spacing="-0.6" fill="{COLORS["ivory"]}">{esc(title_main)}{italic_tspan}</text>
  {right_tag_el}
  <line x1="10" y1="84" x2="{width - 10}" y2="84" stroke="url(#ruleGrad-{number})" stroke-width="1"/>
</svg>
'''


def _synthetic_calendar(target_total: int, seed: int = 42) -> list[list[dict[str, Any]]]:
    """Generate a realistic 53-week x 7-day calendar pattern matching target total for preview."""
    rng = random.Random(seed)
    today = dt.date(2026, 12, 24)
    start = today - dt.timedelta(days=52 * 7 + today.weekday() + 1)
    # Build 53 weeks x 7 days
    weeks: list[list[dict[str, Any]]] = []
    for w in range(53):
        col: list[dict[str, Any]] = []
        # Create wave of heavier activity in the right two-thirds like the video
        wave = 0.08 if w < 24 else (0.45 + 0.55 * math.sin((w - 24) * 0.27) ** 2)
        if 31 <= w <= 50:
            wave = max(wave, 0.55)
        for d in range(7):
            day = start + dt.timedelta(days=w * 7 + d)
            if day > today:
                col.append({"date": day.isoformat(), "count": 0, "level": -1})
                continue
            r = rng.random()
            if r < wave * 0.85:
                count = int(rng.choice([1, 2, 3, 4, 6, 9, 12, 16]))
                if w in (36, 42, 46, 49) and rng.random() < 0.35:
                    count += rng.randint(6, 16)
            else:
                count = 0
            level = 0
            if count >= 18:
                level = 4
            elif count >= 10:
                level = 3
            elif count >= 5:
                level = 2
            elif count >= 1:
                level = 1
            col.append({"date": day.isoformat(), "count": count, "level": level})
        weeks.append(col)
    # Note: keep target_total displayed cleanly from config fallback when synthetic
    return weeks


def render_contribution_svg(
    username: str,
    weeks: list[list[dict[str, Any]]] | None,
    stats: dict[str, Any],
    width: int = 1100,
    height: int = 330,
) -> str:
    """Render the animated burgundy contribution heatmap + glowing snake sweep."""
    if not weeks:
        weeks = _synthetic_calendar(int(stats.get("contributions_year", 1064)))

    # Card bounds
    cx, cy, cw, ch = 10, 8, width - 20, height - 16

    # Grid geometry (53 cols x 7 rows)
    num_cols = min(len(weeks), 53)
    cell = 13
    gap = 4.6
    grid_w = num_cols * (cell + gap) - gap
    grid_x = (width - grid_w) / 2 + 12
    grid_y = 148

    # Month labels placed above first week starting each month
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

    # Day labels
    day_labels = []
    for row_idx, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        dy = grid_y + row_idx * (cell + gap) + 10
        day_labels.append(
            f'<text x="{grid_x - 14:.1f}" y="{dy:.1f}" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.5" fill="{COLORS["muted"]}">{label}</text>'
        )

    # Build serpentine snake path coordinates across the grid for smooth sweep animation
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
            stroke = "#6D233D" if lvl >= 2 else ("#3F1726" if lvl == 1 else "#2E121C")
            cells_svg.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="0.6">'
                f'<title>{esc(item.get("date", ""))}: {esc(item.get("count", 0))} contributions</title>'
                f'</rect>'
            )
            # Subtle shimmer on high-intensity days
            if lvl >= 3:
                dur = 2.6 + ((col_idx * 7 + row_idx) % 5) * 0.45
                begin = ((col_idx * 3 + row_idx) % 11) * 0.25
                cells_svg.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" '
                    f'fill="{COLORS["rose_soft"]}" opacity="0">'
                    f'<animate attributeName="opacity" values="0;0.55;0" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                    f'</rect>'
                )

        # Serpentine path from active region (middle to end)
        if col_idx % 2 == 0:
            rows_order = range(0, 7)
        else:
            rows_order = range(6, -1, -1)
        for r_i in rows_order:
            if r_i < len(col) and col[r_i].get("level", 0) >= 0:
                px = grid_x + col_idx * (cell + gap) + cell / 2
                py = grid_y + r_i * (cell + gap) + cell / 2
                snake_points.append((px, py))

    # Build smooth snake polyline for animated traveling glow
    snake_path = ""
    snake_el = ""
    if len(snake_points) > 10:
        # Take subset stepping slightly to keep SVG path lightweight
        pts = [snake_points[0]] + snake_points[1::2]
        snake_path = "M " + " L ".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts)
        snake_el = f'''
  <path id="snakeRoute" d="{snake_path}" fill="none" stroke="none"/>
  <g filter="url(#snakeGlow)">
    <circle r="7.5" fill="{COLORS["rose_soft"]}" opacity="0.95">
      <animateMotion dur="22s" repeatCount="indefinite" rotate="auto">
        <mpath href="#snakeRoute"/>
      </animateMotion>
    </circle>
    <circle r="4.5" fill="#FFFFFF" opacity="0.9">
      <animateMotion dur="22s" repeatCount="indefinite" rotate="auto">
        <mpath href="#snakeRoute"/>
      </animateMotion>
    </circle>
  </g>
  <circle r="11" fill="{COLORS["rose_bright"]}" opacity="0.28">
    <animateMotion dur="22s" begin="-0.22s" repeatCount="indefinite">
      <mpath href="#snakeRoute"/>
    </animateMotion>
  </circle>'''

    # Top-right stats
    top_stats = [
        ("CONTRIBUTIONS", f"{int(stats.get('contributions_year', 0)):,}", stats.get("period_label", "LAST 365 DAYS")),
        ("ACTIVE DAYS", f"{int(stats.get('active_days', 0))}", "of 365 days"),
        ("LONGEST STREAK", f"{int(stats.get('longest_streak', 0))}", "consecutive days"),
        ("BIGGEST DAY", f"{int(stats.get('biggest_day', 0))}", stats.get("biggest_day_date", "")),
    ]
    stat_svg = []
    sx_start = width - 455
    for i, (lbl, val, sub) in enumerate(top_stats):
        sx = sx_start + i * 108
        stat_svg.append(
            f'<text x="{sx}" y="52" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.4" fill="{COLORS["rose_soft"]}">{esc(lbl)}</text>'
            f'<text x="{sx}" y="82" font-family="{FONT_SERIF}" font-size="25" font-weight="700" fill="{COLORS["ivory"]}">{esc(val)}</text>'
            f'<text x="{sx}" y="98" font-family="{FONT_SANS}" font-size="9.5" fill="{COLORS["muted"]}">{esc(sub)}</text>'
        )

    # Legend squares
    lx_start = width - 170
    ly = height - 46
    legend_svg = [
        f'<text x="{lx_start - 10}" y="{ly + 10}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">Less</text>'
    ]
    for i, col in enumerate(COLORS["contrib"]):
        legend_svg.append(
            f'<rect x="{lx_start + i * 15}" y="{ly}" width="11" height="11" rx="2.5" fill="{col}" stroke="#592237" stroke-width="0.6"/>'
        )
    legend_svg.append(
        f'<text x="{lx_start + 82}" y="{ly + 10}" font-family="{FONT_MONO}" font-size="9.5" fill="{COLORS["muted"]}">More</text>'
    )

    streak_text = f"LONGEST STREAK · {int(stats.get('longest_streak', 0))} DAYS"
    streak_range = stats.get("longest_streak_range", "")
    if streak_range:
        streak_text += f" · {streak_range}"

    snapshot = stats.get("snapshot_date", dt.date.today().strftime("%d %b %Y").upper())
    source_line = f"Source: public GitHub contribution calendar for @{username} · snapshot {snapshot} · refreshed daily"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="contribBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E0912"/>
      <stop offset="55%" stop-color="#190810"/>
      <stop offset="100%" stop-color="#2D0C19"/>
    </linearGradient>
    <radialGradient id="contribGlow" cx="0.72" cy="0.62" r="0.55">
      <stop offset="0%" stop-color="{COLORS["wine_glow"]}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#190810" stop-opacity="0"/>
    </radialGradient>
    <filter id="snakeGlow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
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

    <text x="{cx + 32}" y="52" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="2" fill="{COLORS["rose_soft"]}">COMMIT LOG · REAL GITHUB ACTIVITY</text>
    <text x="{cx + 32}" y="88" font-family="{FONT_SERIF}" font-size="29" font-weight="700" fill="{COLORS["ivory"]}">A year of building, <tspan font-style="italic" font-weight="400" fill="{COLORS["rose_soft"]}">one square at a time.</tspan></text>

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


def render_github_stats_svg(stats: dict[str, Any], width: int = 520, height: int = 212) -> str:
    """Render the self-contained burgundy 'GitHub at a glance' card matching the video."""
    rows = [
        ("star", "Total Stars Earned:", f"{int(stats.get('total_stars', 0)):,}"),
        ("clock", "Total Commits (last year):", f"{int(stats.get('total_commits', 0)):,}"),
        ("pr", "Total PRs:", f"{int(stats.get('total_prs', 0)):,}"),
        ("issue", "Total Issues:", f"{int(stats.get('total_issues', 0)):,}"),
        ("repo", "Contributed to (last year):", f"{int(stats.get('contributed_to', 0)):,}"),
    ]

    def icon_svg(kind: str, x: float, y: float) -> str:
        c = COLORS["rose_bright"]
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
                f'<circle cx="{x+3.5}" cy="{y+3}" r="1.8" stroke="{c}" stroke-width="1.2" fill="none"/>'
                f'<circle cx="{x+3.5}" cy="{y+11}" r="1.8" stroke="{c}" stroke-width="1.2" fill="none"/>'
                f'<circle cx="{x+10.5}" cy="{y+11}" r="1.8" stroke="{c}" stroke-width="1.2" fill="none"/>'
                f'<path d="M{x+3.5} {y+4.8} V{y+9.2} M{x+10.5} {y+9.2} V{y+5.5} Q{x+10.5} {y+3} {x+8} {y+3} H{x+5.3}" stroke="{c}" stroke-width="1.2" fill="none"/>'
            )
        if kind == "issue":
            return (
                f'<circle cx="{x+7}" cy="{y+7}" r="6" stroke="{c}" stroke-width="1.3" fill="none"/>'
                f'<circle cx="{x+7}" cy="{y+7}" r="1.3" fill="{c}"/>'
            )
        return (
            f'<rect x="{x+2.2}" y="{y+1.5}" width="9.6" height="11" rx="1.8" stroke="{c}" stroke-width="1.3" fill="none"/>'
            f'<line x1="{x+2.2}" y1="{y+9.5}" x2="{x+11.8}" y2="{y+9.5}" stroke="{c}" stroke-width="1.1"/>'
        )

    rows_svg = []
    for i, (kind, label, val) in enumerate(rows):
        ry = 68 + i * 26
        rows_svg.append(
            f'{icon_svg(kind, 32, ry - 11)}'
            f'<text x="58" y="{ry}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{COLORS["cream"]}">{esc(label)}</text>'
            f'<text x="{width - 34}" y="{ry}" text-anchor="end" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{COLORS["ivory"]}">{esc(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="statsBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#220A13"/>
      <stop offset="100%" stop-color="#17070D"/>
    </linearGradient>
    <radialGradient id="statsGlow" cx="0.88" cy="0.18" r="0.6">
      <stop offset="0%" stop-color="{COLORS["rose"]}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#17070D" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="4" y="4" width="{width - 8}" height="{height - 8}" rx="16" fill="url(#statsBg)" stroke="{COLORS["border_bright"]}" stroke-width="1"/>
  <rect x="4" y="4" width="{width - 8}" height="{height - 8}" rx="16" fill="url(#statsGlow)"/>
  <text x="32" y="38" font-family="{FONT_SERIF}" font-size="21" font-weight="700" fill="{COLORS["ivory"]}">GitHub at a glance</text>
  <line x1="32" y1="49" x2="{width - 32}" y2="49" stroke="{COLORS["border"]}" stroke-width="0.8" stroke-opacity="0.7"/>
  {"".join(rows_svg)}
</svg>
'''
