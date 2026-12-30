"""Fill the open-source section of README.md with my PRs to other people's repos.

Runs daily in GitHub Actions. Bigger projects (by stars) come first.
PRs closed without merging are left out.
Usage: python3 scripts/oss.py   (GITHUB_TOKEN optional, raises the rate limit)
"""
import json
import os
import re
import urllib.parse
import urllib.request
from html import escape

USER = "beastb728"
README = "README.md"
START, END = "<!-- OSS:START -->", "<!-- OSS:END -->"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def prs():
    q = urllib.parse.quote(f"author:{USER} type:pr -user:{USER}")
    items = api(f"/search/issues?q={q}&per_page=100&sort=created&order=desc")["items"]
    out = []
    for it in items:
        merged = bool(it.get("pull_request", {}).get("merged_at"))
        if it["state"] == "closed" and not merged:
            continue
        repo = it["repository_url"].split("/repos/", 1)[1]
        out.append({
            "repo": repo,
            "owner": repo.split("/")[0],
            "number": it["number"],
            "title": it["title"],
            "url": it["html_url"],
            "merged": merged,
        })
    stars = {r: api(f"/repos/{r}")["stargazers_count"] for r in {p["repo"] for p in out}}
    out.sort(key=lambda p: (-stars[p["repo"]], not p["merged"], -p["number"]))
    return out


def render(items):
    merged = sum(p["merged"] for p in items)
    review = len(items) - merged
    projects = len({p["repo"] for p in items})
    head = (
        f'<p align="center">'
        f'<img src="https://img.shields.io/badge/merged-{merged}-9ece6a?style=for-the-badge&labelColor=1a1b27" alt="{merged} merged" /> '
        f'<img src="https://img.shields.io/badge/in_review-{review}-e0af68?style=for-the-badge&labelColor=1a1b27" alt="{review} in review" /> '
        f'<img src="https://img.shields.io/badge/projects-{projects}-7aa2f7?style=for-the-badge&labelColor=1a1b27" alt="{projects} projects" />'
        f"</p>"
    )
    rows = []
    for p in items:
        status = "🟣 merged" if p["merged"] else "🟡 in review"
        title = escape(p["title"].strip())
        if len(title) > 80:
            title = title[:77].rstrip() + "…"
        rows.append(
            "<tr>"
            f'<td><img src="https://github.com/{p["owner"]}.png?size=40" width="20" height="20" alt="" /> '
            f'<a href="https://github.com/{p["repo"]}"><b>{escape(p["repo"])}</b></a></td>'
            f'<td><a href="{p["url"]}">#{p["number"]}</a> {title}</td>'
            f"<td>{status}</td>"
            "</tr>"
        )
    table = (
        "<table>\n<tr><th>Project</th><th>Pull request</th><th>Status</th></tr>\n"
        + "\n".join(rows)
        + "\n</table>"
    )
    return f"{head}\n\n{table}"


def main():
    with open(README) as f:
        text = f.read()
    block = f"{START}\n{render(prs())}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        with open(README, "w") as f:
            f.write(new)
        print("README updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
