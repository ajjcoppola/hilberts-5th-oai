#!/usr/bin/env python3
"""Assemble the self-contained hilberts-5th-oai v1.0-free-hs-launch release bundle.

Mirrors the exact structural form of TopoSpine's v0.1-horn-springboard release
while carrying 100% Hilbert-Smith content:
  1. Upfront Open-Source GitHub & Three-Bucket Honesty framing.
  2. Clean two-part separation:
       - PART I:  Releasing Today (Pillar 1 free-hs + Blog + Docs + Whiteboards + Seminars/Manim)
       - PART II: Following Next (Pillar 2 Audits Spotlight + 2027 Essay/YouTube Series + Frontiers)
  3. Every clickable link on index.html opens a rendered HTML page inside the release
     directory (including 9 uniform 30-second collateral summaries + combined Roll-Up
     Summary Index, embedded PDF & MP4 viewers, whiteboard gallery, social kit,
     release notes, and SHA-256 verification manifest), plus a local HTTP `serve.py`.

Author: Alan J. Coppola (with AI assistance via Grok Build).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import re
import shutil
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RELEASE_TAG = "v1.0-free-hs-launch"
RELEASE_DIR = ROOT / "releases" / RELEASE_TAG
GITHUB_URL = "https://github.com/ajjcoppola/hilberts-5th-oai"
GITHUB_ISSUES = f"{GITHUB_URL}/issues"
GITHUB_PAGES_URL = "https://ajjcoppola.github.io/hilberts-5th-oai/"


def md_to_html(md_text: str) -> str:
    """Lightweight Markdown -> HTML converter preserving KaTeX math, tables, code blocks, and lists."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    in_ul = False
    in_ol = False
    in_table = False
    code_buf: list[str] = []
    table_rows: list[list[str]] = []

    def inline_fmt(s: str) -> str:
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        return s

    def flush_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table() -> None:
        nonlocal in_table, table_rows
        if not in_table:
            return
        out.append("<table>")
        for idx, row in enumerate(table_rows):
            if idx == 1 and all(re.fullmatch(r"[:\-\s]+", c) for c in row):
                continue
            tag = "th" if idx == 0 else "td"
            cells = "".join(f"<{tag}>{inline_fmt(c.strip())}</{tag}>" for c in row)
            out.append(f"<tr>{cells}</tr>")
        out.append("</table>")
        table_rows = []
        in_table = False

    for line in lines:
        if line.strip().startswith("```"):
            flush_lists()
            flush_table()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                in_code = False
            continue
        if in_code:
            code_buf.append(line)
            continue

        if line.strip().startswith("|") and line.strip().endswith("|"):
            flush_lists()
            in_table = True
            table_rows.append([c for c in line.strip().strip("|").split("|")])
            continue
        else:
            flush_table()

        stripped = line.strip()
        if not stripped:
            flush_lists()
            continue
        if stripped == "---":
            flush_lists()
            out.append("<hr/>")
            continue
        if stripped.startswith("# "):
            flush_lists()
            out.append(f"<h1>{inline_fmt(stripped[2:])}</h1>")
        elif stripped.startswith("## "):
            flush_lists()
            out.append(f"<h2>{inline_fmt(stripped[3:])}</h2>")
        elif stripped.startswith("### "):
            flush_lists()
            out.append(f"<h3>{inline_fmt(stripped[4:])}</h3>")
        elif stripped.startswith("> "):
            flush_lists()
            out.append(f"<blockquote>{inline_fmt(stripped[2:])}</blockquote>")
        elif stripped.startswith("- ") or stripped.startswith("* "):
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_fmt(stripped[2:])}</li>")
        elif re.match(r"^\d+\.\s+", stripped):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{inline_fmt(re.sub(r'^\d+\.\s+', '', stripped))}</li>")
        else:
            flush_lists()
            out.append(f"<p>{inline_fmt(stripped)}</p>")

    flush_lists()
    flush_table()
    return "\n".join(out)


CSS = """
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #102A43; background: #F8FAFC; margin: 0; line-height: 1.65; }
header { background: linear-gradient(135deg, #0B192C 0%, #102A43 100%); color: #fff; padding: 2.2rem 1.5rem; border-bottom: 4px solid #0E7C7B; }
header .wrap { max-width: 1080px; margin: 0 auto; }
header h1 { margin: 0 0 0.4rem 0; font-size: 1.9rem; }
header p { margin: 0; color: #CBD5E1; font-size: 1.02rem; }
main { max-width: 1080px; margin: 2rem auto; padding: 0 1.5rem 3rem 1.5rem; }
.card-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.15rem; margin: 1.2rem 0 2rem 0; }
.card { background: #fff; border: 1px solid #E2E8F0; border-radius: 12px; padding: 1.15rem 1.25rem; box-shadow: 0 2px 8px rgba(16,42,67,0.05); }
.card h3 { margin: 0 0 0.4rem 0; font-size: 1.08rem; color: #102A43; }
.card p { margin: 0.3rem 0 0.7rem 0; font-size: 0.92rem; color: #334E68; }
.tag { display: inline-block; font-size: 0.75rem; font-weight: 700; padding: 0.15rem 0.5rem; border-radius: 999px; background: #E6FFFA; color: #0E7C7B; margin-bottom: 0.45rem; }
.tag.deferred { background: #FEF3C7; color: #B45309; }
.btn { display: inline-block; font-size: 0.85rem; font-weight: 600; color: #fff; background: #0E7C7B; padding: 0.36rem 0.72rem; border-radius: 7px; text-decoration: none; margin: 0.2rem 0.3rem 0.2rem 0; }
.btn.sec { background: #102A43; }
.btn.amber { background: #D97706; }
.btn.gh { background: #24292F; border: 1px solid #64748B; }
.btn.gh:hover { background: #334155; }
.btn:hover { filter: brightness(1.08); }
article { background: #fff; border: 1px solid #E2E8F0; border-radius: 12px; padding: 2rem 2.2rem; box-shadow: 0 2px 10px rgba(16,42,67,0.05); }
img.hero { width: 100%; border-radius: 10px; border: 1px solid #CBD5E1; margin: 1rem 0; }
video { width: 100%; border-radius: 10px; border: 1px solid #1E293B; background: #0B192C; margin: 0.8rem 0; }
table { width: 100%; border-collapse: collapse; margin: 1.1rem 0; font-size: 0.92rem; }
th, td { border: 1px solid #CBD5E1; padding: 0.5rem 0.65rem; text-align: left; }
th { background: #102A43; color: #fff; }
tr:nth-child(even) { background: #F8FAFC; }
pre { background: #0F172A; color: #E2E8F0; padding: 1rem; border-radius: 8px; overflow-x: auto; font-size: 0.88rem; }
code { background: #EEF2F6; color: #0F172A; padding: 0.1rem 0.32rem; border-radius: 4px; font-size: 0.88em; }
pre code { background: transparent; color: inherit; padding: 0; }
blockquote { border-left: 4px solid #0E7C7B; background: #F0FDFA; margin: 1rem 0; padding: 0.65rem 1rem; color: #134E4A; border-radius: 0 8px 8px 0; }
nav.top { margin-bottom: 1.2rem; font-size: 0.92rem; display: flex; flex-wrap: wrap; gap: 0.85rem; }
nav.top a { color: #0E7C7B; font-weight: 600; text-decoration: none; }
.banner { background: #0e7c7b; color: #fff; padding: .35rem .8rem; border-radius: 999px; font-size: .82rem; font-weight: 700; display: inline-block; margin-bottom: .6rem; }
.banner.oss { background: #1E293B; border: 1px solid #38BDF8; color: #E0F2FE; margin-left: .45rem; }
.hero-actions { margin-top: 1rem; display: flex; flex-wrap: wrap; gap: .55rem; align-items: center; }
.callout-oss { background: linear-gradient(135deg, #F0FDFA 0%, #EFF6FF 100%); border: 2px solid #0E7C7B; border-radius: 12px; padding: 1.25rem 1.4rem; margin: 0 0 1.8rem 0; }
.callout-oss h2 { margin: 0 0 .45rem 0; font-size: 1.22rem; color: #0F172A; }
.callout-oss p { margin: .35rem 0; color: #1E293B; font-size: .95rem; }
.section-pill { display: inline-block; font-size: .78rem; font-weight: 800; letter-spacing: .04em; text-transform: uppercase; padding: .22rem .7rem; border-radius: 999px; margin-bottom: .35rem; }
.pill-today { background: #DCFCE7; color: #166534; }
.pill-future { background: #FEF3C7; color: #92400E; }
.part-head { border-bottom: 2px solid #CBD5E1; padding-bottom: .5rem; margin: 2.1rem 0 1.1rem 0; }
.part-head h2 { margin: .15rem 0 .25rem 0; font-size: 1.45rem; color: #0F172A; }
.part-head p { margin: 0; color: #475569; font-size: .95rem; }
.grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.1rem; margin: .9rem 0 1.6rem 0; }
.pdf-frame { width: 100%; height: 78vh; min-height: 620px; border: 1px solid #CBD5E1; border-radius: 10px; background: #fff; }
.wb-thumb { width: 100%; border-radius: 8px; border: 1px solid #CBD5E1; margin: .6rem 0; display: block; }
.wave-card { border-top: 4px solid #D97706; background: #FFFBEB; }
.wave-card h3 { color: #78350F; }
.oss-strip { display: flex; flex-wrap: wrap; gap: .6rem; margin-top: .75rem; }
"""

