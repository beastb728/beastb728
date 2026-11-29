"""Rewrite the recently-worked-on list in README.md from the GitHub API."""
import json
import os
import re
import urllib.request
from datetime import datetime

USER = "beastb728"
COUNT = 5
SKIP = {USER, "ripple", "ghostkeys"}  # repos never to list
START, END = "<!-- RECENT:START -->", "<!-- RECENT:END -->"


def fetch_repos():
    req = urllib.request.Request(
        f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=50&type=owner",
        headers={"Accept": "application/vnd.github+json"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as res:
        return json.load(res)


def shorten(text, limit=140):
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def main():
    repos = [
        r for r in fetch_repos()
        if r["name"] not in SKIP and not r["archived"] and not r["private"] and r["description"]
    ][:COUNT]

    lines = []
    for r in repos:
        month = datetime.strptime(r["pushed_at"][:10], "%Y-%m-%d").strftime("%b %Y")
        lines.append(f"- **[{r['name']}]({r['html_url']})**: {shorten(r['description'])} <sub>`{month}`</sub>")

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new)


if __name__ == "__main__":
    main()
