"""Fetch live GitHub contributions & stats via GraphQL API and refresh SVGs.

Runs automatically inside GitHub Actions every day, or locally if GH_TOKEN is set.
Falls back cleanly to config.json values when no token is configured.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from svg_theme import render_contribution_svg, render_github_stats_svg

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
CONFIG_PATH = ROOT / "config.json"


GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes { stargazerCount }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_github_data(username: str, token: str) -> dict[str, Any]:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "muntaha-profile-updater",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def compute_streaks(all_days: list[dict[str, Any]]) -> tuple[int, str, int, str, int]:
    active_days = 0
    longest = 0
    cur = 0
    cur_start = ""
    best_start = ""
    best_end = ""
    biggest = 0
    biggest_date = ""

    for d in all_days:
        c = int(d["count"])
        date_str = d["date"]
        if c > 0:
            active_days += 1
            if cur == 0:
                cur_start = date_str
            cur += 1
            if cur > longest:
                longest = cur
                best_start = cur_start
                best_end = date_str
            if c > biggest:
                biggest = c
                biggest_date = date_str
        else:
            cur = 0

    def fmt(iso: str) -> str:
        if not iso:
            return ""
        return dt.date.fromisoformat(iso).strftime("%d %b %Y").upper()

    streak_range = f"{fmt(best_start)} – {fmt(best_end)}" if best_start and best_end else ""
    return active_days, streak_range, biggest, fmt(biggest_date), longest


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    username = os.environ.get("GH_USERNAME") or cfg.get("github_username", "")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")

    ASSETS.mkdir(parents=True, exist_ok=True)
    stats: dict[str, Any] = dict(cfg.get("github_stats_fallback", {}))
    weeks_out: list[list[dict[str, Any]]] | None = None

    if token and username and username != "YOUR_GITHUB_USERNAME":
        try:
            user = fetch_github_data(username, token)
            coll = user["contributionsCollection"]
            cal = coll["contributionCalendar"]
            weeks_raw = cal["weeks"]
            weeks_out = []
            flat_days = []
            for w in weeks_raw[-53:]:
                col = []
                for d in w["contributionDays"]:
                    item = {
                        "date": d["date"],
                        "count": int(d["contributionCount"]),
                        "level": LEVEL_MAP.get(d["contributionLevel"], 0),
                    }
                    col.append(item)
                    flat_days.append(item)
                weeks_out.append(col)

            active_days, streak_range, biggest, biggest_date, longest = compute_streaks(flat_days)
            stars = sum(int(n["stargazerCount"]) for n in user["repositories"]["nodes"])

            first_d = dt.date.fromisoformat(flat_days[0]["date"]).strftime("%b %Y").upper()
            last_d = dt.date.fromisoformat(flat_days[-1]["date"]).strftime("%b %Y").upper()

            stats = {
                "total_repos": int(user["repositories"]["totalCount"]),
                "followers": int(user["followers"]["totalCount"]),
                "total_stars": stars,
                "total_commits": int(coll["totalCommitContributions"]),
                "total_prs": int(coll["totalPullRequestContributions"]),
                "total_issues": int(coll["totalIssueContributions"]),
                "contributed_to": int(coll["totalRepositoryContributions"]),
                "contributions_year": int(cal["totalContributions"]),
                "active_days": active_days,
                "longest_streak": longest,
                "longest_streak_range": streak_range,
                "biggest_day": biggest,
                "biggest_day_date": biggest_date,
                "period_label": f"{first_d} – {last_d}",
                "snapshot_date": dt.date.today().strftime("%d %b %Y").upper(),
            }
            print(f"Fetched real GitHub data for @{username}: {stats['contributions_year']} contributions.")
        except (urllib.error.URLError, RuntimeError, KeyError) as exc:
            print(f"Warning: could not fetch live GitHub data ({exc}); using config fallback.")
    else:
        print("No GH_TOKEN; generating preview SVGs from config.json.")

    (ASSETS / "contribution-snake.svg").write_text(
        render_contribution_svg(username=username, weeks=weeks_out, stats=stats), encoding="utf-8"
    )
    (ASSETS / "github-stats.svg").write_text(
        render_github_stats_svg(stats=stats), encoding="utf-8"
    )
    print("Wrote assets/contribution-snake.svg and assets/github-stats.svg")


if __name__ == "__main__":
    main()