KATEX = """
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\[',right:'\\\\]',display:true},{left:'$',right:'$',display:false}]});"></script>
"""

ASSET_MAP: list[tuple[str, Path, str]] = [
    # Announcement & Blog
    ("announcement/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md", ROOT / "blog" / "ANNOUNCEMENT_2026_12_REPO_LAUNCH.md", "Public repo launch announcement blog (Markdown)"),
    ("blog/01_why_free_actions_dim6_reveal_the_geometry.md", ROOT / "blog" / "01_why_free_actions_dim6_reveal_the_geometry.md", "Blog Part 1 — Why Free Actions in Dim >= 6 Reveal the Geometry (Markdown)"),
    ("blog/VIDEO_PILOT_EP1_EP7.md", ROOT / "blog" / "VIDEO_PILOT_EP1_EP7.md", "YouTube pilot shot list for Ep 1 & Ep 7 (Markdown)"),
    ("blog/CharacterWheelCollapse.mp4", ROOT / "free-hs" / "seminars" / "animations" / "rendered" / "CharacterWheelCollapse.mp4", "Manim 1080p60 animation — 3-Line Q_i Character Wheel Collapse (MP4)"),
    ("blog/SheetPeelingBalls.mp4", ROOT / "free-hs" / "seminars" / "animations" / "rendered" / "SheetPeelingBalls.mp4", "Manim 1080p60 animation — Ball-by-Ball Sheet-Peeling (MP4)"),
    ("blog/CantorSliceLift.mp4", ROOT / "free-hs" / "seminars" / "animations" / "rendered" / "CantorSliceLift.mp4", "Manim 1080p60 animation — Covering Tower & Cantor Slice Lift (MP4)"),
    # Pillar 1 Papers
    ("paper/FreeHS_Geometric_Reading_ArXiv.pdf", ROOT / "free-hs" / "arxiv" / "main.pdf", "Pillar 1 Primary Preprint — 18 pages, 10 whiteboards (PDF)"),
    ("paper/FreeHS_Comparative_Monograph.pdf", ROOT / "free-hs" / "paper" / "main.pdf", "Pillar 1 Companion Comparative Monograph & 6-Gate Stress Test (PDF)"),
    # Docs & Lean 4 Guides
    ("docs/LEAN4_LEARNING_ROADMAP.md", ROOT / "docs" / "LEAN4_LEARNING_ROADMAP.md", "3-Rung Geometric Topologist's Lean 4 Learning Roadmap (Markdown)"),
    ("docs/lean_spine_README.md", ROOT / "free-hs" / "lean-spine" / "README.md", "GeomFreeHS Zero-Dependency Lean 4 Algebraic Skeleton Guide (Markdown)"),
    ("docs/lean_study_README.md", ROOT / "free-hs" / "lean-study" / "README.md", "Geometric Topologist's Lean 4 Learning Workbook Guide (Markdown)"),
    ("docs/AI_DISCLAIMER.md", ROOT / "docs" / "AI_DISCLAIMER.md", "Authorship & AI Assistance Disclosure (Markdown)"),
    # Seminars
    ("seminar/Seminar1_Paths_and_Covering_Tower.pdf", ROOT / "free-hs" / "seminars" / "seminar1-paths-and-covering-tower" / "seminar1-paths-and-covering-tower.pdf", "Seminar 1 — Five Paths & Covering Towers (1920x1080 PDF)"),
    ("seminar/Seminar4_Dual_Limits_Qi_Fourier_and_Gates.pdf", ROOT / "free-hs" / "seminars" / "seminar4-dual-limits-qi-fourier-and-gates" / "seminar4-dual-limits-qi-fourier-and-gates.pdf", "Seminar 4 — Dual Limits, 3-Line Q_i-Fourier & 6 Gates (1920x1080 PDF)"),
    ("seminar/seminars_README.md", ROOT / "free-hs" / "seminars" / "README.md", "4-Part Seminar & Manim Production Suite Guide (Markdown)"),
    # Whiteboards (1600x900 social-ready JPGs)
    ("whiteboards/wb00_hilberts5th_launch.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb00_hilberts5th_launch.jpg", "WB 00 — Launch Overview & 5 Geometric Moves"),
    ("whiteboards/wb01_roadmap_comparing_paths.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb01_roadmap_comparing_paths.jpg", "WB 01 — Five Paths to Hilbert-Smith (1960-2026)"),
    ("whiteboards/wb02_covering_tower_cantor_slice.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb02_covering_tower_cantor_slice.jpg", "WB 02 — Covering Tower, Cantor Slice & Menger Wall"),
    ("whiteboards/wb05_witt_cobordism_3cylinders.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb05_witt_cobordism_3cylinders.jpg", "WB 05 — Witt Cobordism & 3 Diagonal Cylinders"),
    ("whiteboards/wb07_three_line_qi_fourier_collision.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb07_three_line_qi_fourier_collision.jpg", "WB 07 — 3-Line Q_i-Subcover Fourier Collision (4 nmid 2)"),
    ("whiteboards/wb08_six_gates_and_open_frontier.jpg", ROOT / "blog" / "distribution" / "whiteboards" / "wb08_six_gates_and_open_frontier.jpg", "WB 08 — 6-Gate Counterexample Stress Test & Frontiers"),
    # Social & Substack Distribution Kit
    ("social/substack_launch_article.md", ROOT / "blog" / "distribution" / "substack_launch_article.md", "Substack Launch Article — Unicode + 4 Whiteboard Cues (Markdown)"),
    ("social/medium_launch_article.md", ROOT / "blog" / "distribution" / "medium_launch_article.md", "Medium Cross-Post Edition (Markdown)"),
    ("social/social_posts_launch.md", ROOT / "blog" / "distribution" / "social_posts_launch.md", "First-Target Social Kit — X Thread, LinkedIn & Mathstodon (Markdown)"),
    # Part II Preview (Audits Index)
    ("audits/SHERLOCK_AUDIT_INDEX.md", ROOT / "audits" / "SHERLOCK_AUDIT_INDEX.md", "Part II Preview — Pillar 2 Sherlock Audit Index (Markdown)"),
]

# 9 uniform 30-second collateral summary documents (`*-summary.md`):
# (dst_rel_md, src_path, label, primary_viewer_rel, subtitle)
SUMMARY_MAP: list[tuple[str, Path, str, str, str]] = [
    (
        "announcement/launch_announcement-summary.md",
        ROOT / "docs" / "summaries" / "01_launch_announcement-summary.md",
        "Launch Announcement: Reading the 2026 Hilbert–Smith Proofs Geometrically",
        "announcement/launch_announcement.html",
        "Reorganized 2-pillar repo, Part I Today vs. Part II Next, Three Strict Buckets",
    ),
    (
        "blog/part1_free_dim6_geometry-summary.md",
        ROOT / "docs" / "summaries" / "02_blog_part1-summary.md",
        "Blog Part 1: Why Free Actions in Dimension ≥ 6 Reveal the Geometry",
        "blog/part1_free_dim6_geometry.html",
        "Five geometric moves, CP^2 fixed-point trap, and Interface 7.1 seam",
    ),
    (
        "paper/arxiv_preprint-summary.md",
        ROOT / "docs" / "summaries" / "03_arxiv_preprint-summary.md",
        "Pillar 1 Preprint: Free p-Adic Manifold Exclusion (18 pp, 10 Figures)",
        "paper/arxiv_preprint.html",
        "Primary expository manuscript conditional on Interface 7.1 (GeomPoincareTailSpec)",
    ),
    (
        "paper/comparative_monograph-summary.md",
        ROOT / "docs" / "summaries" / "04_comparative_monograph-summary.md",
        "Companion Monograph: 5 Paths & 6-Gate Counterexample Stress Test",
        "paper/comparative_monograph.html",
        "Head-to-head comparison with Yang, Pardon, OpenAI & Dabrowski + 6 adversarial gates",
    ),
    (
        "docs/lean4_and_docs-summary.md",
        ROOT / "docs" / "summaries" / "05_lean4_and_docs-summary.md",
        "Docs & Lean 4 Stack: 3-Rung Roadmap, lean-spine (0 sorry) & Workbook",
        "docs/lean4_roadmap.html",
        "2-second zero-dependency Lean 4 algebraic skeleton, hands-on workbook & 3 Python checks",
    ),
    (
        "seminar/seminars_suite-summary.md",
        ROOT / "docs" / "summaries" / "06_seminars_suite-summary.md",
        "4-Part Live & YouTube Seminar Suite (Reveal.js, PDFs & Scripts)",
        "seminar/seminar1.html",
        "Four 50-minute decks covering paths, lens pullback, 3 cylinders, and 3-line Fourier",
    ),
    (
        "whiteboards/whiteboards-pack-summary.md",
        ROOT / "docs" / "summaries" / "07_whiteboards_pack-summary.md",
        "Studio Whiteboard Gallery (WB 00, 01, 02, 05, 07, 08)",
        "whiteboards/gallery.html",
        "Six programmatic 16:9 whiteboards ready for Substack, talks, X, and LinkedIn",
    ),
    (
        "blog/video_and_manim-summary.md",
        ROOT / "docs" / "summaries" / "08_video_and_manim-summary.md",
        "YouTube Pilot (Ep 1 & Ep 7) + 6 Broadcast 1080p60 Manim Clips",
        "blog/video_character_wheel.html",
        "Shot-by-shot pilot plans + rendered Manim animations with zero AI-diffusion equations",
    ),
    (
        "audits/pillar2_audits_preview-summary.md",
        ROOT / "docs" / "summaries" / "09_pillar2_audits_preview-summary.md",
        "Coming Next (Part II / Wave 1): Pillar 2 Audits of OpenAI & Dabrowski 2026",
        "audits/audit_index_preview.html",
        "Reverse-verification ledgers + 49-pp tail_signatures_expanded.pdf Interface 7.1 map",
    ),
]


