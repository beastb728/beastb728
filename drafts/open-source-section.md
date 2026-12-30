<!--
DRAFT: open-source section for the profile README. Not live.
To bring it back:
  1. Paste everything below this comment into README.md, just above "## 🛠️ Tech I build with".
  2. Re-add this step to .github/workflows/profile-graphics.yml, before "Stats cards":
       - name: Open-source PRs
         run: python3 scripts/oss.py
         env:
           GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
  3. Run `python3 scripts/oss.py` once, or let the nightly Action fill it.
scripts/oss.py stays in the beastb728 repo; it lists PRs to other repos
(merged + in review, biggest projects first) between the OSS markers.
-->
## 🌍 Open source

Fixes and features I've sent upstream. This list updates itself every day.

<!-- OSS:START -->
<p align="center"><img src="https://img.shields.io/badge/merged-2-9ece6a?style=for-the-badge&labelColor=1a1b27" alt="2 merged" /> <img src="https://img.shields.io/badge/in_review-9-e0af68?style=for-the-badge&labelColor=1a1b27" alt="9 in review" /> <img src="https://img.shields.io/badge/projects-8-7aa2f7?style=for-the-badge&labelColor=1a1b27" alt="8 projects" /></p>

<table>
<tr><th>Project</th><th>Pull request</th><th>Status</th></tr>
<tr><td><img src="https://github.com/ggml-org.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/ggml-org/llama.cpp"><b>ggml-org/llama.cpp</b></a></td><td><a href="https://github.com/ggml-org/llama.cpp/pull/35897">#35897</a> convert : convert causal Gemma3TextModel checkpoints as gemma3</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/opencv.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/opencv/opencv"><b>opencv/opencv</b></a></td><td><a href="https://github.com/opencv/opencv/pull/32133">#32133</a> dnn: support alpha and beta of ONNX HammingWindow-29</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/go-gitea.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/go-gitea/gitea"><b>go-gitea/gitea</b></a></td><td><a href="https://github.com/go-gitea/gitea/pull/41344">#41344</a> fix(audit): keep the audit log table inside its settings card</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/uutils.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/uutils/coreutils"><b>uutils/coreutils</b></a></td><td><a href="https://github.com/uutils/coreutils/pull/18093">#18093</a> unlink, link, realpath, dircolors: print bidi characters in file names in err…</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/uutils.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/uutils/coreutils"><b>uutils/coreutils</b></a></td><td><a href="https://github.com/uutils/coreutils/pull/18092">#18092</a> sort, uniq, csplit: print bidi characters in file names in error messages</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/uutils.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/uutils/coreutils"><b>uutils/coreutils</b></a></td><td><a href="https://github.com/uutils/coreutils/pull/17982">#17982</a> mv: report a move by copying as copied and removed, like GNU</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/uutils.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/uutils/coreutils"><b>uutils/coreutils</b></a></td><td><a href="https://github.com/uutils/coreutils/pull/17951">#17951</a> mv: refuse to move a file onto itself through another path</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/micropython.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/micropython/micropython"><b>micropython/micropython</b></a></td><td><a href="https://github.com/micropython/micropython/pull/20234">#20234</a> extmod/asyncio: Don&#x27;t cancel a task twice after wait_for() is cancelled.</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/tox-dev.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/tox-dev/tox"><b>tox-dev/tox</b></a></td><td><a href="https://github.com/tox-dev/tox/pull/4848">#4848</a> 🐛 fix(config): name the missing TOML reference</td><td>🟡 in review</td></tr>
<tr><td><img src="https://github.com/PinchToDebug.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/PinchToDebug/DeskFrame"><b>PinchToDebug/DeskFrame</b></a></td><td><a href="https://github.com/PinchToDebug/DeskFrame/pull/41">#41</a> Fix typo: &#x27;Change stlye&#x27; to &#x27;Change Style&#x27; in frame setti…</td><td>🟣 merged</td></tr>
<tr><td><img src="https://github.com/laurigates.png?size=40" width="20" height="20" alt="" /> <a href="https://github.com/laurigates/kicad-mcp"><b>laurigates/kicad-mcp</b></a></td><td><a href="https://github.com/laurigates/kicad-mcp/pull/26">#26</a> docs: Add Google-style docstrings to analysis_tools.py</td><td>🟣 merged</td></tr>
</table>
<!-- OSS:END -->

