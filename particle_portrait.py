"""Build an animated SVG particle portrait & header dust field from avatar.jpg.

Produces pure GitHub-safe SVG (SMIL animations, zero JavaScript, zero external URLs)
matching the warm espresso-brown, terracotta & champagne-gold profile aesthetic.
"""

from __future__ import annotations

import colorsys
import math
import random
from collections import deque
from pathlib import Path
from typing import Tuple

from PIL import Image, ImageEnhance, ImageFilter


def _color_dist(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> float:
    dr = a[0] - b[0]
    dg = a[1] - b[1]
    db = a[2] - b[2]
    return math.sqrt(dr * dr + dg * dg + db * db)


def _compute_bg_mask(img: Image.Image, tol: float = 19.0) -> list[list[bool]]:
    """Flood-fill from all border pixels to cleanly mark the flat studio background."""
    w, h = img.size
    px = img.load()
    # Sample corner average as background color
    samples = [px[4, 4], px[w - 5, 4], px[4, h // 2], px[w - 5, h // 2], px[4, h - 5]]
    bg = (
        sum(s[0] for s in samples) // len(samples),
        sum(s[1] for s in samples) // len(samples),
        sum(s[2] for s in samples) // len(samples),
    )

    visited = [[False] * w for _ in range(h)]
    q: deque[tuple[int, int]] = deque()

    def push(x: int, y: int) -> None:
        if 0 <= x < w and 0 <= y < h and not visited[y][x]:
            if _color_dist(px[x, y], bg) <= tol:
                visited[y][x] = True
                q.append((x, y))

    for x in range(w):
        push(x, 0)
        push(x, h - 1)
    for y in range(h):
        push(0, y)
        push(w - 1, y)

    while q:
        x, y = q.popleft()
        push(x + 1, y)
        push(x - 1, y)
        push(x, y + 1)
        push(x, y - 1)

    return visited


def _lift_warm_particle_color(r: int, g: int, b: int, lum: float, edge: float) -> str:
    """Enhance warmth, luminance & clarity so dots glow against dark espresso."""
    h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
    # Remove any stray cool/blue specular reflection (e.g., headphone glare)
    if 0.42 <= h <= 0.78:
        s *= 0.25
        h = 0.08
    if lum < 0.16:
        v = 0.20 + edge * 0.36
        s = min(0.55, s * 0.75 + 0.16)
    else:
        v = min(1.0, (v ** 0.85) * 1.15 + edge * 0.20)
        s = min(0.92, s * 1.06)
    if edge > 0.36 and v > 0.55:
        h = (h * 0.85 + 0.085 * 0.15)
        v = min(1.0, v + 0.10)
    rr, gg, bb = colorsys.hsv_to_rgb(h, s, v)
    return f"#{int(rr * 255):02x}{int(gg * 255):02x}{int(bb * 255):02x}"


def build_particle_portrait_svg(
    avatar_path: Path,
    cx: float = 868.0,
    cy: float = 194.0,
    radius: float = 104.0,
    grid_n: int = 58,
    seed: int = 42,
) -> tuple[str, str]:
    """Return (portrait_particles_svg, drifting_ambient_particles_svg)."""
    rng = random.Random(seed)

    im = Image.open(avatar_path).convert("RGB")
    iw, ih = im.size
    # Square crop framing headphones, eyes, hijab, hand & upper shoulders cleanly
    crop_box = (
        int(iw * 0.18),
        int(ih * 0.05),
        int(iw * 0.86),
        int(ih * 0.73),
    )
    sq = im.crop(crop_box).resize((grid_n, grid_n), Image.Resampling.LANCZOS)

    # Slight contrast boost before sampling
    sq_enhanced = ImageEnhance.Contrast(sq).enhance(1.18)
    bg_mask = _compute_bg_mask(sq, tol=21.0)

    # Sobel-like edge map from grayscale
    gray = sq_enhanced.convert("L")
    edge_img = gray.filter(ImageFilter.FIND_EDGES)
    px = sq_enhanced.load()
    gpx = gray.load()
    epx = edge_img.load()

    step = (radius * 2.0) / grid_n
    x0 = cx - radius
    y0 = cy - radius

    # Organize dots into 5 animation groups for silky living shimmer (minimal SVG size!)
    groups: list[list[str]] = [[], [], [], [], []]
    disp_dots: list[str] = []

    for gy in range(grid_n):
        for gx in range(grid_n):
            if bg_mask[gy][gx]:
                # Add very sparse floating stardust right outside silhouette for aura
                if rng.random() < 0.035:
                    px_x = x0 + (gx + 0.5) * step + rng.uniform(-1.5, 1.5)
                    px_y = y0 + (gy + 0.5) * step + rng.uniform(-1.5, 1.5)
                    if math.hypot(px_x - cx, px_y - cy) <= radius * 1.18:
                        rr = rng.uniform(0.65, 1.35)
                        col = rng.choice(["#E5A86E", "#F2CFA5", "#D4814B", "#C9854B"])
                        op = rng.uniform(0.28, 0.72)
                        disp_dots.append(f'<circle cx="{px_x:.1f}" cy="{px_y:.1f}" r="{rr:.2f}" fill="{col}" opacity="{op:.2f}"/>')
                continue

            # Subtle organic hex stagger for particle aesthetic
            stagger = step * 0.28 if (gy % 2 == 1) else -step * 0.14
            dx = x0 + (gx + 0.5) * step + stagger + rng.uniform(-0.22, 0.22)
            dy = y0 + (gy + 0.5) * step + rng.uniform(-0.22, 0.22)

            dist_c = math.hypot(dx - cx, dy - cy)
            if dist_c > radius - 1.5:
                continue

            # Smooth radial fade near the circle edge
            edge_fade = 1.0
            if dist_c > radius * 0.84:
                edge_fade = max(0.0, (radius - dist_c) / (radius * 0.16))
                if rng.random() > edge_fade * 1.15:
                    continue

            r, g, b = px[gx, gy]
            lum = gpx[gx, gy] / 255.0
            edge = min(1.0, epx[gx, gy] / 140.0)

            # Dot radius driven by luminance + edge detail (keeps eyes, brows, hand crisp!)
            # Face/eyes window gets extra fine crisp dots
            norm_x = gx / grid_n
            norm_y = gy / grid_n
            in_face = (0.34 <= norm_x <= 0.68) and (0.20 <= norm_y <= 0.44)

            if in_face:
                # Extra sharp rendering around eyes/brows so likeness pops unmistakably!
                dot_r = step * (0.34 + 0.22 * lum + 0.12 * edge)
            elif lum < 0.12 and edge < 0.25:
                # Headphones dark glossy shell: keep sleek dark-bronze micro dots
                dot_r = step * (0.25 + 0.22 * edge)
            else:
                dot_r = step * (0.24 + 0.30 * lum + 0.16 * edge)

            dot_r = max(0.65, min(step * 0.54, dot_r))
            color = _lift_warm_particle_color(r, g, b, lum, edge)
            op = min(0.98, (0.48 + 0.48 * max(lum, edge * 0.9)) * edge_fade)
            if in_face:
                op = min(1.0, op + 0.16)

            # Pick subtle shimmer group (mostly steady, small subset pulses softly)
            g_idx = 0 if (gx + gy) % 4 != 0 else rng.randint(1, 4)
            groups[g_idx].append(
                f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dot_r:.2f}" fill="{color}" opacity="{op:.2f}"/>'
            )

    # Assemble portrait particle layers with silky breathing/shimmering animations
    portrait_parts = [
        f'<g id="pp-base">{"".join(groups[0])}</g>',
        f'<g id="pp-shim1">{"".join(groups[1])}<animate attributeName="opacity" values="1;0.68;1" dur="3.6s" repeatCount="indefinite"/></g>',
        f'<g id="pp-shim2">{"".join(groups[2])}<animate attributeName="opacity" values="0.72;1;0.72" dur="4.2s" begin="0.8s" repeatCount="indefinite"/></g>',
        f'<g id="pp-shim3">{"".join(groups[3])}<animate attributeName="opacity" values="1;0.6;1" dur="3.1s" begin="1.4s" repeatCount="indefinite"/></g>',
        f'<g id="pp-shim4">{"".join(groups[4])}<animate attributeName="opacity" values="0.65;1;0.65" dur="4.8s" begin="0.4s" repeatCount="indefinite"/></g>',
    ]

    # Ambient drifting particles across the full header (denser around portrait, dissolving left)
    drift_slow: list[str] = []
    drift_mid: list[str] = []
    drift_twinkle: list[str] = []
    constellation_pts: list[tuple[float, float]] = []

    # 1) Dissolving stream drifting off the left/right of the portrait
    for _ in range(72):
        angle = rng.uniform(0, math.tau)
        dist = rng.uniform(radius * 0.96, radius * 1.62)
        px_x = cx + math.cos(angle) * dist * rng.uniform(1.0, 1.35)
        px_y = cy + math.sin(angle) * dist * 0.92
        if not (24 <= px_x <= 1076 and 20 <= px_y <= 366):
            continue
        rr = rng.uniform(0.75, 2.1)
        col = rng.choice(["#F2CFA5", "#E5A86E", "#D97F46", "#C9854B", "#FFF2DF"])
        op = rng.uniform(0.28, 0.82)
        el = f'<circle cx="{px_x:.1f}" cy="{px_y:.1f}" r="{rr:.2f}" fill="{col}" opacity="{op:.2f}"/>'
        bucket = rng.choice((drift_slow, drift_mid, drift_twinkle))
        bucket.append(el)
        if dist < radius * 1.48 and len(constellation_pts) < 18 and rng.random() < 0.35:
            constellation_pts.append((px_x, px_y))

    # 2) Flowing stardust particles sweeping across the middle & left header
    for _ in range(72):
        px_x = rng.uniform(55, 765)
        px_y = rng.uniform(28, 354)
        # Slightly denser near right side merging into portrait aura
        if px_x < 440 and rng.random() < 0.38:
            continue
        rr = rng.uniform(0.75, 1.95)
        col = rng.choice(["#E5A86E", "#F2CFA5", "#D98A4E", "#C9854B", "#FFF0DC"])
        op = rng.uniform(0.18, 0.62)
        el = f'<circle cx="{px_x:.1f}" cy="{px_y:.1f}" r="{rr:.2f}" fill="{col}" opacity="{op:.2f}"/>'
        rng.choice((drift_slow, drift_mid, drift_twinkle)).append(el)

    # Subtle constellation hairlines around the portrait halo
    lines_svg = []
    for i in range(len(constellation_pts)):
        x1, y1 = constellation_pts[i]
        for j in range(i + 1, len(constellation_pts)):
            x2, y2 = constellation_pts[j]
            d = math.hypot(x2 - x1, y2 - y1)
            if 28 < d < 78:
                lines_svg.append(
                    f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                    f'stroke="#E5A86E" stroke-opacity="0.14" stroke-width="0.7"/>'
                )

    ambient_svg = f'''
    <g id="hero-constellation">{"".join(lines_svg[:22])}</g>
    <g id="hero-aura-dust">{"".join(disp_dots)}
      <animate attributeName="opacity" values="0.75;1;0.75" dur="5.2s" repeatCount="indefinite"/>
    </g>
    <g id="hero-drift-slow">{"".join(drift_slow)}
      <animateTransform attributeName="transform" type="translate" values="0,0;-10,-6;0,0" dur="10s" repeatCount="indefinite"/>
    </g>
    <g id="hero-drift-mid">{"".join(drift_mid)}
      <animateTransform attributeName="transform" type="translate" values="0,0;-16,5;0,0" dur="7.5s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.85;0.48;0.85" dur="5.5s" repeatCount="indefinite"/>
    </g>
    <g id="hero-twinkle">{"".join(drift_twinkle)}
      <animate attributeName="opacity" values="0.35;0.95;0.35" dur="4.2s" repeatCount="indefinite"/>
    </g>'''

    return "\n      ".join(portrait_parts), ambient_svg