def _rewrite_links_for_release(body_html: str, depth: int = 1) -> str:
    """Rewrite relative repo links to GitHub URLs or local release pages so zero links break."""
    prefix = "../" * depth
    local_map = {
        'href="../free-hs/arxiv/main.pdf"': f'href="{prefix}paper/arxiv_preprint.html"',
        'href="../free-hs/paper/main.pdf"': f'href="{prefix}paper/comparative_monograph.html"',
        'href="../paper/main.pdf"': f'href="{prefix}paper/comparative_monograph.html"',
        'href="../../docs/LEAN4_LEARNING_ROADMAP.md"': f'href="{prefix}docs/lean4_roadmap.html"',
        'href="LeanStudy/Exercises.lean"': f'href="{GITHUB_URL}/blob/main/free-hs/lean-study/LeanStudy/Exercises.lean"',
        'href="LeanStudy/Solutions.lean"': f'href="{GITHUB_URL}/blob/main/free-hs/lean-study/LeanStudy/Solutions.lean"',
        'href="../audits/SHERLOCK_AUDIT_INDEX.md"': f'href="{prefix}audits/audit_index_preview.html"',
        'href="../docs/LEAN4_LEARNING_ROADMAP.md"': f'href="{prefix}docs/lean4_roadmap.html"',
        'href="../docs/AI_DISCLAIMER.md"': f'href="{prefix}docs/ai_disclaimer.html"',
        'href="../free-hs/lean-spine/"': f'href="{GITHUB_URL}/tree/main/free-hs/lean-spine"',
        'href="../free-hs/lean-study/README.md"': f'href="{prefix}docs/lean_study_readme.html"',
        'href="../lean-mathlib/U1Nowhere1LC.lean"': f'href="{GITHUB_URL}/blob/main/free-hs/lean-mathlib/U1Nowhere1LC.lean"',
        'href="../audits/dabrowski-2026-10/tail_signatures_expanded.pdf"': f'href="{GITHUB_URL}/blob/main/audits/dabrowski-2026-10/tail_signatures_expanded.pdf"',
        'href="../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md"': f'href="{GITHUB_URL}/blob/main/audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md"',
        'href="../../audits/dabrowski-2026-10/tail_signatures_expanded.pdf"': f'href="{GITHUB_URL}/blob/main/audits/dabrowski-2026-10/tail_signatures_expanded.pdf"',
        'href="../../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md"': f'href="{GITHUB_URL}/blob/main/audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md"',
        'href="../../blog/VIDEO_PILOT_EP1_EP7.md"': f'href="{prefix}blog/video_pilot.html"',
        'href="./"': f'href="{GITHUB_URL}/tree/main/free-hs/seminars"',
        'href="figures/"': f'href="{prefix}whiteboards/gallery.html"',
        'href="animations/README.md"': f'href="{GITHUB_URL}/blob/main/free-hs/seminars/animations/README.md"',
        'href="AI_VIDEO_PRODUCTION_GUIDE.md"': f'href="{GITHUB_URL}/blob/main/free-hs/seminars/AI_VIDEO_PRODUCTION_GUIDE.md"',
        'href="animations/rendered/CharacterWheelCollapse.mp4"': f'href="{prefix}blog/video_character_wheel.html"',
        'href="animations/rendered/SheetPeelingBalls.mp4"': f'href="{prefix}blog/video_sheet_peeling.html"',
        'href="animations/rendered/CantorSliceLift.mp4"': f'href="{prefix}blog/CantorSliceLift.mp4"',
        'href="animations/rendered/CosetBumpToWheel.mp4"': f'href="{GITHUB_URL}/blob/main/free-hs/seminars/animations/rendered/CosetBumpToWheel.mp4"',
        'href="animations/rendered/ThreeCylinderIota.mp4"': f'href="{GITHUB_URL}/blob/main/free-hs/seminars/animations/rendered/ThreeCylinderIota.mp4"',
        'href="animations/rendered/MicroscopeGateI0.mp4"': f'href="{GITHUB_URL}/blob/main/free-hs/seminars/animations/rendered/MicroscopeGateI0.mp4"',
        'href="seminar1-paths-and-covering-tower/seminar1-paths-and-covering-tower.pdf"': f'href="{prefix}seminar/seminar1.html"',
        'href="seminar4-dual-limits-qi-fourier-and-gates/seminar4-dual-limits-qi-fourier-and-gates.pdf"': f'href="{prefix}seminar/seminar4.html"',
    }
    for old, new in local_map.items():
        body_html = body_html.replace(old, new)

    # Convert any remaining relative links to GitHub repo paths so zero broken links exist
    def fallback_rel(match: re.Match[str]) -> str:
        href = match.group(1)
        if href.startswith(("http://", "https://", "mailto:", "#", "../")):
            return match.group(0)
        if href.endswith(".html") or href.endswith(".md") or href.endswith(".pdf") or href.endswith(".mp4") or href.endswith(".jpg") or href.endswith(".png"):
            # Map remaining audits/ or seminar/ links cleanly to GitHub main
            if href.startswith(("openai-2026-09/", "dabrowski-2026-10/")):
                return f'href="{GITHUB_URL}/blob/main/audits/{href}"'
            if href.startswith(("seminar1-", "seminar2-", "seminar3-", "seminar4-")):
                return f'href="{GITHUB_URL}/blob/main/free-hs/seminars/{href}"'
        return match.group(0)

    body_html = re.sub(r'href="([^"]+)"', fallback_rel, body_html)

    # Rewrite remaining `../` links that point outside the release folder to GitHub main
    def fallback_parent(match: re.Match[str]) -> str:
        href = match.group(1)
        if href.startswith("../"):
            tail = href.lstrip("./")
            if tail.startswith(("paper/", "blog/", "docs/", "seminar/", "whiteboards/", "social/", "audits/", "announcement/", "index.html", "rollup_summary.html")):
                return match.group(0)
            return f'href="{GITHUB_URL}/blob/main/{tail}"'
        return match.group(0)

    body_html = re.sub(r'href="([^"]+)"', fallback_parent, body_html)

    return re.sub(
        r'<a href="(https?://[^"]+)">',
        r'<a href="\1" target="_blank" rel="noopener">',
        body_html,
    )


def _top_nav(home_href: str, extra_links: list[tuple[str, str]] | None = None) -> str:
    items = [f'<a href="{home_href}">&larr; Back to Launch Summary Portal ({RELEASE_TAG})</a>']
    for label, href in (extra_links or []):
        attrs = ' target="_blank" rel="noopener"' if href.startswith(("http://", "https://")) else ""
        items.append(f'<a href="{href}"{attrs}>{html.escape(label)}</a>')
    items.append(f'<a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub Repo &nearr;</a>')
    return '<nav class="top">' + " ".join(items) + "</nav>"


def render_standalone_blog(
    *,
    md_path: Path,
    out_html: Path,
    title: str,
    subtitle: str,
    hero_rel: str,
    video_rel: str,
    video_title: str,
    raw_md_rel: str,
    extra_nav: list[tuple[str, str]],
) -> None:
    body_html = _rewrite_links_for_release(md_to_html(md_path.read_text()), depth=1)
    media_block = (
        f'<img class="hero" src="{hero_rel}" alt="{html.escape(title)}"/>'
        f'<h3>{html.escape(video_title)}</h3>'
        f'<video controls preload="metadata" src="{video_rel}"></video>'
    )
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style>{KATEX}</head>
<body>
<header><div class="wrap">
  <span class="banner">OPEN SOURCE ON GITHUB · {RELEASE_TAG}</span>
  <h1>{html.escape(title)}</h1>
  <p>{html.escape(subtitle)}</p>
</div></header>
<main>
{_top_nav("../index.html", extra_nav + [("Download Raw Markdown", raw_md_rel)])}
<article>{media_block}{body_html}</article>
</main></body></html>"""
    out_html.write_text(page)


def render_markdown_doc(
    *,
    md_path: Path,
    out_html: Path,
    title: str,
    subtitle: str,
    home_href: str,
    raw_md_rel: str,
    depth: int = 1,
    extra_nav: list[tuple[str, str]] | None = None,
) -> None:
    body_html = _rewrite_links_for_release(md_to_html(md_path.read_text()), depth=depth)
    nav_links = list(extra_nav or []) + [("Download Raw Markdown", raw_md_rel)]
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style>{KATEX}</head>
<body>
<header><div class="wrap">
  <span class="banner">{RELEASE_TAG}</span>
  <h1>{html.escape(title)}</h1>
  <p>{html.escape(subtitle)}</p>
</div></header>
<main>
{_top_nav(home_href, nav_links)}
<article>{body_html}</article>
</main></body></html>"""
    out_html.write_text(page)


