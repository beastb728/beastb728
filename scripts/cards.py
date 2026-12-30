"""Draw a project card (SVG) for each featured repo, in the Tokyo Night colours.

Runs daily in GitHub Actions so stars and descriptions stay current.
Usage: python3 scripts/cards.py   (GITHUB_TOKEN optional, raises the rate limit)
"""
import json
import os
import textwrap
import urllib.request
from html import escape

USER = "beastb728"
REPOS = [
    "FogLink",
    "EzPC",
    "urban-heat-intelligence-platform",
    "emergent-language",
    "bittorrent-from-scratch",
    "chat-wrapped",
]
OUT = "assets/cards"

LANG_COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
    "Kotlin": "#A97BFF", "Go": "#00ADD8", "C++": "#f34b7d", "Shell": "#89e051",
    "Jupyter Notebook": "#DA5B0B", "HTML": "#e34c26",
}
# GitHub counts notebooks as their own language; show what they really are.
LANG_LABEL = {"Jupyter Notebook": "Python"}


def fetch(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{USER}/{repo}")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def card(data):
    W, H = 420, 150
    name = escape(data["name"])
    lines = textwrap.wrap(data.get("description") or "", 58)[:3]
    if len(textwrap.wrap(data.get("description") or "", 58)) > 3:
        lines[-1] = lines[-1].rstrip(" .,") + "…"
    lang = data.get("language") or ""
    color = LANG_COLORS.get(lang, "#7aa2f7")
    lang = LANG_LABEL.get(lang, lang)
    stars, forks = data["stargazers_count"], data["forks_count"]

    desc = "".join(
        f'<text x="24" y="{72 + i * 19}" class="d" style="animation-delay:{0.15 + i * 0.1:.2f}s">{escape(t)}</text>'
        for i, t in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{name}">
<style>
  .t{{font:600 17px 'Segoe UI',Ubuntu,'Helvetica Neue',sans-serif;fill:#7aa2f7}}
  .d{{font:400 13px 'Segoe UI',Ubuntu,sans-serif;fill:#a9b1d6;opacity:0;animation:in .6s ease forwards}}
  .m{{font:400 12px 'Segoe UI',Ubuntu,sans-serif;fill:#9aa5ce}}
  @keyframes in{{from{{opacity:0;transform:translateX(-6px)}}to{{opacity:1;transform:none}}}}
  @keyframes glow{{0%,100%{{stop-opacity:.25}}50%{{stop-opacity:.9}}}}
  .g{{animation:glow 4s ease-in-out infinite}}
</style>
<defs>
  <linearGradient id="b" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#7aa2f7" class="g"/>
    <stop offset="1" stop-color="#bb9af7" stop-opacity=".25"/>
  </linearGradient>
</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="#1a1b27" stroke="url(#b)"/>
<g transform="translate(24 38)">
  <path fill="#7aa2f7" transform="translate(0 -13) scale(.95)" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/>
  <text x="24" class="t">{name}</text>
</g>
{desc}
<g transform="translate(24 {H - 20})" class="m">
  <circle cx="5" cy="-4" r="5" fill="{color}"/>
  <text x="16">{escape(lang)}</text>
  {f'<text x="{40 + len(lang) * 7}">★ {stars}</text>' if stars else ''}
</g>
</svg>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for repo in REPOS:
        with open(f"{OUT}/{repo}.svg", "w") as f:
            f.write(card(fetch(repo)))
        print("wrote", repo)


if __name__ == "__main__":
    main()