def render_pdf_viewer(
    *,
    out_html: Path,
    title: str,
    subtitle: str,
    pdf_rel: str,
    home_href: str,
    summary_href: str,
    summary_bullets: list[str],
    github_pdf_url: str,
) -> None:
    bullets = "".join(f"<li>{b}</li>" for b in summary_bullets)
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style></head>
<body>
<header><div class="wrap">
  <span class="banner">PDF DOCUMENT · {RELEASE_TAG}</span>
  <h1>{html.escape(title)}</h1>
  <p>{html.escape(subtitle)}</p>
</div></header>
<main>
{_top_nav(home_href, [("30-Second Summary", summary_href), ("Open / Download PDF Directly", pdf_rel), ("View on GitHub", github_pdf_url)])}
<div class="card" style="margin-bottom:1rem">
  <ul>{bullets}</ul>
  <a class="btn" href="{pdf_rel}" target="_blank" rel="noopener">Open Raw PDF in New Tab</a>
  <a class="btn sec" href="{pdf_rel}" download>Download PDF</a>
  <a class="btn amber" href="{summary_href}">Read 30-Second Summary</a>
  <a class="btn gh" href="{github_pdf_url}" target="_blank" rel="noopener">Source on GitHub &nearr;</a>
</div>
<iframe class="pdf-frame" src="{pdf_rel}" title="{html.escape(title)}">
  <p>Your browser does not embed PDFs inline. <a href="{pdf_rel}">Click here to open or download the PDF.</a></p>
</iframe>
</main></body></html>"""
    out_html.write_text(page)


def render_video_viewer(
    *,
    out_html: Path,
    title: str,
    subtitle: str,
    video_rel: str,
    poster_rel: str,
    blog_rel: str,
    pilot_rel: str,
    home_href: str,
) -> None:
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style></head>
<body>
<header><div class="wrap">
  <span class="banner">MANIM 1080p60 VIDEO · {RELEASE_TAG}</span>
  <h1>{html.escape(title)}</h1>
  <p>{html.escape(subtitle)}</p>
</div></header>
<main>
{_top_nav(home_href, [("Read Blog Part 1", blog_rel), ("YouTube Pilot Shot List", pilot_rel), ("Download MP4", video_rel)])}
<article>
  <video controls preload="metadata" poster="{poster_rel}" src="{video_rel}"></video>
  <p><a class="btn" href="{blog_rel}">Read Companion Blog</a>
     <a class="btn sec" href="{pilot_rel}">Read YouTube Pilot Plan</a>
     <a class="btn amber" href="{video_rel}" download>Download 1080p60 MP4</a></p>
</article>
</main></body></html>"""
    out_html.write_text(page)


def render_whiteboard_gallery(out_html: Path) -> None:
    boards = [
        ("wb00_hilberts5th_launch.jpg", "WB 00 — Launch Overview & 5 Geometric Moves (Hero)", "Complete launch map: 5 geometric moves for free N >= 6, Part I Today vs. Part II Following Next, and the Three-Bucket Honesty Boundary."),
        ("wb01_roadmap_comparing_paths.jpg", "WB 01 — Five Paths to Hilbert–Smith (1960–2026)", "Side-by-side comparison of Pardon (3D), OpenAI (Sept 2026), Dabrowski (Oct 2026), Scoped Spine Beta, and our Depth-5 geometric reading."),
        ("wb02_covering_tower_cantor_slice.jpg", "WB 02 — Covering Tower, Cantor Slice & Menger Wall", "Why Yang's dim N+2 theorem forces nowhere 1-LC, and why the Menger compactum mu^N proves local Poincare duality is essential."),
        ("wb05_witt_cobordism_3cylinders.jpg", "WB 05 — Witt Theory in 3 Sentences & 3 Diagonal Cylinders", "5-manifold cobordism view of Witt groups, reflection J = 2E - 1, and the explicit 4x2 free-module Lagrangian iota giving sigma = +2."),
        ("wb07_three_line_qi_fourier_collision.jpg", "WB 07 — 3-Line Q_i-Subcover Fourier Collision (4 nmid 2)", "Character-wheel collapse (C_9 -> C_3 and C_8 -> C_2) proving p^k | sigma_i without cyclotomic polynomials and exposing the p=2 parity fix."),
        ("wb08_six_gates_and_open_frontier.jpg", "WB 08 — Six Adversarial Counterexample Gates & Open Frontiers", "Stress-testing every step against Menger mu^N, Euler chi, Yang torsion, CP^2 fixed points, cut-first smearing, and p=2 parity."),
    ]
    cards = []
    for fname, title, desc in boards:
        cards.append(
            f'<div class="card"><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p>'
            f'<a href="{fname}" target="_blank" rel="noopener"><img class="hero" src="{fname}" alt="{html.escape(title)}"/></a>'
            f'<a class="btn" href="{fname}" target="_blank" rel="noopener">Open Full Resolution</a> '
            f'<a class="btn sec" href="{fname}" download>Download JPG</a></div>'
        )
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Studio Whiteboard Gallery — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style></head>
<body>
<header><div class="wrap">
  <span class="banner">WHITEBOARD GALLERY · {RELEASE_TAG}</span>
  <h1>Studio Whiteboards (16:9 High-Res, Zero AI-Diffusion Text)</h1>
  <p>Programmatically rendered via Matplotlib/STIX. Click any board to open or download for Substack, Medium, X, LinkedIn, or seminar slides.</p>
</div></header>
<main>
{_top_nav("../index.html", [("Whiteboards Summary", "whiteboards-pack-summary.html"), ("Substack & Social Kit", "../social/distribution_kit.html")])}
<div class="grid2">{"".join(cards)}</div>
</main></body></html>"""
    out_html.write_text(page)


def render_checksums_html(sums_path: Path, out_html: Path) -> None:
    content = html.escape(sums_path.read_text())
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SHA-256 Checksums — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style></head>
<body>
<header><div class="wrap">
  <span class="banner">VERIFICATION · {RELEASE_TAG}</span>
  <h1>SHA-256 Release Verification Manifest</h1>
  <p>Verify locally with: <code>shasum -a 256 -c SHA256SUMS.txt</code></p>
</div></header>
<main>
{_top_nav("index.html", [("Release Notes", "release_notes.html"), ("Download Raw SHA256SUMS.txt", "SHA256SUMS.txt")])}
<article><pre><code>{content}</code></pre></article>
</main></body></html>"""
    out_html.write_text(page)


def write_serve_script(out_path: Path) -> None:
    out_path.write_text(
        f"""#!/usr/bin/env python3
\"\"\"Serve the hilberts-5th-oai {RELEASE_TAG} bundle over local HTTP so every link, PDF, and MP4 works cleanly.\"\"\"
import http.server
import os
import socketserver
import sys
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
os.chdir(Path(__file__).resolve().parent)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {{
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/plain; charset=utf-8",
        ".pdf": "application/pdf",
        ".mp4": "video/mp4",
    }}

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), QuietHandler) as httpd:
    print(f"Serving hilberts-5th-oai {RELEASE_TAG} at http://127.0.0.1:{{PORT}}/", flush=True)
    httpd.serve_forever()
"""
    )


def write_release_notes(out_path: Path) -> None:
    rows = "\n".join(f"| `{rel}` | {desc} |" for rel, _, desc in ASSET_MAP)
    text = f"""# Hilbert–Smith Free-HS Launch Release — `{RELEASE_TAG}` (Open Source on GitHub)

**Open-Source Repository:** [{GITHUB_URL}]({GITHUB_URL})  
**Static HTML Summary Portal:** [{GITHUB_PAGES_URL}]({GITHUB_PAGES_URL})  
**Release Date:** December 2026  
**Author:** Alan J. Coppola (`ajjcoppola@gmail.com`; Ph.D., SUNY Binghamton, 1980) — with AI drafting, whiteboard-code, numerical-check, and Lean 4 skeleton assistance disclosed in [`docs/AI_DISCLAIMER.md`](docs/AI_DISCLAIMER.md).

---

## Viewing Locally (So Every Link, PDF & Video Works)

```bash
python3 releases/{RELEASE_TAG}/serve.py
# Then open: http://127.0.0.1:8766/
```

---

## Part I — What We Are Releasing Today (`{RELEASE_TAG}`)

1. **Launch Announcement Blog & Whiteboards** (`announcement/launch_announcement.html`, `whiteboards/gallery.html`) — Reorganized two-pillar repo overview, why free $N \\ge 6$ reveals the geometry, Three-Bucket Honesty Boundary, and 2027 series roadmap.
2. **Pillar 1 Preprint & Companion Monograph** (`paper/arxiv_preprint.html`, `paper/comparative_monograph.html`) — 18-page formal expository preprint (10 programmatic whiteboards, conditional on Classical Controlled-Surgery Interface 7.1 `GeomPoincareTailSpec`) + 5-path comparative monograph & 6-gate counterexample suite.
3. **Docs & Lean 4 Verification Stack** (`docs/lean4_roadmap.html`, `docs/lean_spine_readme.html`, `docs/lean_study_readme.html`) — Zero-dependency Lean 4.16.0 algebraic skeleton (`0 sorry`, ~2s build), 3-rung Lean 4 learning workbook, and 3 standalone Python checks.
4. **Blog Part 1, Seminars & Manim Pilot** (`blog/part1_free_dim6_geometry.html`, `seminar/seminar1.html`, `seminar/seminar4.html`, `blog/video_character_wheel.html`) — Accessible walkthrough, 4-part seminar decks, YouTube pilot shot list, and broadcast 1080p60 Manim clips.
5. **Substack, Medium & First-Target Social Kit** (`social/substack_launch_article.html`, `social/distribution_kit.html`) — Copy-paste Substack essay with 4 whiteboard embed cues, Medium cross-post, X thread, LinkedIn post, and Mathstodon/Bluesky note.

---

## Part II — What Follows Next

| Next Wave | Target Window | Focus | How Readers Can Plug In |
|---|---|---|---|
| **Wave 1 (Next Drop)** | Next release | **Pillar 2 Audits Spotlight** — Independent reverse-verification ledgers of OpenAI (Sept. 2026) and Alex Dabrowski (Oct. 2026 + 49-pp `tail_signatures_expanded.pdf` Interface 7.1 addendum) | Audit reviewers, readers of OpenAI/Dabrowski 2026 (`audits/` is already open on GitHub) |
| **Wave 2** | Q1–Q2 2027 | **Substack/Medium Parts 2–6 + YouTube Episodes 1–8 + Zenodo DOI / arXiv `math.GT`** | Geometric topologists, students, seminar hosts, math-video collaborators |
| **Wave 3** | 2027 | **Open Frontiers O1 & O2** — Direct geometric cobordism replacement for Interface 7.1 (`GeomPoincareTailSpec`) and Mathlib formalization beyond free actions | Controlled-surgery & Lean 4 / Mathlib contributors |

---

## Reproduce Locally (~10 Seconds)

```bash
git clone {GITHUB_URL}.git
cd hilberts-5th-oai

# 1. Build the zero-dependency Lean 4 algebraic verification skeleton (~2s, 0 sorry)
(cd free-hs/lean-spine && lake build)

# 2. Build the Lean 4 learning workbook solutions (~2s, 0 sorry)
(cd free-hs/lean-study && lake build)

# 3. Run all 3 standalone Python verification scripts
(cd free-hs/checks && python3 verify_transfer.py && python3 verify_witt_geometry.py && python3 verify_subcover_avg.py)

# 4. Verify SHA-256 checksums for this release bundle
(cd releases/{RELEASE_TAG} && shasum -a 256 -c SHA256SUMS.txt)
```

---

## Artifact Manifest

| Path | Description |
|---|---|
{rows}
"""
    out_path.write_text(text)


def write_landing_html(out_path: Path) -> None:
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hilbert–Smith Conjecture (2026): Free-Action Geometric Reading — {RELEASE_TAG}</title>
<style>{CSS}</style></head>
<body>
<header><div class="wrap">
  <span class="banner">RELEASE {RELEASE_TAG} · PILLAR 1 + BLOG + DOCS</span>
  <span class="banner oss">OPEN SOURCE ON GITHUB · STATIC SUMMARY PORTAL</span>
  <h1>Reading Hilbert–Smith as a geometric topologist</h1>
  <p>I came back to my PhD problem at Binghamton when I read about the two 2026 arguments. Can we start with a ball and its covering sheets and see what the algebra is telling us? We’re looking for geometric realizations, beginning with free actions in dimensions six and higher.</p>
  <div class="hero-actions">
    <a class="btn gh" href="{GITHUB_URL}" target="_blank" rel="noopener">Open GitHub Repository (ajjcoppola/hilberts-5th-oai) &nearr;</a>
    <a class="btn" href="announcement/launch_announcement.html">Read Launch Announcement Blog</a>
    <a class="btn sec" href="rollup_summary.html">Roll-Up Summary Index (All 9 Summaries)</a>
    <a class="btn amber" href="#following-next">Jump to Following Next (Pillar 2 Audits &amp; 2027) &darr;</a>
  </div>
</div></header>

<main>
  <section class="callout-oss">
    <h2>An Open Geometric Reading — Built for Human Understanding &amp; Radical Candor</h2>
    <p><strong>Everything is developed in the open on GitHub:</strong> <a href="{GITHUB_URL}" target="_blank" rel="noopener"><code>{GITHUB_URL}</code></a>. Every page separates our work into <strong>three strict buckets</strong>: (1) algebraic lemmas machine-checked in our 2-second Lean 4 skeleton (<code>free-hs/lean-spine/</code>, <code>0 sorry</code>) — covering-tower / Yang-patch schema, filtration / Q<sub>i</sub>-Fourier, 3-cylinder Lagrangian, finite-stage collision — <em>not</em> Haar / Fourier–Haar pullback maps; (2) one explicitly isolated classical controlled-surgery dependency, <strong>Interface 7.1 (<code>GeomPoincareTailSpec</code>)</strong>, not formalized in <code>lean-spine/</code> and cross-mapped to Ranicki / Carlsson–Pedersen / Dabrowski; and (3) Open Frontiers O1–O2.</p>
    <p><strong>Author:</strong> Alan J. Coppola (Ph.D., SUNY Binghamton, 1980), with AI tools inside Cursor / Grok Build assisting with exposition, programmatic whiteboards, Python checks, and Lean skeleton verification under his direction (<a href="docs/ai_disclaimer.html">AI Disclosure</a>).</p>
    <div class="oss-strip">
      <a class="btn gh" href="{GITHUB_URL}" target="_blank" rel="noopener">Browse Code on GitHub &nearr;</a>
      <a class="btn" href="{GITHUB_ISSUES}" target="_blank" rel="noopener">Open an Issue / Critique Interface 7.1 &nearr;</a>
      <a class="btn sec" href="mailto:ajjcoppola@gmail.com?subject=Hilbert-Smith%20Free-HS%20Feedback">Email Alan (ajjcoppola@gmail.com)</a>
    </div>
  </section>

  <!-- ==================== PART I: RELEASING TODAY ==================== -->
  <div class="part-head" id="releasing-today">
    <span class="section-pill pill-today">Part I · Releasing Today ({RELEASE_TAG})</span>
    <h2>Main Thrust: Pillar 1 (Free-HS, N &ge; 6), Blog &amp; Docs</h2>
    <p>Scan any item in 30 seconds via its Summary button, or open the full blog essay, PDF paper, seminar deck, whiteboard, or 1080p60 Manim clip right inside this static portal.</p>
  </div>

  <div class="grid2">
    <div class="card">
      <span class="tag">1. LAUNCH ANNOUNCEMENT · BLOG</span>
      <h3>Reading the 2026 Hilbert–Smith Proofs as a Geometric Topologist</h3>
      <p>The flagship launch essay introducing the newly reorganized two-pillar repo, why free N &ge; 6 clears the fog, our Three-Bucket Honesty section, and the 2027 essay + video roadmap.</p>
      <a href="announcement/launch_announcement.html"><img class="wb-thumb" src="whiteboards/wb00_hilberts5th_launch.jpg" alt="WB 00 Hilbert-Smith Launch Overview"/></a>
      <a class="btn" href="announcement/launch_announcement.html">Read Full Announcement</a>
      <a class="btn sec" href="announcement/launch_announcement-summary.html">30-Sec Summary</a>
      <a class="btn amber" href="social/substack_launch_article.html">Substack Edition</a>
    </div>

    <div class="card">
      <span class="tag">2. TECHNICAL BLOG PART 1 &amp; VIDEO PILOT</span>
      <h3>Why Free Actions in Dimension &ge; 6 Reveal the Geometry</h3>
      <p>Walkthrough of the 5 geometric moves, why linear C<sub>p</sub> on &#8450;P<sup>2</sup> proves freeness is essential in dim 4, plus shot lists and rendered 1080p60 Manim clips.</p>
      <a href="blog/part1_free_dim6_geometry.html"><img class="wb-thumb" src="whiteboards/wb01_roadmap_comparing_paths.jpg" alt="WB 01 Five Paths Comparing Hilbert-Smith"/></a>
      <a class="btn" href="blog/part1_free_dim6_geometry.html">Read Blog Part 1</a>
      <a class="btn sec" href="blog/part1_free_dim6_geometry-summary.html">30-Sec Summary</a>
      <a class="btn amber" href="blog/video_character_wheel.html">Watch 3-Line Fourier Clip</a>
      <a class="btn sec" href="blog/video_pilot.html">YouTube Pilot Plan</a>
    </div>
  </div>

  <div class="card-grid">
    <div class="card">
      <span class="tag">3. PILLAR 1 PREPRINT · 18 PP, 10 WHITEBOARDS</span>
      <h3>A Geometric Reading of the Free p-Adic Manifold Exclusion (N &ge; 6)</h3>
      <p>Primary formal expository preprint: covering tower, 2-mode lens pullback, ball-by-ball sheet-peeling, 3-cylinder 4&times;2 Lagrangian (&sigma; = +2), and 3-line Q<sub>i</sub>-Fourier collision (4 &#8740; 2), explicitly conditional on Interface 7.1.</p>
      <a class="btn" href="paper/arxiv_preprint.html">Read Preprint (PDF Viewer)</a>
      <a class="btn sec" href="paper/arxiv_preprint-summary.html">30-Sec Summary</a>
    </div>

    <div class="card">
      <span class="tag">4. COMPANION MONOGRAPH · 6-GATE STRESS TEST</span>
      <h3>Comparative Exposition &amp; Counterexample Gates</h3>
      <p>Places our geometric reading beside Yang (1960), Pardon (2013), OpenAI (2026), and Dabrowski (2026), testing every move against Menger &mu;<sup>N</sup>, &#8450;P<sup>2</sup> fixed points, and p = 2 parity.</p>
      <a class="btn" href="paper/comparative_monograph.html">Read Monograph (PDF Viewer)</a>
      <a class="btn sec" href="paper/comparative_monograph-summary.html">30-Sec Summary</a>
    </div>

    <div class="card">
      <span class="tag">5. DOCS &amp; LEAN 4 · 0 SORRY (~2s BUILD)</span>
      <h3>3-Rung Lean 4 Roadmap, Algebraic Skeleton &amp; Workbook</h3>
      <p>Six zero-dependency Lean 4.16.0 modules (<code>free-hs/lean-spine/</code>), hands-on <code>lean-study/</code> exercises + solutions, 3 Python numerical checks, and a Rosetta Stone to reading <code>HSFormal/</code>.</p>
      <a class="btn" href="docs/lean4_roadmap.html">3-Rung Lean Roadmap</a>
      <a class="btn sec" href="docs/lean4_and_docs-summary.html">30-Sec Summary</a>
      <a class="btn sec" href="docs/lean_spine_readme.html">lean-spine Guide</a>
      <a class="btn amber" href="docs/lean_study_readme.html">Workbook Guide</a>
    </div>
  </div>

  <div class="card-grid">
    <div class="card">
      <span class="tag">6. 4-PART SEMINAR SUITE · 1920&times;1080 PDF</span>
      <h3>Colloquium &amp; YouTube Seminar Decks + Scripts</h3>
      <p>Four modular 50-minute decks (Reveal.js + PDFs + word-for-word scripts) plus 6 rendered 1080p60 Manim animations in-repo (3 embedded in this portal package).</p>
      <a class="btn" href="seminar/seminar1.html">Open Seminar 1 PDF</a>
      <a class="btn sec" href="seminar/seminar4.html">Open Seminar 4 PDF</a>
      <a class="btn sec" href="seminar/seminars_suite-summary.html">30-Sec Summary</a>
      <a class="btn amber" href="blog/video_sheet_peeling.html">Sheet-Peeling MP4</a>
    </div>

    <div class="card">
      <span class="tag">7. STUDIO WHITEBOARDS &amp; SOCIAL KIT</span>
      <h3>High-Res Whiteboards, Substack, X, LinkedIn &amp; Medium</h3>
      <p>Browse all 6 launch whiteboards (zero AI-diffusion text), or grab the paste-ready Substack article, Medium cross-post, X thread, and LinkedIn post.</p>
      <a class="btn" href="whiteboards/gallery.html">Whiteboard Gallery (6 Boards)</a>
      <a class="btn sec" href="social/distribution_kit.html">Social Distribution Kit</a>
      <a class="btn amber" href="social/substack_launch_article.html">Substack Draft</a>
      <a class="btn sec" href="social/medium_launch_article.html">Medium Draft</a>
    </div>

    <div class="card">
      <span class="tag">8. ROLL-UP INDEX &amp; SHA-256 VERIFICATION</span>
      <h3>All 9 Summaries, Release Notes &amp; Checksums</h3>
      <p>Read every 30-second collateral brief on one page, review reproduction commands, or audit the deterministic SHA-256 manifest.</p>
      <a class="btn" href="rollup_summary.html">Open Roll-Up Summary Index</a>
      <a class="btn sec" href="release_notes.html">Release Notes</a>
      <a class="btn amber" href="checksums.html">SHA-256 Checksums</a>
    </div>
  </div>

  <!-- ==================== PART II: FOLLOWING NEXT ==================== -->
  <div class="part-head" id="following-next">
    <span class="section-pill pill-future">Part II · Following Next (Audits &amp; 2027 Roadmap)</span>
    <h2>What Follows Today's Launch — Audits, 2027 Series &amp; Open Frontiers</h2>
    <p>Today's release establishes Pillar 1, the blog front door, and docs. Our Pillar 2 audits are already visible on <a href="{GITHUB_URL}/tree/main/audits" target="_blank" rel="noopener">GitHub</a> for early readers and take center stage next.</p>
  </div>

  <div class="card-grid">
    <div class="card wave-card">
      <span class="tag deferred">NEXT DROP · WAVE 1 · PILLAR 2 AUDITS</span>
      <h3>Independent Audits of OpenAI (2026-09) &amp; Dabrowski (2026-10)</h3>
      <p><strong>Following next:</strong> Spotlight release of our Sherlock-mode reverse-verification ledgers, Menger sponge stress tests, and the section-by-section audit addendum mapping Alex Dabrowski's 49-page <code>tail_signatures_expanded.pdf</code> directly onto Interface 7.1.</p>
      <a class="btn" href="audits/audit_index_preview.html">Preview Audit Index</a>
      <a class="btn sec" href="audits/pillar2_audits_preview-summary.html">30-Sec Summary</a>
    </div>

    <div class="card wave-card">
      <span class="tag deferred">WAVE 2 · Q1–Q2 2027 · ESSAYS, YOUTUBE &amp; DOI</span>
      <h3>Substack/Medium Parts 2–6, YouTube Ep 1–8 &amp; Zenodo/arXiv</h3>
      <p><strong>Coming releases:</strong> Five follow-up essays unpacking lens pullbacks, ball-by-ball peeling, 3 cylinders, the 3-line Fourier collision, and Lean 4 for topologists — paired with 12–15 min whiteboard + Manim YouTube episodes, a permanent Zenodo DOI, and arXiv <code>math.GT</code> submission.</p>
      <a class="btn sec" href="blog/video_pilot.html">View Pilot Production Plan</a>
    </div>

    <div class="card wave-card">
      <span class="tag deferred">WAVE 3 · 2027 · OPEN FRONTIERS O1 &amp; O2</span>
      <h3>Geometric Cobordism for Interface 7.1 &amp; Mathlib</h3>
      <p><strong>Open research prizes:</strong> (O1) Replacing shrinking-mesh chain extraction with a direct high-dimensional geometric cobordism over L<sup>2M-1</sup>(p<sup>k</sup>); (O2) Porting <code>GeomFreeHS</code> into Mathlib and extending the geometric picture beyond free actions.</p>
      <a class="btn sec" href="{GITHUB_ISSUES}" target="_blank" rel="noopener">Discuss on GitHub Issues &nearr;</a>
    </div>
  </div>
</main></body></html>"""
    out_path.write_text(page)


def write_rollup_summary(release_dir: Path) -> None:
    """Build both the Markdown roll-up index and rendered HTML roll-up page from all 9 summaries."""
    table_rows: list[str] = []
    sections_md: list[str] = []
    cards_html: list[str] = []

    for idx, (dst_rel_md, _, label, viewer_rel, subtitle) in enumerate(SUMMARY_MAP, start=1):
        dst_md_path = release_dir / dst_rel_md
        dst_html_rel = dst_rel_md[:-3] + ".html"
        md_text = dst_md_path.read_text().strip()
        m = re.search(r"## 30-Second Summary\s+(.+?)(?:\n## |\Z)", md_text, flags=re.S)
        short_blurb = re.sub(r"\s+", " ", m.group(1).strip()) if m else subtitle

        table_rows.append(f"| {idx} | **{label}** | `{dst_rel_md}` | `{viewer_rel}` |")
        sections_md.append(f"---\n\n{md_text}\n")
        cards_html.append(
            f'<div class="card">'
            f'<span class="tag">ITEM {idx} OF {len(SUMMARY_MAP)} · 30-SEC SUMMARY</span>'
            f'<h3>{html.escape(label)}</h3>'
            f'<p>{html.escape(short_blurb)}</p>'
            f'<a class="btn" href="{dst_html_rel}">Read Summary</a> '
            f'<a class="btn sec" href="{viewer_rel}">Open Full Artifact</a> '
            f'<a class="btn amber" href="{dst_rel_md}" download>Raw -summary.md</a>'
            f'</div>'
        )

    rollup_md = (
        f"# Hilbert–Smith Free-HS `{RELEASE_TAG}` — Roll-Up Collateral Summary Index\n\n"
        f"**Open-Source Repository:** [{GITHUB_URL}]({GITHUB_URL})  \n"
        f"**Static Portal:** [{GITHUB_PAGES_URL}]({GITHUB_PAGES_URL})  \n"
        f"**Contact:** Alan J. Coppola (`ajjcoppola@gmail.com`)  \n"
        f"**Scope:** Executive roll-up of all {len(SUMMARY_MAP)} released collateral `-summary.md` documents for `{RELEASE_TAG}`.\n\n"
        f"## Quick Index\n\n"
        f"| # | Released Collateral | Summary File (`-summary.md`) | Viewer Page |\n"
        f"|---:|---|---|---|\n"
        + "\n".join(table_rows)
        + "\n\n"
        + "\n".join(sections_md)
    )
    (release_dir / f"{RELEASE_TAG}-rollup-summary.md").write_text(rollup_md)

    rollup_html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Roll-Up Collateral Summary Index — Hilbert–Smith Free-HS ({RELEASE_TAG})</title>
<style>{CSS}</style>{KATEX}</head>
<body>
<header><div class="wrap">
  <span class="banner">ROLL-UP SUMMARY INDEX · {RELEASE_TAG}</span>
  <h1>Hilbert–Smith Free-HS ({RELEASE_TAG}) — All {len(SUMMARY_MAP)} Collateral Summaries</h1>
  <p>Executive roll-up of every released collateral brief — read any item in 30 seconds or jump directly into the full blog, PDF preprint, Lean guide, seminar deck, whiteboard, Manim clip, or Pillar 2 audit preview.</p>
</div></header>
<main>
{_top_nav("index.html", [("Download Combined Roll-Up Markdown", f"{RELEASE_TAG}-rollup-summary.md"), ("Substack & Social Kit", "social/distribution_kit.html"), ("Release Notes", "release_notes.html")])}
<div class="card-grid">{"".join(cards_html)}</div>
</main></body></html>"""
    (release_dir / "rollup_summary.html").write_text(rollup_html)


def write_checksums(release_dir: Path) -> int:
    files = sorted(
        p for p in release_dir.rglob("*")
        if p.is_file() and p.name not in ("SHA256SUMS.txt", "checksums.html")
    )
    lines: list[str] = []
    for path in files:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        rel = path.relative_to(release_dir).as_posix()
        lines.append(f"{digest}  {rel}")
    (release_dir / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n")
    return len(lines)


def add_reading_status(folder: Path) -> None:
    """Keep scope visible on direct links, including seminar and audit pages."""
    notice = ('<aside aria-label="Research status" style="background:#fff5d9;color:#432f10;'
              'padding:1rem max(5%,1rem);font:1rem/1.5 system-ui">'
              '<strong>Work in progress into 2027. We claim no new proof of Hilbert–Smith.</strong> '
              'Our geometric reading assumes Interface 7.1. The Lean checks cover selected steps only.</aside>')
    for path in folder.rglob("*.html"):
        page = path.read_text()
        if notice not in page:
            path.write_text(re.sub(r"<body\b[^>]*>", lambda m: m.group() + notice,
                                   page, count=1, flags=re.I))


def main() -> None:
    parser = argparse.ArgumentParser(description=f"Build hilberts-5th-oai {RELEASE_TAG} release bundle.")
    parser.add_argument("--archive", action="store_true", help="Also emit a .tar.gz archive beside the release directory.")
    args = parser.parse_args()

    if RELEASE_DIR.exists():
        shutil.rmtree(RELEASE_DIR)
    RELEASE_DIR.mkdir(parents=True, exist_ok=True)

    for rel_dst, src, _ in ASSET_MAP:
        if not src.exists():
            raise FileNotFoundError(f"Missing required launch asset: {src}")
        dst = RELEASE_DIR / rel_dst
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    # 1. Standalone rendered HTML blogs
    render_standalone_blog(
        md_path=RELEASE_DIR / "announcement" / "ANNOUNCEMENT_2026_12_REPO_LAUNCH.md",
        out_html=RELEASE_DIR / "announcement" / "launch_announcement.html",
        title="Reading the 2026 Hilbert–Smith Proofs as a Geometric Topologist",
        subtitle="Reorganized Open Repository Launch (Pillar 1 + Blog + Docs Today; Pillar 2 Audits & 2027 Series Following)",
        hero_rel="../whiteboards/wb00_hilberts5th_launch.jpg",
        video_rel="../blog/CharacterWheelCollapse.mp4",
        video_title="Featured 1080p60 Manim Preview — The 3-Line Q_i Character Wheel Collapse (4 nmid 2)",
        raw_md_rel="ANNOUNCEMENT_2026_12_REPO_LAUNCH.md",
        extra_nav=[("30-Sec Summary", "launch_announcement-summary.html"), ("Substack Edition", "../social/substack_launch_article.html")],
    )
    render_standalone_blog(
        md_path=RELEASE_DIR / "blog" / "01_why_free_actions_dim6_reveal_the_geometry.md",
        out_html=RELEASE_DIR / "blog" / "part1_free_dim6_geometry.html",
        title="Blog Part 1: Why Free Actions in Dimension >= 6 Reveal the Geometry",
        subtitle="Five Geometric Moves, the CP^2 Fixed-Point Gate, and Where Controlled Surgery Still Lives",
        hero_rel="../whiteboards/wb01_roadmap_comparing_paths.jpg",
        video_rel="CantorSliceLift.mp4",
        video_title="Companion 1080p60 Manim Clip — Covering Tower, Cantor Slice & Menger Wall",
        raw_md_rel="01_why_free_actions_dim6_reveal_the_geometry.md",
        extra_nav=[("30-Sec Summary", "part1_free_dim6_geometry-summary.html"), ("YouTube Pilot Plan", "video_pilot.html")],
    )

    # 2. Rendered Docs, Video Pilot, Seminars README, Audits Preview, Social Kit
    render_markdown_doc(
        md_path=RELEASE_DIR / "blog" / "VIDEO_PILOT_EP1_EP7.md",
        out_html=RELEASE_DIR / "blog" / "video_pilot.html",
        title="YouTube Pilot Production Plan: Episodes 1 & 7",
        subtitle="Shot-by-shot recording plan with 0:45 Honesty Boundary, whiteboards & 1080p60 Manim clips",
        home_href="../index.html",
        raw_md_rel="VIDEO_PILOT_EP1_EP7.md",
        extra_nav=[("Watch Character Wheel Clip", "video_character_wheel.html"), ("Watch Sheet-Peeling Clip", "video_sheet_peeling.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "docs" / "LEAN4_LEARNING_ROADMAP.md",
        out_html=RELEASE_DIR / "docs" / "lean4_roadmap.html",
        title="Geometric Topologist's 3-Rung Lean 4 Learning Roadmap",
        subtitle="From our 6-file zero-dependency algebraic skeleton to auditing a 239-module Mathlib certificate",
        home_href="../index.html",
        raw_md_rel="LEAN4_LEARNING_ROADMAP.md",
        extra_nav=[("lean-spine Guide", "lean_spine_readme.html"), ("Workbook Guide", "lean_study_readme.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "docs" / "lean_spine_README.md",
        out_html=RELEASE_DIR / "docs" / "lean_spine_readme.html",
        title="GeomFreeHS — Lean 4.16.0 Algebraic Verification Skeleton (0 sorry)",
        subtitle="Exact module-to-paper map, honest scope boundary, and 2-second build instructions",
        home_href="../index.html",
        raw_md_rel="lean_spine_README.md",
        extra_nav=[("3-Rung Roadmap", "lean4_roadmap.html"), ("Workbook Guide", "lean_study_readme.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "docs" / "lean_study_README.md",
        out_html=RELEASE_DIR / "docs" / "lean_study_readme.html",
        title="Lean 4 Learning Workbook (free-hs/lean-study/)",
        subtitle="Hands-on exercises and 0-sorry solutions extending GeomFreeHS",
        home_href="../index.html",
        raw_md_rel="lean_study_README.md",
        extra_nav=[("3-Rung Roadmap", "lean4_roadmap.html"), ("lean-spine Guide", "lean_spine_readme.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "docs" / "AI_DISCLAIMER.md",
        out_html=RELEASE_DIR / "docs" / "ai_disclaimer.html",
        title="Authorship & AI Assistance Disclosure",
        subtitle="Sole human authorship (Alan J. Coppola) with transparent disclosure of AI tooling",
        home_href="../index.html",
        raw_md_rel="AI_DISCLAIMER.md",
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "seminar" / "seminars_README.md",
        out_html=RELEASE_DIR / "seminar" / "seminars_readme.html",
        title="4-Part Seminar & Manim Production Suite",
        subtitle="Interactive Reveal.js decks, 1920x1080 PDFs, speaker scripts & 6 broadcast animations",
        home_href="../index.html",
        raw_md_rel="seminars_README.md",
        extra_nav=[("Seminar 1 PDF", "seminar1.html"), ("Seminar 4 PDF", "seminar4.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "social" / "substack_launch_article.md",
        out_html=RELEASE_DIR / "social" / "substack_launch_article.html",
        title="Substack Launch Article (Unicode + 4 Whiteboard Embeds)",
        subtitle="Paste-ready Substack essay adapted from blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md",
        home_href="../index.html",
        raw_md_rel="substack_launch_article.md",
        extra_nav=[("Medium Edition", "medium_launch_article.html"), ("Social Posts (X / LinkedIn)", "distribution_kit.html"), ("Whiteboard Gallery", "../whiteboards/gallery.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "social" / "medium_launch_article.md",
        out_html=RELEASE_DIR / "social" / "medium_launch_article.html",
        title="Medium Cross-Post Edition (Canonical -> Substack)",
        subtitle="Clean cross-post draft formatted for Medium with whiteboard embed markers",
        home_href="../index.html",
        raw_md_rel="medium_launch_article.md",
        extra_nav=[("Substack Edition", "substack_launch_article.html"), ("Social Posts (X / LinkedIn)", "distribution_kit.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "social" / "social_posts_launch.md",
        out_html=RELEASE_DIR / "social" / "distribution_kit.html",
        title="First-Target Social Distribution Kit (X, LinkedIn, Mathstodon/Bluesky)",
        subtitle="Copy-paste launch thread, LinkedIn post, and Mathstodon/Bluesky note with media cues",
        home_href="../index.html",
        raw_md_rel="social_posts_launch.md",
        extra_nav=[("Substack Edition", "substack_launch_article.html"), ("Medium Edition", "medium_launch_article.html"), ("Whiteboard Gallery", "../whiteboards/gallery.html")],
    )
    render_markdown_doc(
        md_path=RELEASE_DIR / "audits" / "SHERLOCK_AUDIT_INDEX.md",
        out_html=RELEASE_DIR / "audits" / "audit_index_preview.html",
        title="Part II Preview — Pillar 2 Sherlock-Mode Audit Index",
        subtitle="Side-by-side comparison of OpenAI (2026-09), Dabrowski (2026-10 + 49-pp expanded), and Free-HS (N >= 6)",
        home_href="../index.html",
        raw_md_rel="SHERLOCK_AUDIT_INDEX.md",
        extra_nav=[("30-Sec Preview Summary", "pillar2_audits_preview-summary.html"), ("Browse audits/ on GitHub", f"{GITHUB_URL}/tree/main/audits")],
    )

    # 3. Video viewer pages
    render_video_viewer(
        out_html=RELEASE_DIR / "blog" / "video_character_wheel.html",
        title="Manim Clip — The 3-Line Q_i Character Wheel Collapse (4 nmid 2)",
        subtitle="1080p60 animation: C_9 -> C_3 (3-to-1) and C_8 -> C_2 (4-to-1) colliding with signature +2",
        video_rel="CharacterWheelCollapse.mp4",
        poster_rel="../whiteboards/wb07_three_line_qi_fourier_collision.jpg",
        blog_rel="part1_free_dim6_geometry.html",
        pilot_rel="video_pilot.html",
        home_href="../index.html",
    )
    render_video_viewer(
        out_html=RELEASE_DIR / "blog" / "video_sheet_peeling.html",
        title="Manim Clip — Ball-by-Ball Sheet-Peeling Over the Smooth Lens Space",
        subtitle="1080p60 animation: peeling p^k trivial caps off s geodesic balls on L^{2M-1}(p^k) -> nu_k^s = 0",
        video_rel="SheetPeelingBalls.mp4",
        poster_rel="../whiteboards/wb05_witt_cobordism_3cylinders.jpg",
        blog_rel="part1_free_dim6_geometry.html",
        pilot_rel="video_pilot.html",
        home_href="../index.html",
    )

    # 4. Embedded PDF viewer pages for Pillar 1 Papers & Seminars
    render_pdf_viewer(
        out_html=RELEASE_DIR / "paper" / "arxiv_preprint.html",
        title="Pillar 1 Preprint: A Geometric Reading of the Free p-Adic Manifold Exclusion (N >= 6)",
        subtitle="18 pages, 10 programmatically rendered whiteboards, inline [Lean: ...] pointers, conditional on Interface 7.1",
        pdf_rel="FreeHS_Geometric_Reading_ArXiv.pdf",
        home_href="../index.html",
        summary_href="arxiv_preprint-summary.html",
        summary_bullets=[
            "<strong>Five geometric moves:</strong> Covering tower + 2-mode lens pullback + ball-by-ball sheet-peeling + 3 diagonal cylinders (&sigma; = +2) + 3-line Q<sub>i</sub>-Fourier collision (4 &#8740; 2).",
            "<strong>Honesty boundary:</strong> Explicitly conditional on Classical Controlled-Surgery Interface 7.1 (<code>GeomPoincareTailSpec</code>), cross-mapped to Dabrowski's 49-pp expanded exposition.",
            "<strong>Machine-checked algebraic skeleton:</strong> <code>free-hs/lean-spine/</code> builds in ~2 seconds with zero <code>sorry</code>.",
        ],
        github_pdf_url=f"{GITHUB_URL}/blob/main/free-hs/arxiv/main.pdf",
    )
    render_pdf_viewer(
        out_html=RELEASE_DIR / "paper" / "comparative_monograph.html",
        title="Companion Monograph: Comparative Exposition, 6-Gate Counterexamples & Seminars",
        subtitle="Side-by-side comparison with Yang (1960), Pardon (2013), OpenAI (2026), and Dabrowski (2026)",
        pdf_rel="FreeHS_Comparative_Monograph.pdf",
        home_href="../index.html",
        summary_href="comparative_monograph-summary.html",
        summary_bullets=[
            "<strong>Algebraic-to-Geometric Dictionary:</strong> Exact ledger of what was eliminated, what was geometrized, and what remains essential.",
            "<strong>6-Gate Stress Test:</strong> Menger &mu;<sup>N</sup>, Euler &chi;, Yang torsion, smooth C<sub>p</sub>-rotation on &#8450;P<sup>2</sup>, cut-first smearing, and p = 2 parity.",
        ],
        github_pdf_url=f"{GITHUB_URL}/blob/main/free-hs/paper/main.pdf",
    )
    render_pdf_viewer(
        out_html=RELEASE_DIR / "seminar" / "seminar1.html",
        title="Seminar 1: Five Paths to Hilbert–Smith (1960–2026) & Covering Towers",
        subtitle="50-minute 1920x1080 PDF slide deck covering the 5 paths, Cantor slices, Yang's bound, and Menger mu^N",
        pdf_rel="Seminar1_Paths_and_Covering_Tower.pdf",
        home_href="../index.html",
        summary_href="seminars_suite-summary.html",
        summary_bullets=[
            "Compares Yang (1960), Pardon (2013), OpenAI (2026), Dabrowski (2026), and our free N &ge; 6 geometric reading.",
            "Includes interactive Reveal.js deck &amp; word-for-word presenter script in <code>free-hs/seminars/</code>.",
        ],
        github_pdf_url=f"{GITHUB_URL}/tree/main/free-hs/seminars/seminar1-paths-and-covering-tower",
    )
    render_pdf_viewer(
        out_html=RELEASE_DIR / "seminar" / "seminar4.html",
        title="Seminar 4: Dual Inverse Limits, 3-Line Q_i-Fourier & 6-Gate Stress Test",
        subtitle="50-minute 1920x1080 PDF slide deck covering the 3-line Fourier proof, p=2 parity fix, and Open Frontiers",
        pdf_rel="Seminar4_Dual_Limits_Qi_Fourier_and_Gates.pdf",
        home_href="../index.html",
        summary_href="seminars_suite-summary.html",
        summary_bullets=[
            "Synchronizes covering towers with shrinking meshes (&eta;<sub>i</sub> &darr; 0) and walks through the 3-line Q<sub>i</sub>-subcover Fourier collapse.",
            "Concludes with the 6-gate adversarial gauntlet and Open Frontiers O1–O2.",
        ],
        github_pdf_url=f"{GITHUB_URL}/tree/main/free-hs/seminars/seminar4-dual-limits-qi-fourier-and-gates",
    )

    # 5. All 9 collateral -summary.md files (copy + rendered HTML + combined roll-up index)
    for dst_rel_md, src_md, label, viewer_rel, subtitle in SUMMARY_MAP:
        if not src_md.exists():
            raise FileNotFoundError(f"Missing summary document: {src_md}")
        dst_md = RELEASE_DIR / dst_rel_md
        dst_md.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_md, dst_md)
        dst_html = dst_md.with_suffix(".html")
        depth = len(Path(dst_rel_md).parents) - 1
        prefix = "../" * depth
        viewer_href = prefix + viewer_rel
        rollup_href = prefix + "rollup_summary.html"
        home_href = prefix + "index.html"
        body_html = _rewrite_links_for_release(md_to_html(dst_md.read_text()), depth=depth)
        page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Summary: {html.escape(label)} — Hilbert–Smith Free-HS ({RELEASE_TAG})</title><style>{CSS}</style>{KATEX}</head>
<body>
<header><div class="wrap">
  <span class="banner">30-SECOND COLLATERAL SUMMARY · {RELEASE_TAG}</span>
  <h1>{html.escape(label)}</h1>
  <p>{html.escape(subtitle)}</p>
</div></header>
<main>
{_top_nav(home_href, [("All 9 Summaries (Roll-Up Index)", rollup_href), ("Open Full Artifact", viewer_href), ("Download Raw -summary.md", dst_md.name)])}
<article>{body_html}
<p style="margin-top:1.2rem"><a class="btn" href="{viewer_href}">Open Full Artifact</a> <a class="btn sec" href="{rollup_href}">Back to Roll-Up Summary Index</a></p>
</article>
</main></body></html>"""
        dst_html.write_text(page)
    write_rollup_summary(RELEASE_DIR)

    # 6. Whiteboard gallery, Release Notes, Landing page, local HTTP server, Checksums
    render_whiteboard_gallery(RELEASE_DIR / "whiteboards" / "gallery.html")
    write_release_notes(RELEASE_DIR / "RELEASE_NOTES.md")
    render_markdown_doc(
        md_path=RELEASE_DIR / "RELEASE_NOTES.md",
        out_html=RELEASE_DIR / "release_notes.html",
        title=f"Release Notes & Reproduction Guide — {RELEASE_TAG}",
        subtitle="Part I (Releasing Today), Part II (Following Next), Artifact Manifest & Verification Commands",
        home_href="index.html",
        raw_md_rel="RELEASE_NOTES.md",
        depth=0,
    )
    write_serve_script(RELEASE_DIR / "serve.py")
    write_landing_html(RELEASE_DIR / "index.html")
    add_reading_status(RELEASE_DIR)
    n_files = write_checksums(RELEASE_DIR)
    render_checksums_html(RELEASE_DIR / "SHA256SUMS.txt", RELEASE_DIR / "checksums.html")
    add_reading_status(RELEASE_DIR)
    print(f"Built {RELEASE_DIR} ({n_files} hashed artifacts + checksums.html)")

    if args.archive:
        archive_path = RELEASE_DIR.parent / f"hilberts-5th-oai-{RELEASE_TAG}.tar.gz"
        with tarfile.open(archive_path, "w:gz") as tf:
            tf.add(RELEASE_DIR, arcname=RELEASE_TAG)
        print(f"Created archive: {archive_path} ({archive_path.stat().st_size / (1024 * 1024):.2f} MiB)")


if __name__ == "__main__":
    main()
