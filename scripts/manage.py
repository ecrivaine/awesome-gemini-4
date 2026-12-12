#!/usr/bin/env python3
"""
Awesome Gemini — Visual Showcase & Structured Case Library CLI (Zero External Dependencies)

Commands:
  python scripts/manage.py stats                        Show dataset breakdown by model, media & category
  python scripts/manage.py validate [--release]         Validate schema, catalog boundaries, local assets, links & skill pack
  python scripts/manage.py build [--release]            Validate, then atomically build READMEs, catalog/*.md & JS bundles
  python scripts/manage.py search <query> [options]     Search local case library from terminal
  python scripts/manage.py add [options]                Append a new case to data/cases.json & rebuild
  python scripts/manage.py serve [--port 8080]          Serve public gallery files on 127.0.0.1 (private/zip blocked)
  python scripts/manage.py sync-skill                   Sync playbooks/INDEX.md & data/skill_teasers.json from 01..06 volumes
  python scripts/manage.py package-skill                Gate-check & atomically build buyer-ready gemini-masterpiece-skill-v2.0.zip
  python scripts/manage.py scan-threads [options]       Batch-audit X reply threads via local Grok Build CLI
"""

import argparse
import concurrent.futures
import contextlib
import hashlib
import html
import http.server
import json
import mimetypes
import os
import posixpath
import random
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import uuid
import webbrowser
import zipfile
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "data" / "schema.json"
DATA_PATH = ROOT / "data" / "cases.json"
TEASERS_PATH = ROOT / "data" / "skill_teasers.json"
JS_BUNDLE_PATH = ROOT / "data" / "cases.js"
PROMPTS_JS_PATH = ROOT / "data" / "prompts.js"
TEASERS_JS_PATH = ROOT / "data" / "teasers.js"
PROMPTS_DOC = ROOT / "prompts" / "community-prompts.md"
SKILL_SRC_DIR = ROOT / "pro-product" / "gemini-masterpiece-skill"
THREAD_AUDIT_PATH = ROOT / "pro-product" / "x_thread_audit.json"
README_EN_PATH = ROOT / "README.md"
README_ZH_PATH = ROOT / "README.zh-CN.md"
CATALOG_DIR = ROOT / "catalog"
BUILD_LOCK_PATH = ROOT / "pro-product" / ".build.lock"
SCAN_LOCK_PATH = ROOT / "pro-product" / ".scan_threads.lock"

VALID_MODELS = {"Neon", "Carbon", "Hydrogen", "Argon"}
SCHEMA_CATEGORY_ENUM = (
    "games",
    "3d-scenes",
    "voxels-architecture",
    "mechanical-cutaways",
    "shaders-particles",
    "svg-motion-film",
    "apps-tools-agents",
    "comparisons",
)
VALID_DEMO_KINDS = {"playable", "benchmark", "hub"}
VALID_REPO_KINDS = {"direct", "shared_tool"}

FIXED_BUILD_OUTPUT_RELPATHS = {
    "README.md",
    "README.zh-CN.md",
    "catalog/playable-demos.md",
    "catalog/by-model.md",
    "data/cases.js",
    "data/prompts.js",
    "data/teasers.js",
}
EXPECTED_TOTAL_BUILD_OUTPUTS = 15  # 2 READMEs (EN default + ZH-CN) + 10 catalog Markdown files + 3 JS bundles

PUBLIC_DOC_ROOT_FILES = {
    "index.html",
    "prompts.html",
    "README.md",
    "README.zh-CN.md",
    "CONTRIBUTING.md",
    "LICENSE",
}
PUBLIC_DOC_DATA_FILES = {
    "data/cases.js",
    "data/prompts.js",
    "data/teasers.js",
    "data/cases.json",
    "data/schema.json",
    "data/skill_teasers.json",
}
PUBLIC_DOC_DIR_PREFIXES = ("assets/", "catalog/", "docs/", "prompts/")

SKILL_VOLUME_TITLES = [
    ("01-games-and-physics.md", "Vol 01 · Games & Physics Sandboxes"),
    ("02-3d-worlds-and-environments.md", "Vol 02 · 3D Worlds, Dioramas & Digital Twins"),
    ("03-voxels-and-mechanical-engineering.md", "Vol 03 · Mechanical Cutaways, Horology & Voxels"),
    ("04-shaders-vfx-and-svg-films.md", "Vol 04 · Shaders, Real-Time GI, VFX & SVG Films"),
    ("05-simulators-synths-and-apps.md", "Vol 05 · Simulators, Web Synths & Creative Apps"),
    ("06-flagship-benchmarks-and-comparisons.md", "Vol 06 · Iconic Benchmark & Visual Arena Prompts"),
]

# Explicit buyer delivery allowlist (11 files total; excludes COLLECTION_WORKFLOW.md, backups, raw logs, temp files)
SKILL_DELIVERY_MANIFEST = (
    "SKILL.md",
    "PATTERNS.md",
    "INSTALL.md",
    "templates/single-html-threejs-starter.html",
    "playbooks/INDEX.md",
    "playbooks/01-games-and-physics.md",
    "playbooks/02-3d-worlds-and-environments.md",
    "playbooks/03-voxels-and-mechanical-engineering.md",
    "playbooks/04-shaders-vfx-and-svg-films.md",
    "playbooks/05-simulators-synths-and-apps.md",
    "playbooks/06-flagship-benchmarks-and-comparisons.md",
)
SKILL_IGNORED_SOURCE_FILES = {"COLLECTION_WORKFLOW.md"}
EXPECTED_PLAYBOOK_COUNT = 220

_AUTHOR_RE = re.compile(r"^[A-Za-z0-9_]{1,15}$")
_RATE_LIMIT_RE = re.compile(r"\b(?:http\s*)?(?:403|429|503)\b|rate[- ]?limit|too many requests|quota exceeded", re.I)
_AUTH_ERR_RE = re.compile(r"not signed in|not authenticated|unauthorized|invalid api key|authentication failed", re.I)
_PARAPHRASE_NOTE_RE = re.compile(
    r"\b(?:logan typed|typed by|paraphras|second[- ]hand|reported prompt|another user typed)\b|转述|代输",
    re.I,
)
_URL_FORBIDDEN = re.compile(r"[\s\"'<>`\\\x00-\x1f\x7f]")
BUILD_ABORTED = "Build aborted: no files were written."


def normalize_local_asset_path(val) -> str:
    """Validate and normalize a repo-relative `assets/...` path (rejecting traversal, backslashes & encoded dots)."""
    if not isinstance(val, str):
        return ""
    s = val.strip()
    if not s or _URL_FORBIDDEN.search(s):
        return ""
    if "%" in s:
        decoded = unquote(s)
        if _URL_FORBIDDEN.search(decoded) or "\\" in decoded:
            return ""
        check_target = decoded
    else:
        check_target = s
    if check_target.startswith("/") or ":" in check_target:
        return ""
    raw_segs = check_target.split("/")
    if raw_segs[0] != "assets" or len(raw_segs) < 2:
        return ""
    if any(seg in ("", ".", "..") for seg in raw_segs):
        return ""
    norm = posixpath.normpath(check_target)
    if not norm.startswith("assets/") or norm == "assets":
        return ""
    return s


def is_safe_url(val, allow_local: bool = False, purpose: str = None) -> bool:
    """Unified URL validator shared conceptually with index.html and prompts.html.

    Purposes:
      - 'external_nav': strictly http(s) with valid host (rejects local assets/, fragments, javascript:, data:)
      - 'local_asset': strictly normalized repo-relative `assets/...` with zero dot-segment or encoded traversal
      - 'remote_media': 'external_nav' OR 'local_asset'
    """
    if purpose is None:
        purpose = "remote_media" if allow_local else "external_nav"

    if not isinstance(val, str):
        return False
    s = val.strip()
    if not s or s != val.strip() or _URL_FORBIDDEN.search(s):
        return False

    if purpose == "local_asset":
        return bool(normalize_local_asset_path(s))

    if purpose == "remote_media" and s.startswith("assets/"):
        return bool(normalize_local_asset_path(s))

    if s.startswith("assets/"):
        return False  # external_nav never accepts local relative paths

    try:
        parts = urlsplit(s)
        _ = parts.port  # raises ValueError on invalid port syntax
    except ValueError:
        return False
    if parts.scheme not in ("http", "https") or not parts.netloc or not parts.hostname:
        return False
    if parts.username or parts.password:
        return False
    return True


def normalize_url_for_dedup(raw_url: str, keep_fragment: bool = False) -> str:
    """Canonicalize an http(s) URL for duplicate detection."""
    try:
        p = urlsplit(raw_url.strip())
    except ValueError:
        return raw_url.strip()
    scheme = p.scheme.lower()
    netloc = p.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    if scheme == "https" and netloc == "twitter.com":
        netloc = "x.com"
    path = re.sub(r"/+", "/", p.path or "/")
    if path != "/" and path.endswith("/"):
        path = path.rstrip("/")
    frag = f"#{p.fragment}" if (keep_fragment and p.fragment) else ""
    qs = f"?{p.query}" if p.query else ""
    return f"{scheme}://{netloc}{path}{qs}{frag}"


def extract_x_status_id(url: str) -> str:
    if not isinstance(url, str):
        return ""
    m = re.search(r"(?:x\.com|twitter\.com)/[^/\s]+/status/(\d+)", url, flags=re.I)
    return m.group(1) if m else ""


def is_playable_demo(c: dict) -> bool:
    """True only when demo_url points to an interactive playable work (not a benchmark leaderboard or hub index)."""
    if not c.get("demo_url"):
        return False
    kind = c.get("demo_kind") or "playable"
    return kind == "playable"


def is_direct_repo(c: dict) -> bool:
    if not c.get("repo_url") or c.get("repo_url") == c.get("url"):
        return False
    return (c.get("repo_kind") or "direct") == "direct"


HALL_OF_FAME_IDS = [
    "neon-tide-atlas",
    "neon-radiant-realtime-gi",
    "neon-silicon-cpu-breakout",
    "argon-tennis-showcase",
    "carbon-robotic-eye-exploded",
    "neon-shima-enaga-glsl-feathers",
    "neon-pure-glsl-fractal-experience",
    "neon-sky-islands-cable-car",
    "carbon-solo-violin-concert-film",
    "argon-dinosaur-island-live",
    "neon-5-planet-stewardship-game",
    "grand-theft-argon",
]

VISUAL_ARENA_IDS = [
    "comp-baroque-clock-tower",
    "comp-opus-vs-neon-webgpu",
    "neon-turn-a-watercolor-lookout-into-a-webgpu-scene",
    "comp-9-capybaras-onsen",
    "comp-cafe-racer-xray-explode",
    "comp-9-cylinder-radial-engine",
    "comp-sword-shield-combat-fable",
    "comp-kyoto-torii-walkthrough",
]


@contextlib.contextmanager
def exclusive_file_lock(lock_path: Path, timeout_sec: float = 30.0):
    """Cross-process & cross-thread exclusive lock using atomic O_CREAT|O_EXCL lockfile."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + timeout_sec
    fd = None
    while True:
        try:
            fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_RDWR)
            os.write(fd, f"{os.getpid()}:{threading.get_ident()}:{time.time()}\n".encode("utf-8"))
            break
        except FileExistsError:
            # Reclaim stale lock older than 10 minutes if owning process died
            try:
                st = lock_path.stat()
                if time.time() - st.st_mtime > 600:
                    lock_path.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            if time.monotonic() >= deadline:
                raise TimeoutError(f"Timed out acquiring lock {lock_path}")
            time.sleep(0.02)
    try:
        yield
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
        try:
            lock_path.unlink(missing_ok=True)
        except OSError:
            pass


def _unique_tmp_path(path: Path) -> Path:
    tok = f"{os.getpid()}.{threading.get_ident()}.{uuid.uuid4().hex[:10]}"
    return path.with_name(f".{path.name}.{tok}.tmp")


def write_text_atomic(path: Path, text: str, _replace_fn=os.replace) -> None:
    """Write through a PID+UUID unique sibling temp file and atomic replace (strict LF UTF-8)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = _unique_tmp_path(path)
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        _replace_fn(tmp, path)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def commit_files_atomic(
    file_map: dict,
    lock_path: Path = BUILD_LOCK_PATH,
    _replace_fn=os.replace,
) -> None:
    """Stage all target files to unique temp files under an exclusive lock, then replace with full rollback on error."""
    ordered = list(file_map.items())
    with exclusive_file_lock(lock_path):
        originals = {}
        for target_path, _ in ordered:
            p = Path(target_path)
            originals[p] = p.read_bytes() if p.exists() else None

        staged = []
        replaced = []
        try:
            for target_path, text in ordered:
                p = Path(target_path)
                p.parent.mkdir(parents=True, exist_ok=True)
                tmp = _unique_tmp_path(p)
                with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
                staged.append((p, tmp))

            for p, tmp in staged:
                _replace_fn(tmp, p)
                replaced.append(p)
        except Exception:
            # Roll back every already-replaced file to its exact pre-batch bytes!
            for p in reversed(replaced):
                orig = originals.get(p)
                try:
                    if orig is None:
                        if p.exists():
                            p.unlink()
                    else:
                        rb_tmp = _unique_tmp_path(p)
                        rb_tmp.write_bytes(orig)
                        os.replace(rb_tmp, p)
                except OSError:
                    pass
            raise
        finally:
            for _, tmp in staged:
                if tmp.exists():
                    try:
                        tmp.unlink()
                    except OSError:
                        pass


def load_data() -> dict:
    if not DATA_PATH.exists():
        sys.exit(f"Error: dataset not found at {DATA_PATH}")
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def save_data(data: dict) -> None:
    write_text_atomic(DATA_PATH, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def gfm_anchor(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return s.replace(" ", "-")


def make_code_fence(content: str, info: str = "text") -> str:
    """Wrap `content` in a backtick fence strictly longer than any backtick run inside `content` (no ''' loss)."""
    runs = [len(m.group(0)) for m in re.finditer(r"`+", content)]
    ticks = "`" * max(3, (max(runs) + 1) if runs else 3)
    return f"{ticks}{info}\n{content}\n{ticks}"


_PROMPT_SECTION_SPLIT_RE = re.compile(r'<a id="((?!sec-)[^"]+)"></a>\s*\n###\s+([^\n]+)\n', flags=re.S)
_FENCED_TEXT_RE = re.compile(r"^(`{3,})text[ \t]*\r?\n(.*?)\r?\n\1[ \t]*$", flags=re.M | re.S)


def parse_prompts_doc_text(txt: str) -> tuple:
    """Parse prompts/community-prompts.md supporting variable-length backtick fences (```text, ````text, ...).

    Returns (out_dict, parse_errors). Every non-`sec-` anchor must yield exactly one closed `text` fence.
    """
    out = {}
    errors = []
    matches = list(_PROMPT_SECTION_SPLIT_RE.finditer(txt))
    for i, m in enumerate(matches):
        pid = m.group(1).strip()
        title = m.group(2).strip()
        start = m.end()
        # Bound entry to next `<a id="` (including `<a id="sec-...">`) or EOF
        nxt_any = re.search(r'\n<a id="[^"]+"></a>', txt[start:])
        chunk = txt[start : start + nxt_any.start()] if nxt_any else txt[start:]
        if pid in out:
            errors.append(f"Duplicate prompt anchor #{pid} in prompts/community-prompts.md")
            continue
        fences = list(_FENCED_TEXT_RE.finditer(chunk))
        if len(fences) != 1:
            errors.append(
                f"Prompt entry #{pid} in prompts/community-prompts.md has {len(fences)} `text` code fences (expected 1)"
            )
            continue
        fm = fences[0]
        meta_block = chunk[: fm.start()]
        code = fm.group(2)
        m_tip = re.search(r"\*\*💡 复用看点\*\*：([^\n]+)", meta_block)
        m_ev = re.search(r"\*\*📌 来源(?:状态|存证)\*\*：([^\n]+)", meta_block)
        m_kind = re.search(r"\*\*🏷️ 条目类型\*\*：([^\n]+)", meta_block)
        out[pid] = {
            "id": pid,
            "title": title,
            "tip": m_tip.group(1).strip() if m_tip else "",
            "evidence": m_ev.group(1).strip() if m_ev else "",
            "entry_kind": m_kind.group(1).strip() if m_kind else "生成指令",
            "prompt": code.strip(),
        }
    return out, errors


def parse_prompts_bundle(doc_path: Path = PROMPTS_DOC) -> dict:
    """Extract verbatim prompts from prompts/community-prompts.md for interactive web gallery."""
    if not doc_path.exists():
        return {}
    out, _ = parse_prompts_doc_text(doc_path.read_text(encoding="utf-8"))
    return out


def count_distinct_prompt_bodies(prompts_map: dict) -> int:
    normed = {re.sub(r"\s+", " ", (v.get("prompt") or "").strip()) for v in prompts_map.values() if v.get("prompt")}
    return len(normed)


def compute_media_breakdown(cases: list) -> dict:
    """Compute exact non-overlapping visual media counts for L1 honest reporting."""
    custom_thumb = 0
    video_with_banner = 0
    banner_only = 0
    with_video = 0
    for c in cases:
        prev = (c.get("preview_url") or "").strip()
        has_vid = bool((c.get("video_url") or "").strip())
        if has_vid:
            with_video += 1
        is_banner = (not prev) or prev == "assets/banner.svg"
        if not is_banner:
            custom_thumb += 1
        elif has_vid:
            video_with_banner += 1
        else:
            banner_only += 1
    return {
        "total": len(cases),
        "custom_thumbnails": custom_thumb,
        "video_streams": with_video,
        "video_with_banner": video_with_banner,
        "banner_only": banner_only,
    }


def load_teasers() -> dict:
    if not TEASERS_PATH.exists():
        return {"config": {"enabled": False}, "teasers": {}}
    return json.loads(TEASERS_PATH.read_text(encoding="utf-8"))


def normalize_checkout_channels(cfg: dict) -> dict:
    """Single source of truth for checkout channel state across Python release gate and web pages (M7)."""
    cfg = cfg or {}
    master_enabled = cfg.get("enabled") is not False
    specs = [
        ("global", "checkout_url_global", str(cfg.get("price_usd") or "$9").strip(), "信用卡 / Apple Pay"),
        ("cn", "checkout_url_cn", str(cfg.get("price_cny") or "¥39").strip(), "微信 / 支付宝"),
        ("x402", "checkout_url_x402", str(cfg.get("price_usdc") or "9 USDC").strip(), "x402 Base USDC"),
    ]
    channels = []
    for ch_id, key, price_lbl, label_zh in specs:
        raw = cfg.get(key)
        if not master_enabled or raw is None or (isinstance(raw, str) and raw.strip() == ""):
            channels.append({"id": ch_id, "key": key, "status": "disabled", "url": "", "price": price_lbl, "label": label_zh})
            continue
        if not isinstance(raw, str):
            channels.append({"id": ch_id, "key": key, "status": "invalid", "url": repr(raw), "price": price_lbl, "label": label_zh})
            continue
        s = raw.strip()
        if s.startswith("#setup"):
            channels.append({"id": ch_id, "key": key, "status": "placeholder", "url": s, "price": price_lbl, "label": label_zh})
        elif s.startswith("https://") and is_safe_url(s, purpose="external_nav"):
            channels.append({"id": ch_id, "key": key, "status": "active", "url": s, "price": price_lbl, "label": label_zh})
        else:
            channels.append({"id": ch_id, "key": key, "status": "invalid", "url": s, "price": price_lbl, "label": label_zh})
    active = [c for c in channels if c["status"] == "active"]
    visible_dev = [c for c in channels if c["status"] in ("active", "placeholder")]
    return {
        "enabled": master_enabled,
        "channels": channels,
        "active": active,
        "visible_dev": visible_dev,
    }


def is_valid_pages_prompts_url(raw: str) -> bool:
    """Require full `https://<host>[/<repo>]/prompts.html` with no query/fragment so `?w=` appends cleanly (M7)."""
    if not isinstance(raw, str):
        return False
    s = raw.strip()
    if not s.startswith("https://") or not is_safe_url(s, purpose="external_nav"):
        return False
    p = urlsplit(s)
    if p.query or p.fragment:
        return False
    return p.path.endswith("/prompts.html")


def is_valid_repo_blob_base(raw: str) -> bool:
    """Require `https://github.com/<owner>/<repo>/blob/<ref>/` with trailing slash and no query/fragment (M7)."""
    if not isinstance(raw, str):
        return False
    s = raw.strip()
    if not s.startswith("https://github.com/") or not s.endswith("/") or not is_safe_url(s, purpose="external_nav"):
        return False
    p = urlsplit(s)
    if p.netloc.lower() != "github.com" or p.query or p.fragment:
        return False
    segs = [seg for seg in p.path.split("/") if seg]
    # Expect: [owner, repo, 'blob', ref, ...]
    return len(segs) >= 4 and segs[2] == "blob"


def md_link_text(text: str) -> str:
    """Escape Markdown link label delimiters so brackets in case titles cannot break [label](<url>)."""
    return str(text).replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def resolve_gallery_href(teasers_data: dict = None, rel_prefix: str = "") -> str:
    """Return live GitHub Pages index.html URL when github_pages_base is a valid Pages prompts.html URL."""
    t_cfg = (teasers_data or {}).get("config", {})
    base = str(t_cfg.get("github_pages_base") or "").strip()
    if is_valid_pages_prompts_url(base):
        root_url = base[: -len("prompts.html")]
        return f"{root_url}index.html"
    return f"{rel_prefix}index.html"


def resolve_teaser_href(cid: str, teasers_data: dict = None, rel_prefix: str = "") -> str:
    t_cfg = (teasers_data or {}).get("config", {})
    base_page = str(t_cfg.get("github_pages_base") or "prompts.html").strip()
    cid_q = quote(str(cid), safe="")
    if is_valid_pages_prompts_url(base_page):
        return f"{base_page}?w={cid_q}&ref=gh"
    return f"{rel_prefix}prompts.html?w={cid_q}&ref=gh"


def render_card_td(c: dict, rel_prefix: str = "", lang: str = "zh", col_width: str = "33%", teasers_data: dict = None) -> str:
    """Render a single visual showcase card <td> with accurate demo_kind / repo_kind / attribution labels."""
    title_esc = html.escape(c["title"], quote=True)
    col_w_esc = html.escape(str(col_width), quote=True)
    demo_href_ok = c.get("demo_url") if is_playable_demo(c) else None
    primary_href = html.escape(str(demo_href_ok or c["url"]), quote=True)
    preview_raw = c.get("preview_url") or "assets/banner.svg"
    if not preview_raw.startswith(("http://", "https://")):
        preview_raw = f"{rel_prefix}{preview_raw}"
    preview_src = html.escape(str(preview_raw), quote=True)

    badges_html = " ".join(
        f'<img src="{html.escape(f"{rel_prefix}assets/badges/{m.lower()}.svg", quote=True)}" height="15" alt="{html.escape(str(m), quote=True)}">'
        for m in c["models"]
    )

    is_gh_source = bool(re.match(r"^https?://(?:www\.)?(?:github|gitlab)\.com/", str(c.get("url") or ""), re.I))
    meta_parts = []
    if c.get("author"):
        author_clean = str(c["author"]).lstrip("@")
        author_host = "https://github.com" if is_gh_source else "https://x.com"
        author_url = html.escape(f"{author_host}/{quote(author_clean, safe='')}", quote=True)
        if c.get("credited_creator"):
            cred_esc = html.escape(str(c["credited_creator"]))
            lbl_by = f'<a href="{author_url}">@{html.escape(author_clean)}</a> (原作: {cred_esc})' if lang == "zh" else f'<a href="{author_url}">@{html.escape(author_clean)}</a> (Creator: {cred_esc})'
            meta_parts.append(lbl_by)
        else:
            meta_parts.append(f'<a href="{author_url}">@{html.escape(author_clean)}</a>')
    if c.get("tech_stack"):
        chips = " ".join(f"<code>{html.escape(t)}</code>" for t in c["tech_stack"][:3])
        meta_parts.append(chips)
    meta_line = " · ".join(meta_parts)

    if lang == "zh":
        desc_text = html.escape(c["description"].strip())
    else:
        raw_en = (c.get("description_en") or "").strip()
        if raw_en:
            desc_text = html.escape(raw_en)
        else:
            models_str = " / ".join(f"Gemini 4 {m}" for m in c["models"])
            tech_str = ", ".join(c.get("tech_stack", []))
            desc_text = html.escape(f"Built with {models_str}" + (f" ({tech_str})." if tech_str else "."))

    actions = []
    if c.get("demo_url"):
        dkind = c.get("demo_kind") or "playable"
        d_esc = html.escape(str(c["demo_url"]), quote=True)
        if dkind == "benchmark":
            lbl = "📊 查看榜单" if lang == "zh" else "📊 Leaderboard"
            actions.append(f'<a href="{d_esc}">{lbl}</a>')
        elif dkind == "hub":
            lbl = "🗂️ 测试集主页" if lang == "zh" else "🗂️ Demo Hub"
            actions.append(f'<a href="{d_esc}">{lbl}</a>')
        else:
            lbl = "🕹️ 立即试玩" if lang == "zh" else "🕹️ Play Live"
            actions.append(f'<a href="{d_esc}"><b>{lbl}</b></a>')

    vid_href = html.escape(str(c["url"]), quote=True)
    if is_gh_source:
        lbl_vid = "📦 项目仓库" if lang == "zh" else "📦 Repository"
    else:
        lbl_vid = "▶ 原帖视频" if lang == "zh" else "▶ Video / Post"
    actions.append(f'<a href="{vid_href}">{lbl_vid}</a>')

    if c.get("repo_url") and c["repo_url"] != c["url"]:
        rkind = c.get("repo_kind") or "direct"
        r_esc = html.escape(str(c["repo_url"]), quote=True)
        if rkind == "shared_tool":
            lbl_src = "🛠️ 共用技能库" if lang == "zh" else "🛠️ Shared Skill Repo"
        else:
            lbl_src = "📦 源码" if lang == "zh" else "📦 Source"
        actions.append(f'<a href="{r_esc}">{lbl_src}</a>')

    t_cfg = (teasers_data or {}).get("config", {})
    t_map = (teasers_data or {}).get("teasers", {})
    ch_info = normalize_checkout_channels(t_cfg)
    if c.get("prompt_id"):
        p_href = html.escape(f"{rel_prefix}prompts/community-prompts.md#{c['prompt_id']}", quote=True)
        lbl_p = "📝 原版 Prompt (免费)" if lang == "zh" else "📝 Creator's Prompt (Free)"
        actions.append(f'<a href="{p_href}">{lbl_p}</a>')
    elif ch_info["enabled"] and c["id"] in t_map:
        t_href = html.escape(resolve_teaser_href(c["id"], teasers_data, rel_prefix=rel_prefix), quote=True)
        lbl_t = "✨ 获取复刻配方" if lang == "zh" else "✨ Get the Prompt"
        actions.append(f'<a href="{t_href}"><b>{lbl_t}</b></a>')

    action_line = " · ".join(actions)

    return (
        f'<td width="{col_w_esc}" valign="top">\n'
        f'<a href="{primary_href}"><img src="{preview_src}" width="100%" alt="{title_esc}"></a><br>\n'
        f'{badges_html} <b><a href="{primary_href}">{title_esc}</a></b><br>\n'
        f'<sub>{meta_line}</sub><br>\n'
        f'<sub>{desc_text}</sub><br>\n'
        f'<sub>{action_line}</sub>\n'
        f'</td>'
    )


def render_card_grid(cases_list: list, cols: int = 3, rel_prefix: str = "", lang: str = "zh", teasers_data: dict = None) -> str:
    if not cases_list:
        return ""
    if teasers_data is None:
        teasers_data = load_teasers()
    col_width = "50%" if cols == 2 else "33%"
    rows = ["<table>"]
    for i in range(0, len(cases_list), cols):
        chunk = cases_list[i : i + cols]
        rows.append("<tr>")
        for c in chunk:
            rows.append(render_card_td(c, rel_prefix=rel_prefix, lang=lang, col_width=col_width, teasers_data=teasers_data))
        if len(chunk) < cols and len(cases_list) >= cols:
            for _ in range(cols - len(chunk)):
                rows.append(f'<td width="{col_width}" valign="top"></td>')
        rows.append("</tr>")
    rows.append("</table>")
    return "\n".join(rows)


def build_visual_readme(data: dict, lang: str = "zh", teasers_data: dict = None) -> str:
    cases = data["cases"]
    categories = data["categories"]
    models = data["models"]
    case_by_id = {c["id"]: c for c in cases}

    total_count = len(cases)
    playable_cases = [c for c in cases if is_playable_demo(c) or is_direct_repo(c)]
    playable_count = len(playable_cases)
    prompts_map = parse_prompts_bundle()
    prompt_ref_count = sum(1 for c in cases if c.get("prompt_id"))
    prompt_distinct_count = count_distinct_prompt_bodies(prompts_map)
    if teasers_data is None:
        teasers_data = load_teasers()
    base_gallery_href = resolve_gallery_href(teasers_data, rel_prefix="")
    gallery_href = (
        f"{base_gallery_href}{'&' if '?' in base_gallery_href else '?'}lang=zh"
        if lang == "zh"
        else base_gallery_href
    )
    gallery_href_esc = html.escape(gallery_href, quote=True)

    model_counts = Counter(c["primary_model"] for c in cases)
    cat_counts = Counter(c["category"] for c in cases)

    is_zh = lang == "zh"

    lang_switch = (
        "[🇺🇸 English](README.md) · **🇨🇳 简体中文**"
        if is_zh
        else "**🇺🇸 English** · [🇨🇳 简体中文](README.zh-CN.md)"
    )

    tagline = (
        "用 Gemini 4（Neon · Carbon · Hydrogen · Argon）创造的可玩游戏、3D 世界、机械爆炸图与着色器画廊"
        if is_zh
        else "Playable games, 3D worlds, mechanical cutaways, and shaders built with Google Gemini 4 (Neon · Carbon · Hydrogen · Argon)"
    )

    lines = [
        '<div align="center">',
        "",
        '<img src="assets/banner.svg" alt="Awesome Gemini" width="900">',
        "",
        f"<h3>{tagline}</h3>",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        f"[![Works](https://img.shields.io/badge/{'精选作品' if is_zh else 'verified_works'}-{total_count}-ec4899)](#contents) "
        f"[![Playable](https://img.shields.io/badge/{'在线可玩与源码' if is_zh else 'playable_%26_code'}-{playable_count}-10b981)](#playable-showcase) "
        f"[![Prompts](https://img.shields.io/badge/{'真实开源_Prompt' if is_zh else 'verbatim_prompts'}-{prompt_ref_count}-f59e0b)](prompts/community-prompts.md) "
        f"[![Updated](https://img.shields.io/badge/{'更新日期' if is_zh else 'updated'}-{data['updated_at'].replace('-', '--')}-3b82f6)](data/cases.json) "
        "[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)",
        "",
        f"{lang_switch} · "
        f"[🌐 {'打开中文交互画廊' if is_zh else 'Interactive Web Gallery'}]({gallery_href}) · "
        f"[🧭 {'模型选型指南' if is_zh else 'Model Guide'}](docs/model-guide.md) · "
        f"[🛠️ {'Prompt 模板手册' if is_zh else 'Prompt Playbook'}](docs/prompt-playbook.md) · "
        f"[📜 {'原版 Prompt 库' if is_zh else 'Verbatim Prompts'}](prompts/community-prompts.md)",
        "",
        "</div>",
        "",
    ]

    lines.append('<a id="contents"></a>')
    if is_zh:
        lines.append("## 📑 视觉导航 (Contents)")
        lines.append("")
        toc_pills = [
            "[⭐ 镇馆必看](#hall-of-fame)",
            f"[🕹️ 在线即玩](#playable-showcase) {playable_count}",
            f"[⚖️ 同题巅峰对决](#visual-arena) {cat_counts['comparisons']}",
        ]
        for cat in categories:
            if cat["id"] == "comparisons":
                continue
            toc_pills.append(f"[{cat['emoji']} {cat['title_zh']}](#{cat['id']}) {cat_counts[cat['id']]}")
        toc_pills.append("[📚 手册与社区生态](#guides-ecosystem)")
        lines.append(" · ".join(toc_pills))
    else:
        lines.append("## 📑 Contents")
        lines.append("")
        toc_pills = [
            "[⭐ Hall of Fame](#hall-of-fame)",
            f"[🕹️ Playable Showcase](#playable-showcase) {playable_count}",
            f"[⚖️ Visual Model Arena](#visual-arena) {cat_counts['comparisons']}",
        ]
        for cat in categories:
            if cat["id"] == "comparisons":
                continue
            toc_pills.append(f"[{cat['emoji']} {cat['title_en']}](#{cat['id']}) {cat_counts[cat['id']]}")
        toc_pills.append("[📚 Guides & Ecosystem](#guides-ecosystem)")
        lines.append(" · ".join(toc_pills))

    lines.extend(["", "<table><tr>"])
    en_pos = {
        "Neon": "Fast frontier workhorse — top choice for single-HTML 3D games, GLSL shaders & Antigravity Swarm.",
        "Carbon": "Deep-reasoning #1 flagship — unmatched on mechanical exploded views, voxels & architectural cutaways.",
        "Hydrogen": "High-speed low-latency pioneer — ideal for 1-15 min prototypes, 3D EdTech & parallel Canvas swarms.",
        "Argon": "Creative coding pioneer — largest community archive of open-source games, Web synths & public prompts.",
    }
    elem_nums = {"Neon": "10 Ne", "Carbon": "6 C", "Hydrogen": "1 H", "Argon": "18 Ar"}
    for m in models:
        mid = m["id"]
        cnt = model_counts[mid]
        pos = m["positioning"] if is_zh else (m.get("positioning_en") or en_pos[mid])
        link_lbl = f"浏览 {cnt} 个主模型案例 →" if is_zh else f"Browse {cnt} primary works →"
        lines.append(
            f'<td width="25%" valign="top">'
            f'<img src="assets/badges/{mid.lower()}.svg" height="16" alt="{mid}"> '
            f'<b><code>{elem_nums[mid]}</code></b><br>'
            f'<sub>{html.escape(pos)}</sub><br>'
            f'<sub><a href="catalog/by-model.md#{gfm_anchor(m["name"])}"><b>{link_lbl}</b></a></sub>'
            f'</td>'
        )
    lines.extend(["</tr></table>", ""])

    hof_cases = [case_by_id[i] for i in HALL_OF_FAME_IDS if i in case_by_id]
    lines.extend([
        '<a id="hall-of-fame"></a>',
        f"## {'⭐ 镇馆必看 (Hall of Fame)' if is_zh else '⭐ Hall of Fame'}",
        "",
        render_card_grid(hof_cases, cols=3, rel_prefix="", lang=lang, teasers_data=teasers_data),
        "",
    ])

    hof_set = set(HALL_OF_FAME_IDS)
    play_grid_cases = [c for c in playable_cases if c.get("featured") and c["id"] not in hof_set][:9]
    if len(play_grid_cases) < 9:
        for c in playable_cases:
            if c not in play_grid_cases and len(play_grid_cases) < 9:
                play_grid_cases.append(c)

    lines.extend([
        '<a id="playable-showcase"></a>',
        f"## {'🕹️ 在线即玩与开源精选 (Playable Right Now)' if is_zh else '🕹️ Playable & Open-Source Showcase'}",
        "",
        (
            "点击缩略图或「🕹️ 立即试玩」即可直接在浏览器中运行，无需配置环境。"
            if is_zh
            else "Click any preview or **🕹️ Play Live** to open and play directly in your browser."
        ),
        "",
        render_card_grid(play_grid_cases, cols=3, rel_prefix="", lang=lang, teasers_data=teasers_data),
        "",
        f'<p align="center"><b><a href="catalog/playable-demos.md">'
        f'{"查看全部 " + str(playable_count) + " 个在线可玩与独立开源作品 →" if is_zh else "See all " + str(playable_count) + " playable & open-source works →"}'
        f"</a></b></p>",
        '<div align="right"><a href="#contents">↑ ' + ("返回目录" if is_zh else "Back to contents") + "</a></div>",
        "",
    ])

    arena_cases = [case_by_id[i] for i in VISUAL_ARENA_IDS if i in case_by_id]
    arena_more = [
        c for c in cases
        if c["category"] == "comparisons" and c.get("featured") and c["id"] not in set(VISUAL_ARENA_IDS)
    ]
    lines.extend([
        '<a id="visual-arena"></a>',
        f"## {'⚖️ 同题巅峰对决 (Visual Model Arena)' if is_zh else '⚖️ Visual Model Arena (Same-Prompt Battles)'}",
        "",
        (
            "双栏大图直观对比 **Neon / Carbon / Hydrogen / Argon** 与 **Claude Fable 5.2 / Opus 5.5、GPT-6.2** 在同一条 Prompt 下的实机画面、耗时与成本差异。"
            if is_zh
            else "Side-by-side head-to-head visual comparisons across Gemini 4 models, Claude Fable 5.2 / Opus 5.5, and GPT-6.2 on identical prompts."
        ),
        "",
        render_card_grid(arena_cases, cols=2, rel_prefix="", lang=lang, teasers_data=teasers_data),
        "",
    ])
    if arena_more:
        lines.extend([
            "<details>",
            f"<summary><b>{'展开更多同题对决精选 (' + str(len(arena_more)) + ' 组)' if is_zh else 'Show ' + str(len(arena_more)) + ' more featured comparisons'}</b></summary>",
            "",
            render_card_grid(arena_more, cols=3, rel_prefix="", lang=lang, teasers_data=teasers_data),
            "",
            "</details>",
            "",
        ])
    lines.extend([
        f'<p align="center"><b><a href="catalog/comparisons.md">'
        f'{"查看全部 " + str(cat_counts["comparisons"]) + " 组跨模型实测与榜单 →" if is_zh else "See all " + str(cat_counts["comparisons"]) + " model comparisons & benchmarks →"}'
        f"</a></b></p>",
        '<div align="right"><a href="#contents">↑ ' + ("返回目录" if is_zh else "Back to contents") + "</a></div>",
        "",
    ])

    for cat in categories:
        cid = cat["id"]
        if cid == "comparisons":
            continue
        cat_all = [c for c in cases if c["category"] == cid]
        cat_feat = [c for c in cat_all if c.get("featured")]
        top_9 = cat_feat[:9]
        extra_feat = cat_feat[9:]

        sec_heading = (
            f"{cat['emoji']} {cat['title_zh']} ({cat['title_en']})"
            if is_zh
            else f"{cat['emoji']} {cat['title_en']}"
        )
        lines.extend([
            f'<a id="{cid}"></a>',
            f"## {sec_heading}",
            "",
            (cat["description"] if is_zh else (cat.get("description_en") or f"Curated {cat['title_en'].lower()} generated with Gemini 4.")),
            "",
            render_card_grid(top_9, cols=3, rel_prefix="", lang=lang, teasers_data=teasers_data),
            "",
        ])
        if extra_feat:
            lines.extend([
                "<details>",
                f"<summary><b>{'展开本分类更多精选卡片 (+' + str(len(extra_feat)) + ')' if is_zh else 'Show +' + str(len(extra_feat)) + ' more featured picks'}</b></summary>",
                "",
                render_card_grid(extra_feat, cols=3, rel_prefix="", lang=lang, teasers_data=teasers_data),
                "",
                "</details>",
                "",
            ])
        lines.extend([
            f'<p align="center"><b><a href="{cat["catalog_file"]}">'
            f'{"查看「" + cat["title_zh"] + "」全部 " + str(len(cat_all)) + " 个视觉卡片 →" if is_zh else "See all " + str(len(cat_all)) + " works in " + cat["title_en"] + " →"}'
            f"</a></b></p>",
            '<div align="right"><a href="#contents">↑ ' + ("返回目录" if is_zh else "Back to contents") + "</a></div>",
            "",
        ])

    if is_zh:
        lines.extend([
            '<a id="guides-ecosystem"></a>',
            "## 📚 实战手册、交互工作台与社区生态",
            "",
            "<table><tr>",
            '<td width="50%" valign="top">',
            "<b>🧭 核心自用手册与 Prompt 库</b><br><br>",
            f'• <a href="{gallery_href_esc}"><b>🌐 本地 / 网页交互式检索画廊 (index.html)</b></a> — 支持双击直接离线打开或部署 GitHub Pages，提供 {total_count} 案例悬停视频预览、多维交叉筛选、<code>Ctrl+K / ⌘K</code> 实时搜索与一键复制 Prompt。<br>',
            "• <a href=\"docs/model-guide.md\"><b>《Gemini 4 全系模型选型与能力对比指南》</b></a> — Neon / Carbon / Hydrogen / Argon 价格、速度、跑分与场景决策矩阵。<br>",
            "• <a href=\"docs/prompt-playbook.md\"><b>《创意编程 Prompt 实战手册与 7 套填空模板》</b></a> — 单 HTML 游戏、机械拆解、纯 GLSL、体素与确定性 60fps 短片通用模板。<br>",
            f"• <a href=\"prompts/community-prompts.md\"><b>《社区精选真实 Prompt 原文库 ({prompt_ref_count} 条作品引用 · {prompt_distinct_count} 份不同正文)》</b></a> — 保留创作者中/英/日原版工程约束指令、来源存证状态与复用解析。<br>",
            "• <a href=\"docs/ecosystem.md\"><b>《Gemini 4 社区生态全景索引》</b></a> — 相关开源仓库、官方博客与评测天梯榜汇总。",
            "</td>",
            '<td width="50%" valign="top">',
            "<b>🌐 社区相关精选仓库致谢</b><br><br>",
            "• <a href=\"https://github.com/ammaarreshi/argon-games\">ammaarreshi/argon-games</a> — 6 款完整可玩 Three.js + GLSL 开源 3D 游戏。<br>",
            "• <a href=\"https://github.com/cheercheung/awesome-gemini-4-neon-use-cases\">cheercheung/awesome-gemini-4-neon-use-cases</a> — Neon 社区用例多语言归档。<br>",
            "• <a href=\"https://github.com/sandbase-lab/awesome-gemini-4-carbon\">sandbase-lab/awesome-gemini-4-carbon</a> — Carbon 视频与公开 Prompt 合集。<br>",
            "• <a href=\"https://github.com/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases\">cheercheung/awesome-gemini-4-carbon-guide-and-use-cases</a> — Carbon 机械与体素社区指南。<br>",
            "• <a href=\"https://github.com/Evolink-AI/awesome-gemini-4-hydrogen-use-cases\">Evolink-AI/awesome-gemini-4-hydrogen-use-cases</a> — Hydrogen 应用与并发工作流。<br>",
            "• <a href=\"https://github.com/sandbase-lab/awesome-gemini4-argon\">sandbase-lab/awesome-gemini4-argon</a> · <a href=\"https://github.com/yihui-dev/awesome-gemini4-argon-videos\">yihui-dev</a> · <a href=\"https://github.com/mailes/awesome-gemini-4-argon\">mailes</a> · <a href=\"https://github.com/LeaddeOpenLab/awesome-gemini4-video-prompts\">LeaddeOpenLab</a>",
            "</td>",
            "</tr></table>",
            "",
            "### 🛠️ 本地维护与命令行检索 (`scripts/manage.py`)",
            "",
            "```bash",
            "python scripts/manage.py serve              # 在 127.0.0.1 启动公开目录白名单预览服务",
            "python scripts/manage.py stats              # 查看模型、视觉预览构成与分类收录统计表",
            "python scripts/manage.py search \"shader\"    # 终端快速检索案例（支持 --model / --playable）",
            "python scripts/manage.py validate           # 校验 JSON Schema、分类边界、精确大小写与内部链接",
            "python scripts/manage.py build              # 门禁校验后原子生成双语 README、catalog/ 与网页数据包",
            "python scripts/manage.py build --release    # 上线前门禁检查（校验正式 Pages 试读路径与收款配置）",
            "```",
            "",
            "## 🤝 Contributing",
            "",
            "欢迎提交 Issue 或 PR 补充优秀作品、在线试玩地址或公开 Prompt！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)：",
            "- 链接有效且能直接访问在线作品、源码或实机演示视频；",
            "- 注明所使用的模型（`Neon` / `Carbon` / `Hydrogen` / `Argon`）与核心技术亮点。",
            "",
            "## 📄 License & Disclaimer",
            "",
            "列表索引、文档与配套工具基于 [MIT License](LICENSE) 开源。所收录作品、截图预览、角色设计与演示视频之知识产权均归各自原作者或权利人所有（索引缩略图仅作低分辨率检索指引用途，观看完整内容或确认商业授权请访问对应原帖及仓库）。",
        ])
    else:
        lines.extend([
            '<a id="guides-ecosystem"></a>',
            "## 📚 Playbooks, Interactive Gallery & Ecosystem",
            "",
            "<table><tr>",
            '<td width="50%" valign="top">',
            "<b>🧭 Core Playbooks &amp; Verbatim Prompts</b><br><br>",
            f'• <a href="{gallery_href_esc}"><b>🌐 Interactive Web Gallery (index.html)</b></a> — Zero-dependency bilingual explorer (English default + 1-click 简体中文 toggle; works offline via double-click or on GitHub Pages) across all {total_count} works with hover video previews, faceted search, and 1-click prompt copy.<br>',
            "• <a href=\"docs/model-guide.md\"><b>Gemini 4 Model Selection Guide</b></a> — Benchmarks, speed/cost trade-offs, Dec 15 Argon→Carbon routing, and task decision matrix across Neon, Carbon, Hydrogen, and Argon.<br>",
            "• <a href=\"docs/prompt-playbook.md\"><b>Creative Coding Prompt Playbook (7 Templates)</b></a> — Proven single-HTML 3D game, mechanical cutaway, pure GLSL, voxel diorama, and deterministic 60fps film blueprints.<br>",
            f"• <a href=\"prompts/community-prompts.md\"><b>Verbatim Community Prompts ({prompt_ref_count} case refs · {prompt_distinct_count} distinct prompts)</b></a> — Authentic public prompts shared by creators with source provenance.<br>",
            "• <a href=\"docs/ecosystem.md\"><b>Gemini 4 Ecosystem Directory</b></a> — Community archives, official release posts, and live benchmark arenas.",
            "</td>",
            '<td width="50%" valign="top">',
            "<b>🌐 Related Community Archives &amp; Credits</b><br><br>",
            "• <a href=\"https://github.com/ammaarreshi/argon-games\">ammaarreshi/argon-games</a> — 6 complete playable Three.js + GLSL 3D games.<br>",
            "• <a href=\"https://github.com/cheercheung/awesome-gemini-4-neon-use-cases\">cheercheung/awesome-gemini-4-neon-use-cases</a> — Multilingual Neon community use-case archive.<br>",
            "• <a href=\"https://github.com/sandbase-lab/awesome-gemini-4-carbon\">sandbase-lab/awesome-gemini-4-carbon</a> — Carbon video &amp; public prompt collection.<br>",
            "• <a href=\"https://github.com/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases\">cheercheung/awesome-gemini-4-carbon-guide-and-use-cases</a> — Carbon mechanical &amp; voxel community guide.<br>",
            "• <a href=\"https://github.com/Evolink-AI/awesome-gemini-4-hydrogen-use-cases\">Evolink-AI/awesome-gemini-4-hydrogen-use-cases</a> — Hydrogen interactive apps &amp; parallel workflows.<br>",
            "• <a href=\"https://github.com/sandbase-lab/awesome-gemini4-argon\">sandbase-lab/awesome-gemini4-argon</a> · <a href=\"https://github.com/yihui-dev/awesome-gemini4-argon-videos\">yihui-dev</a> · <a href=\"https://github.com/mailes/awesome-gemini-4-argon\">mailes</a> · <a href=\"https://github.com/LeaddeOpenLab/awesome-gemini4-video-prompts\">LeaddeOpenLab</a>",
            "</td>",
            "</tr></table>",
            "",
            "### 🛠️ Local CLI & Maintenance (`scripts/manage.py`)",
            "",
            "```bash",
            "python scripts/manage.py serve              # Serve allowlisted public gallery at http://127.0.0.1:8080",
            "python scripts/manage.py stats              # Print model, media & category dataset breakdown",
            "python scripts/manage.py search \"shader\"    # Search works locally from terminal (--model / --playable)",
            "python scripts/manage.py validate           # Validate JSON Schema, catalog bounds, exact case & links",
            "python scripts/manage.py build              # Atomically rebuild English/Chinese READMEs, catalogs & JS bundles",
            "python scripts/manage.py build --release    # Run strict pre-release Pages & checkout gate before publishing",
            "```",
            "",
            "## 🤝 Contributing & License",
            "",
            "PRs and issues are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) to submit a showcase work, live playable link, or verbatim creator prompt. Index, documentation, and tooling are released under the [MIT License](LICENSE); all indexed creations, preview thumbnails, character designs, and demo videos remain the intellectual property of their respective creators and rights holders.",
        ])

    return "\n".join(lines) + "\n"


def validate_category_catalog_targets(categories: list) -> list:
    """H4 gate: verify catalog_file directory boundary, exact case, fixed-output safety, and cross-category uniqueness."""
    errors = []
    if not isinstance(categories, list):
        return ["$.categories: must be an array"]

    seen_by_lower = {}
    existing_catalog_entries = set(os.listdir(CATALOG_DIR)) if CATALOG_DIR.is_dir() else set()

    for idx, cat in enumerate(categories):
        path_prefix = f"$.categories[{idx}]"
        if not isinstance(cat, dict):
            errors.append(f"{path_prefix}: must be an object")
            continue
        cid = cat.get("id")
        cfile = cat.get("catalog_file")
        if not isinstance(cid, str) or not cid:
            errors.append(f"{path_prefix}.id: must be a non-empty string")
            continue
        if not isinstance(cfile, str) or not cfile.strip():
            errors.append(f"{path_prefix}.catalog_file ({cid}): must be a non-empty string")
            continue
        if "\\" in cfile or cfile != cfile.strip() or cfile.startswith("/"):
            errors.append(f"{path_prefix}.catalog_file ({cid}): invalid path syntax {cfile!r}")
            continue

        segs = cfile.split("/")
        if any(seg in ("", ".", "..") for seg in segs) or len(segs) != 2 or segs[0] != "catalog" or not segs[1].endswith(".md"):
            errors.append(
                f"{path_prefix}.catalog_file ({cid}): {cfile!r} escapes 'catalog/<category>.md' boundary"
            )
            continue

        # Check collision against fixed generated outputs (case-insensitive to protect Windows/macOS too)
        if cfile.lower() in {f.lower() for f in FIXED_BUILD_OUTPUT_RELPATHS}:
            errors.append(
                f"{path_prefix}.catalog_file ({cid}): {cfile!r} collides with reserved build output"
            )
            continue

        # Check cross-category collision FIRST (naming BOTH colliding categories per H4!)
        low_key = cfile.lower()
        if low_key in seen_by_lower:
            prev_idx, prev_cid, prev_cfile = seen_by_lower[low_key]
            errors.append(
                f"Category catalog_file collision between '{prev_cid}' ($.categories[{prev_idx}].catalog_file={prev_cfile!r}) "
                f"and '{cid}' ({path_prefix}.catalog_file={cfile!r})"
            )
            continue
        seen_by_lower[low_key] = (idx, cid, cfile)

        # Enforce exact canonical filename `catalog/<cid>.md` & exact on-disk case when file exists
        expected_rel = f"catalog/{cid}.md"
        if cfile != expected_rel:
            errors.append(
                f"{path_prefix}.catalog_file ({cid}): expected exact {expected_rel!r}, got {cfile!r}"
            )
            continue

        fname = segs[1]
        if existing_catalog_entries and (CATALOG_DIR / fname).exists() and fname not in existing_catalog_entries:
            errors.append(
                f"{path_prefix}.catalog_file ({cid}): on-disk case mismatch in catalog/ for {fname!r}"
            )

    return errors


def build_catalog_files(data: dict, teasers_data: dict = None) -> dict:
    """Build visual 3-column card galleries for all 10 catalog/*.md files (8 categories + playable + by-model)."""
    cat_errors = validate_category_catalog_targets(data.get("categories", []))
    if cat_errors:
        raise ValueError("Invalid category catalog_file configuration:\n  - " + "\n  - ".join(cat_errors))

    cases = data["cases"]
    categories = data["categories"]
    models = data["models"]
    if teasers_data is None:
        teasers_data = load_teasers()
    cat_gallery_href = resolve_gallery_href(teasers_data, rel_prefix="../")
    files = {}

    playable = [c for c in cases if is_playable_demo(c) or is_direct_repo(c)]
    distinct_demo_urls = {
        normalize_url_for_dedup(c["demo_url"], keep_fragment=True)
        for c in cases
        if is_playable_demo(c)
    }
    p_lines = [
        "# 🕹️ 在线可玩 Demo 与开源源码画廊 (Playable & Open-Source Gallery)",
        "",
        f"> 共收录 **{len(playable)}** 个提供**作品直达浏览器试玩地址**（共 {len(distinct_demo_urls)} 个独立试玩目的地址）或**独立开源代码仓库**的 Gemini 4 代表作（不含纯评测榜单与共用平台首页）。点击缩略图即可启动试玩或查看源码。",
        "",
        f"[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🌐 打开交互式检索画廊]({cat_gallery_href}) · [🤖 按模型浏览](by-model.md) · [📜 真实 Prompt 原文库](../prompts/community-prompts.md)",
        "",
        render_card_grid(playable, cols=3, rel_prefix="../", lang="zh", teasers_data=teasers_data),
        "",
    ]
    files[CATALOG_DIR / "playable-demos.md"] = "\n".join(p_lines) + "\n"

    model_order = ["Neon", "Carbon", "Hydrogen", "Argon"]
    for cat in categories:
        cid = cat["id"]
        cat_cases = [c for c in cases if c["category"] == cid]
        feat = [c for c in cat_cases if c.get("featured")]
        rest = [c for c in cat_cases if not c.get("featured")]

        c_lines = [
            '<a id="top"></a>',
            f"# {cat['emoji']} {cat['title_zh']} ({cat['title_en']})",
            "",
            f"> {cat['description']} 共收录 **{len(cat_cases)}** 个视觉卡片（精选代表作 {len(feat)} 个，扩展归档 {len(rest)} 个）。",
            "",
            f"[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🌐 打开交互式检索画廊]({cat_gallery_href}) · [🕹️ 在线可玩画廊](playable-demos.md) · [🤖 按模型索引](by-model.md)",
            "",
            "## 快速跳转",
            "",
            f"[⭐ 精选代表作 ({len(feat)})](#featured)",
        ]
        for m in model_order:
            m_items = [x for x in rest if x["primary_model"] == m]
            if m_items:
                c_lines[-1] += f" · [Gemini 4 {m} ({len(m_items)})](#model-{m.lower()})"

        feat_cols = 2 if cid == "comparisons" else 3
        c_lines.extend([
            "",
            '<a id="featured"></a>',
            "## ⭐ 精选代表作 (Featured Highlights)",
            "",
            render_card_grid(feat, cols=feat_cols, rel_prefix="../", lang="zh", teasers_data=teasers_data),
            "",
        ])

        for m in model_order:
            m_items = [x for x in rest if x["primary_model"] == m]
            if not m_items:
                continue
            c_lines.extend([
                f'<a id="model-{m.lower()}"></a>',
                f"## Gemini 4 {m} 扩展视觉归档 ({len(m_items)})",
                "",
                render_card_grid(m_items, cols=3, rel_prefix="../", lang="zh", teasers_data=teasers_data),
                "",
                '<div align="right"><a href="#top">↑ 返回顶部</a></div>',
                "",
            ])

        out_path = ROOT / cat["catalog_file"]
        if out_path in files:
            raise ValueError(f"Duplicate catalog output path: {cat['catalog_file']}")
        files[out_path] = "\n".join(c_lines).rstrip() + "\n"

    m_lines = [
        '<a id="top"></a>',
        "# 🤖 按模型检索全景索引 (Cases Indexed by Gemini 4 Model)",
        "",
        f"> 按主生成模型（`Neon` / `Carbon` / `Hydrogen` / `Argon`）分组整理全部 **{len(cases)}** 个案例（跨模型同题对比中的参与模型可通过 [🌐 交互式网页画廊]({cat_gallery_href}) 按参与模型筛选）。",
        "",
        f"[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🌐 打开交互式检索画廊]({cat_gallery_href}) · [🧭 模型选型指南](../docs/model-guide.md) · [🕹️ 在线可玩画廊](playable-demos.md)",
        "",
    ]
    toc_m = [
        f"[{m['name']} ({sum(1 for c in cases if c['primary_model'] == m['id'])})](#{gfm_anchor(m['name'])})"
        for m in models
    ]
    m_lines.extend([" · ".join(toc_m), ""])

    for m in models:
        mid = m["id"]
        m_cases = [c for c in cases if c["primary_model"] == mid]
        part_count = sum(1 for c in cases if mid in c.get("models", []))
        m_lines.extend([
            f"## {m['name']}",
            "",
            f"> **发布日期**：`{m['released']}` ｜ **核心定位**：{m['positioning']}（主模型案例 {len(m_cases)} 个 · 含参与对比共 {part_count} 个）",
            "",
        ])
        m_feat = [c for c in m_cases if c.get("featured")][:6]
        if m_feat:
            m_lines.extend([
                render_card_grid(m_feat, cols=3, rel_prefix="../", lang="zh", teasers_data=teasers_data),
                "",
            ])
        for cat in categories:
            sub = [c for c in m_cases if c["category"] == cat["id"]]
            if not sub:
                continue
            m_lines.extend([f"### {cat['emoji']} {cat['title_zh']} ({len(sub)})", ""])
            for c in sub:
                extras = []
                if c.get("author"):
                    extras.append(f"@{str(c['author']).lstrip('@')}")
                if c.get("demo_url"):
                    dk = c.get("demo_kind") or "playable"
                    dlbl = "📊 榜单" if dk == "benchmark" else ("🗂️ 主页" if dk == "hub" else "🕹️ 试玩")
                    extras.append(f"[{dlbl}](<{c['demo_url']}>)")
                if c.get("repo_url") and c["repo_url"] != c["url"]:
                    rk = c.get("repo_kind") or "direct"
                    rlbl = "🛠️ 技能库" if rk == "shared_tool" else "📦 源码"
                    extras.append(f"[{rlbl}](<{c['repo_url']}>)")
                if c.get("prompt_id"):
                    extras.append(f"[✨ Prompt](<../prompts/community-prompts.md#{c['prompt_id']}>)")
                tail = f" （{' · '.join(extras)}）" if extras else ""
                m_lines.append(f"- [{md_link_text(c['title'])}](<{c['url']}>) - {c['description']}{tail}")
            m_lines.append("")
        m_lines.extend(['<div align="right"><a href="#top">↑ 返回顶部</a></div>', ""])

    files[CATALOG_DIR / "by-model.md"] = "\n".join(m_lines).rstrip() + "\n"
    return files


def render_js_bundle(data: dict, teasers_data: dict = None) -> str:
    """Render slim initial data/cases.js (deferring full prompt bodies to data/prompts.js and omitting inactive teasers)."""
    prompts_bundle = parse_prompts_bundle()
    teasers_bundle = teasers_data if teasers_data is not None else load_teasers()
    t_cfg = (teasers_bundle or {}).get("config") or {}
    selling_enabled = normalize_checkout_channels(t_cfg)["enabled"]
    slim_teasers = teasers_bundle if selling_enabled else {"config": t_cfg, "teasers": {}}
    media_stats = compute_media_breakdown(data["cases"])
    compact_cases = [{k: v for k, v in c.items() if v is not None} for c in data["cases"]]
    payload = {
        "version": data["version"],
        "updated_at": data["updated_at"],
        "media_stats": media_stats,
        "free_prompt_ref_count": sum(1 for c in data["cases"] if c.get("prompt_id")),
        "free_prompt_distinct_count": count_distinct_prompt_bodies(prompts_bundle),
        "categories": data["categories"],
        "models": data["models"],
        "cases": compact_cases,
        "skill_teasers": slim_teasers,
    }
    js = "// Auto-generated by scripts/manage.py build — DO NOT EDIT MANUALLY\n"
    js += "window.AWESOME_GEMINI_DATA = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    return js


def render_prompts_js_bundle() -> str:
    """Render on-demand data/prompts.js so full verbatim prompts lazy-load via classic <script> (works on file:// & Pages)."""
    prompts_bundle = parse_prompts_bundle()
    js = "// Auto-generated by scripts/manage.py build — DO NOT EDIT MANUALLY\n"
    js += "window.AWESOME_GEMINI_PROMPTS = " + json.dumps(prompts_bundle, ensure_ascii=False, separators=(",", ":")) + ";\n"
    return js


def render_teasers_js_bundle(data: dict, teasers_data: dict = None) -> str:
    """Render lightweight data/teasers.js dedicated to prompts.html."""
    prompts_bundle = parse_prompts_bundle()
    teasers_bundle = teasers_data if teasers_data is not None else load_teasers()
    t_map = teasers_bundle.get("teasers") or {}
    slim_cases = []
    free_titles = {}
    for c in data["cases"]:
        if c.get("prompt_id"):
            free_titles[c["id"]] = c["title"]
        elif c["id"] in t_map:
            slim_cases.append({
                "id": c["id"],
                "title": c["title"],
                "url": c["url"],
                "author": c.get("author", ""),
                "credited_creator": c.get("credited_creator"),
                "category": c["category"],
                "description": c["description"],
                "description_en": c.get("description_en", ""),
                "tech_stack": c.get("tech_stack", []),
                "demo_url": c.get("demo_url"),
                "demo_kind": c.get("demo_kind"),
                "preview_url": c.get("preview_url"),
            })
    payload = {
        "version": data["version"],
        "updated_at": data["updated_at"],
        "total_cases": len(data["cases"]),
        "free_prompt_count": sum(1 for c in data["cases"] if c.get("prompt_id")),
        "free_prompt_distinct_count": count_distinct_prompt_bodies(prompts_bundle),
        "free_prompts": free_titles,
        "categories": data["categories"],
        "cases": slim_cases,
        "skill_teasers": teasers_bundle,
    }
    js = "// Auto-generated by scripts/manage.py build — DO NOT EDIT MANUALLY\n"
    js += "window.AWESOME_GEMINI_TEASERS = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
    return js


def smart_teaser_snippet(body: str, max_len: int = 150) -> tuple:
    """Cut a clean preview snippet at top-level Chinese punctuation outside (), （）, [], and backticks."""
    flat = re.sub(r"\s+", " ", body.strip())
    depth = 0
    in_code = False
    openers = set("（([【")
    closers = set("）)]】")
    sentence_ends = []
    clause_cuts = []

    for i, ch in enumerate(flat):
        if ch == "`":
            in_code = not in_code
            continue
        if in_code:
            continue
        if ch in openers:
            depth += 1
        elif ch in closers:
            depth = max(0, depth - 1)
        elif depth == 0:
            if ch in "。！？":
                sentence_ends.append(i + 1)
            if ch in "。！？；：，、":
                clause_cuts.append(i)

    chosen_len = None
    if sentence_ends and sentence_ends[0] <= max_len:
        chosen_len = sentence_ends[0]
        for cut in clause_cuts:
            if sentence_ends[0] < cut <= max_len and "1." in flat[sentence_ends[0] : cut]:
                chosen_len = cut
            elif cut > max_len:
                break
    else:
        valid_clauses = [c for c in clause_cuts if 65 <= c <= max_len]
        if valid_clauses:
            chosen_len = valid_clauses[-1]
        else:
            depth = 0
            in_code = False
            last_sp = min(110, len(flat))
            for i, ch in enumerate(flat[:max_len]):
                if ch == "`":
                    in_code = not in_code
                elif not in_code:
                    if ch in openers:
                        depth += 1
                    elif ch in closers:
                        depth = max(0, depth - 1)
                    elif depth == 0 and ch == " " and i >= 60:
                        last_sp = i
            chosen_len = last_sp

    prefix = flat[:chosen_len].rstrip(" ，,。；;：:、！？")
    rem = max(1, len(flat) - len(prefix))
    return prefix + "……", rem


_PLAYBOOK_BLOCK_RE = re.compile(
    r'<a id="([^"]+)"></a>\n## (\d{3})\. ([^\n]+)\n(.*?)\n(`{3,})text\n(.*?)\n\5(?=[ \t]*(?:\n|\Z))',
    flags=re.S,
)


def audit_skill_pack(
    data: dict = None,
    skill_dir: Path = SKILL_SRC_DIR,
    teasers_data: dict = None,
    audit_data: dict = None,
    expected_total: int = EXPECTED_PLAYBOOK_COUNT,
) -> tuple:
    """H5 + H1 comprehensive gate across 6 volumes, INDEX.md, skill_teasers.json, cases.json, x_thread_audit & manifest.

    When `skill_dir` does not exist (e.g., public clone without gitignored `pro-product/`), returns `([], None)`
    so public `validate` and `build` run completely standalone.
    """
    if not skill_dir.exists():
        return [], None

    errors = []
    pb = skill_dir / "playbooks"
    index_path = pb / "INDEX.md"

    # 1. Verify explicit 11-file delivery manifest presence, LF line endings, and zero stray files!
    expected_rel_set = set(SKILL_DELIVERY_MANIFEST)
    for rel in SKILL_DELIVERY_MANIFEST:
        fp = skill_dir / rel
        if not fp.is_file():
            errors.append(f"Missing required skill manifest file: {rel}")
        else:
            raw_b = fp.read_bytes()
            if b"\r" in raw_b:
                errors.append(f"Skill file contains CR (CRLF) line endings instead of pure LF: {rel}")

    actual_files = {
        f.relative_to(skill_dir).as_posix()
        for f in skill_dir.rglob("*")
        if f.is_file()
    }
    unexpected = sorted(actual_files - expected_rel_set - SKILL_IGNORED_SOURCE_FILES)
    if unexpected:
        errors.append(
            f"Unexpected file(s) inside skill source directory (blocked by delivery manifest): {unexpected}"
        )

    if errors:
        return errors, None

    # 2. Parse every volume strictly: ensure EVERY `<a id>` and `## NNN.` heading forms a valid closed fence block!
    cases_by_id = {c["id"]: c for c in (data or {}).get("cases", []) if isinstance(c, dict) and isinstance(c.get("id"), str)}
    td = teasers_data if teasers_data is not None else load_teasers()
    t_map = (td or {}).get("teasers") or {}
    if audit_data is None and THREAD_AUDIT_PATH.exists():
        try:
            audit_data = json.loads(THREAD_AUDIT_PATH.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Failed to parse {THREAD_AUDIT_PATH.name}: {exc}")
            audit_data = {}
    checked_audit = (audit_data or {}).get("checked") or {}

    anchors = {}            # cid -> volume filename
    heading_anchors = {}    # volume filename -> set of GFM heading anchors
    per_vol = Counter()
    seen_numbers = []
    recomputed_teasers = {}

    for fname, _ in SKILL_VOLUME_TITLES:
        vol = pb / fname
        vtxt = vol.read_text(encoding="utf-8")

        # Count raw `<a id>` and `## NNN.` outside code fences vs parsed blocks to catch broken fences!
        raw_fence_ticks = re.findall(r"^`{3,}", vtxt, flags=re.M)
        if len(raw_fence_ticks) % 2 != 0:
            errors.append(f"{fname}: unclosed Markdown code fence ({len(raw_fence_ticks)} fence markers)")

        blocks = list(_PLAYBOOK_BLOCK_RE.finditer(vtxt))
        raw_aids = re.findall(r'^<a id="([^"]+)"></a>\s*$', vtxt, flags=re.M)
        raw_num_headings = re.findall(r"^## (\d{3})\.\s+", vtxt, flags=re.M)
        if len(blocks) != len(raw_aids) or len(blocks) != len(raw_num_headings):
            parsed_aids = {m.group(1) for m in blocks}
            unparsed = [a for a in raw_aids if a not in parsed_aids]
            errors.append(
                f"{fname}: parsed {len(blocks)} playbook blocks, but found {len(raw_aids)} `<a id>` tags and "
                f"{len(raw_num_headings)} numbered headings (broken fence or malformed section near {unparsed[:5]})"
            )

        vtxt_nc = re.sub(r"^(`{3,}).*?^\1[ \t]*$", "", vtxt, flags=re.M | re.S)
        h_set = set()
        for mh in re.finditer(r"^#{1,6}\s+(.+)$", vtxt_nc, flags=re.M):
            h = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", mh.group(1).strip())
            h_set.add(gfm_anchor(h))
        heading_anchors[fname] = h_set

        for m in blocks:
            cid, num_str, title, meta, _ticks, body = m.groups()
            num_int = int(num_str)
            seen_numbers.append((num_int, num_str, cid, fname))

            if cid in anchors:
                errors.append(f"Duplicate playbook Case ID #{cid} in {fname} and {anchors[cid]}")
            anchors[cid] = fname
            per_vol[fname] += 1

            m_cid_meta = re.search(r"\*\*Case ID\*\*:\s*`([^`]+)`", meta)
            if not m_cid_meta or m_cid_meta.group(1).strip() != cid:
                errors.append(f"{fname} #{num_str}: anchor id {cid!r} does not match metadata Case ID")

            m_mod = re.search(r"\*\*推荐模型\*\*:\s*`([^`]+)`", meta)
            m_hl = re.search(r"\*\*核心解锁\*\*:\s*([^\n]+)", meta)
            if not m_mod or not m_hl:
                errors.append(f"{fname} #{num_str} ({cid}): missing 推荐模型 or 核心解锁 metadata")
                continue

            if data is not None:
                if cid not in cases_by_id:
                    errors.append(f"{fname} #{num_str} ({cid}): Case ID missing from data/cases.json")
                else:
                    case_rec = cases_by_id[cid]
                    if case_rec.get("prompt_id"):
                        errors.append(
                            f"{fname} #{num_str} ({cid}): overlaps with free public prompt_id={case_rec['prompt_id']!r}"
                        )
                    if case_rec.get("credited_creator") and "待核" in str(case_rec.get("credited_creator")):
                        errors.append(
                            f"{fname} #{num_str} ({cid}): attribution is pending confirmation ({case_rec['credited_creator']!r}); cannot be sold as exclusive"
                        )

            aud = checked_audit.get(cid)
            if isinstance(aud, dict):
                if aud.get("has_public_prompt") or (aud.get("creator_public_prompt") or "").strip():
                    errors.append(
                        f"{fname} #{num_str} ({cid}): x_thread_audit marks this case as having a public prompt!"
                    )
                if aud.get("attribution_status") == "paraphrased_pending_creator_confirmation":
                    errors.append(
                        f"{fname} #{num_str} ({cid}): x_thread_audit marks creator attribution pending; excluded from paid pack"
                    )

            snippet, rem_words = smart_teaser_snippet(body)
            recomputed_teasers[cid] = {
                "recommended_model": m_mod.group(1).strip(),
                "preview_snippet": snippet,
                "remaining_words": rem_words,
                "unlock_highlights": m_hl.group(1).strip(),
            }

    # 3. Verify 001..220 exact continuity and uniqueness!
    nums_only = [n for n, _, _, _ in seen_numbers]
    num_counts = Counter(nums_only)
    dups = sorted(n for n, c in num_counts.items() if c > 1)
    if dups:
        errors.append(f"Duplicate playbook number(s) across volumes: {[f'{d:03d}' for d in dups]}")
    expected_seq = list(range(1, expected_total + 1))
    if nums_only != expected_seq:
        missing_nums = sorted(set(expected_seq) - set(nums_only))
        extra_nums = sorted(set(nums_only) - set(expected_seq))
        errors.append(
            f"Playbook numbering is not strictly continuous 001..{expected_total:03d} "
            f"(count={len(nums_only)}, missing={[f'{x:03d}' for x in missing_nums[:10]]}, extra={extra_nums[:10]})"
        )

    # 4. Cross-check INDEX.md rows, numbers, links, and per-volume counts
    text = index_path.read_text(encoding="utf-8")
    idx_nc = re.sub(r"```.*?```", "", text, flags=re.S)
    idx_headings = {gfm_anchor(mh.group(1).strip()) for mh in re.finditer(r"^#{1,6}\s+(.+)$", idx_nc, flags=re.M)}
    idx_headings |= set(re.findall(r'<a id="([^"]+)"></a>', idx_nc))

    links = [h.strip("<>") for h in re.findall(r"\]\(([^)\s]+)\)", idx_nc) if not h.startswith(("http://", "https://", "mailto:"))]
    for href in links:
        rel, _, anc = href.partition("#")
        target = pb / rel if rel else index_path
        if not target.exists():
            errors.append(f"INDEX.md links to a missing file: {href}")
        elif anc:
            if target == index_path:
                if anc not in idx_headings:
                    errors.append(f"INDEX.md links to a missing self-anchor: {href}")
            elif anchors.get(anc) != target.name and anc not in heading_anchors.get(target.name, set()):
                errors.append(f"INDEX.md links to a missing anchor: {href}")

    seen = Counter()
    idx_nums = []
    cur_vol, declared = None, {}
    for ln in text.splitlines():
        h = re.match(r"^## Vol \d\d\b.*\(`playbooks/([^`]+\.md)` — (\d+) Playbooks\)", ln)
        if h:
            cur_vol, declared[h.group(1)] = h.group(1), int(h.group(2))
            continue
        m = re.match(r"^\| (\d{3}) \| (.+?) \|", ln)
        if not m or cur_vol is None:
            continue
        num, cell = m.group(1), m.group(2).strip()
        idx_nums.append(int(num))
        lm = re.fullmatch(r"\[`([a-z0-9-]+)`\]\(([^)#]+)#([a-z0-9-]+)\)", cell)
        if not lm:
            errors.append(f"INDEX.md row {num}: Case ID is not linked to its playbook section ({cell[:60]})")
            continue
        cid, linked_file, anc = lm.groups()
        if cid != anc:
            errors.append(f"INDEX.md row {num}: link text {cid} points to #{anc}")
        if linked_file != cur_vol or anchors.get(cid) != cur_vol:
            errors.append(f"INDEX.md row {num}: {cid} is listed under {cur_vol}, links to {linked_file}, lives in {anchors.get(cid, 'no volume')}")
        seen[cid] += 1

    if idx_nums != expected_seq:
        errors.append(f"INDEX.md row numbers do not match continuous 001..{expected_total:03d} (got {len(idx_nums)} rows)")
    errors += [f"INDEX.md lists {cid} {n} times" for cid, n in seen.items() if n > 1]
    errors += [f"{vol}#{cid} has no INDEX.md row" for cid, vol in anchors.items() if cid not in seen]
    errors += [f"INDEX.md header says {vol} has {n} playbooks, the volume has {per_vol.get(vol, 0)}"
               for vol, n in declared.items() if per_vol.get(vol, 0) != n]
    errors += [f"{vol} has no '## Vol' section in INDEX.md" for vol in per_vol if vol not in declared]

    # 5. Cross-check exact equality against data/skill_teasers.json!
    if set(t_map.keys()) != set(recomputed_teasers.keys()):
        only_in_teasers = sorted(set(t_map.keys()) - set(recomputed_teasers.keys()))
        only_in_vols = sorted(set(recomputed_teasers.keys()) - set(t_map.keys()))
        errors.append(
            f"skill_teasers.json keys out of sync with playbooks "
            f"(extra_in_teasers={only_in_teasers[:5]}, missing_from_teasers={only_in_vols[:5]})"
        )
    else:
        for cid, exp_t in recomputed_teasers.items():
            act_t = t_map.get(cid)
            if act_t != exp_t:
                errors.append(f"skill_teasers.json[{cid!r}] differs from recomputed playbook teaser (run sync-skill)")
                break

    summary = (
        f"OK: Audited skill pack — {len(recomputed_teasers)} playbooks (001–{expected_total:03d}) across "
        f"{len(declared)} volumes, {len(links)} INDEX links, teasers & eligibility verified (0 overlap, pure LF)."
    )
    return errors, summary


def audit_skill_index(skill_dir: Path = SKILL_SRC_DIR) -> tuple:
    """Backwards-compatible wrapper around `audit_skill_pack`."""
    data = load_data() if DATA_PATH.exists() else None
    return audit_skill_pack(data=data, skill_dir=skill_dir)


def validate_cases(data: dict) -> list:
    """Strict Schema (`data/schema.json`) + business invariant validator with exact JSON field paths (M5, H4, M9)."""
    errors = []
    if not isinstance(data, dict):
        return ["$: root dataset must be a JSON object"]

    # 1. Root required fields & types from data/schema.json
    for req_key in ("version", "updated_at", "categories", "models", "cases"):
        if req_key not in data:
            errors.append(f"$.{req_key}: missing required root property")

    if "version" in data:
        if not isinstance(data["version"], str) or not data["version"].strip():
            errors.append(f"$.version: must be a non-empty string, got {data['version']!r}")

    if "updated_at" in data:
        if not isinstance(data["updated_at"], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data["updated_at"]):
            errors.append(f"$.updated_at: must match YYYY-MM-DD, got {data['updated_at']!r}")

    # 2. Categories validation + H4 catalog_file boundary & uniqueness checks
    cats = data.get("categories")
    valid_cats = set()
    if "categories" in data:
        if not isinstance(cats, list):
            errors.append("$.categories: must be an array")
        else:
            seen_cat_ids = set()
            for i, cat in enumerate(cats):
                p = f"$.categories[{i}]"
                if not isinstance(cat, dict):
                    errors.append(f"{p}: must be an object")
                    continue
                for rk in ("id", "title_en", "title_zh", "emoji", "description", "description_en", "catalog_file"):
                    if rk not in cat or not isinstance(cat.get(rk), str) or not cat[rk].strip():
                        errors.append(f"{p}.{rk}: must be a non-empty string")
                cid = cat.get("id")
                if isinstance(cid, str):
                    if cid not in SCHEMA_CATEGORY_ENUM:
                        errors.append(f"{p}.id: unknown category {cid!r} (not in schema enum {list(SCHEMA_CATEGORY_ENUM)})")
                    elif cid in seen_cat_ids:
                        errors.append(f"{p}.id: duplicate category definition {cid!r}")
                    else:
                        seen_cat_ids.add(cid)
                        valid_cats.add(cid)
            if seen_cat_ids and seen_cat_ids != set(SCHEMA_CATEGORY_ENUM):
                missing_c = sorted(set(SCHEMA_CATEGORY_ENUM) - seen_cat_ids)
                if missing_c:
                    errors.append(f"$.categories: missing required schema categories {missing_c}")
            errors.extend(validate_category_catalog_targets(cats))

    # 3. Models validation
    models = data.get("models")
    if "models" in data:
        if not isinstance(models, list):
            errors.append("$.models: must be an array")
        else:
            seen_models = set()
            for i, m in enumerate(models):
                p = f"$.models[{i}]"
                if not isinstance(m, dict):
                    errors.append(f"{p}: must be an object")
                    continue
                for rk in ("id", "name", "released", "positioning", "positioning_en"):
                    if rk not in m or not isinstance(m.get(rk), str) or not m[rk].strip():
                        errors.append(f"{p}.{rk}: must be a non-empty string")
                mid = m.get("id")
                if isinstance(mid, str):
                    if mid not in VALID_MODELS:
                        errors.append(f"{p}.id: invalid model {mid!r} (expected one of {sorted(VALID_MODELS)})")
                    elif mid in seen_models:
                        errors.append(f"{p}.id: duplicate model definition {mid!r}")
                    else:
                        seen_models.add(mid)
            if seen_models != VALID_MODELS:
                errors.append(f"$.models: must define all 4 models {sorted(VALID_MODELS)}, got {sorted(seen_models)}")

    # 4. Prompts doc integrity & anchors
    prompt_anchors = set()
    parsed_prompts = {}
    if PROMPTS_DOC.exists():
        ptxt = PROMPTS_DOC.read_text(encoding="utf-8")
        raw_ancs = re.findall(r'<a id="([^"]+)"></a>', ptxt)
        dup_ancs = [a for a, n in Counter(raw_ancs).items() if n > 1]
        for da in dup_ancs:
            errors.append(f"prompts/community-prompts.md: duplicate anchor #{da}")
        prompt_anchors = set(raw_ancs)
        parsed_prompts, p_errs = parse_prompts_doc_text(ptxt)
        errors.extend(p_errs)

    # 5. Cases array validation
    cases = data.get("cases")
    if "cases" not in data:
        return errors
    if not isinstance(cases, list):
        errors.append("$.cases: must be an array")
        return errors

    seen_ids = set()
    seen_norm_urls = {}
    seen_status_ids = {}
    dir_cache = {}

    for idx, c in enumerate(cases):
        p = f"$.cases[{idx}]"
        if not isinstance(c, dict):
            errors.append(f"{p}: must be an object")
            continue

        for req_k in ("id", "title", "url", "models", "primary_model", "category", "description", "description_en", "featured"):
            if req_k not in c:
                errors.append(f"{p}.{req_k}: missing required property")

        raw_id = c.get("id")
        if not isinstance(raw_id, str) or not re.fullmatch(r"[a-z0-9-]+", raw_id):
            errors.append(f"{p}.id: must be a lowercase slug string matching ^[a-z0-9-]+$, got {raw_id!r}")
            cid_label = f"#{idx}"
        else:
            cid_label = raw_id
            if raw_id in seen_ids:
                errors.append(f"{p}.id ({cid_label}): duplicate case id {raw_id!r}")
            seen_ids.add(raw_id)

        title = c.get("title")
        if not isinstance(title, str) or len(title.strip()) < 2:
            errors.append(f"{p}.title ({cid_label}): must be a string of minLength 2, got {title!r}")

        url = c.get("url")
        if not is_safe_url(url, purpose="external_nav"):
            errors.append(f"{p}.url ({cid_label}): invalid external http(s) URL {url!r}")
        else:
            norm_u = normalize_url_for_dedup(url, keep_fragment=False)
            if norm_u in seen_norm_urls:
                errors.append(f"{p}.url ({cid_label}): duplicate normalized URL with {seen_norm_urls[norm_u]} ({url!r})")
            else:
                seen_norm_urls[norm_u] = cid_label
            sid = extract_x_status_id(url)
            if sid:
                if sid in seen_status_ids:
                    errors.append(f"{p}.url ({cid_label}): duplicate X status ID {sid} with {seen_status_ids[sid]}")
                else:
                    seen_status_ids[sid] = cid_label

        if "author" in c and c["author"] is not None:
            author = c["author"]
            if not isinstance(author, str):
                errors.append(f"{p}.author ({cid_label}): must be a string, got {author!r}")
            elif author:
                author_clean = author.lstrip("@")
                if not _AUTHOR_RE.match(author_clean):
                    errors.append(f"{p}.author ({cid_label}): invalid handle {author!r} (expected 1-15 ASCII letters, digits, or _)")

        if "credited_creator" in c and c["credited_creator"] is not None:
            if not isinstance(c["credited_creator"], str) or not c["credited_creator"].strip():
                errors.append(f"{p}.credited_creator ({cid_label}): must be a non-empty string or null")

        cat_val = c.get("category")
        if not isinstance(cat_val, str) or cat_val not in SCHEMA_CATEGORY_ENUM or (valid_cats and cat_val not in valid_cats):
            errors.append(f"{p}.category ({cid_label}): invalid category {cat_val!r}")

        models_val = c.get("models")
        if not isinstance(models_val, list) or len(models_val) < 1:
            errors.append(f"{p}.models ({cid_label}): must be a non-empty array")
        else:
            for j, m in enumerate(models_val):
                if not isinstance(m, str) or m not in VALID_MODELS:
                    errors.append(f"{p}.models[{j}] ({cid_label}): invalid model {m!r}")
            if len(set(models_val)) != len(models_val):
                errors.append(f"{p}.models ({cid_label}): duplicate model entries in {models_val!r}")

        pm = c.get("primary_model")
        if not isinstance(pm, str) or pm not in VALID_MODELS:
            errors.append(f"{p}.primary_model ({cid_label}): invalid primary_model {pm!r}")
        elif isinstance(models_val, list) and pm not in models_val:
            errors.append(f"{p}.primary_model ({cid_label}): {pm!r} must be included in models[]")

        desc = c.get("description")
        if not isinstance(desc, str) or len(desc.strip()) < 6:
            errors.append(f"{p}.description ({cid_label}): must be a string of minLength 6, got {desc!r}")

        desc_en = c.get("description_en")
        if not isinstance(desc_en, str) or len(desc_en.strip()) < 10:
            errors.append(f"{p}.description_en ({cid_label}): must be a string of minLength 10, got {desc_en!r}")
        elif re.search(r"[\u4e00-\u9fff]", desc_en):
            errors.append(f"{p}.description_en ({cid_label}): must not contain untranslated CJK characters")

        if "tech_stack" in c and c["tech_stack"] is not None:
            ts = c["tech_stack"]
            if not isinstance(ts, list):
                errors.append(f"{p}.tech_stack ({cid_label}): must be an array of strings, got {type(ts).__name__}")
            else:
                for j, tag in enumerate(ts):
                    if not isinstance(tag, str) or not tag.strip():
                        errors.append(f"{p}.tech_stack[{j}] ({cid_label}): must be a non-empty string, got {tag!r}")

        if not isinstance(c.get("featured"), bool):
            errors.append(f"{p}.featured ({cid_label}): must be a boolean, got {c.get('featured')!r}")

        if "date" in c and c["date"] is not None:
            if not isinstance(c["date"], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c["date"]):
                errors.append(f"{p}.date ({cid_label}): must be YYYY-MM-DD or null, got {c['date']!r}")

        # External navigation URLs (demo_url & repo_url must NOT accept local assets/!)
        for ext_field in ("demo_url", "repo_url"):
            val = c.get(ext_field)
            if val is not None:
                if not isinstance(val, str) or not val.strip() or not is_safe_url(val, purpose="external_nav"):
                    errors.append(f"{p}.{ext_field} ({cid_label}): must be a valid external http(s) URL or null, got {val!r}")

        if "demo_kind" in c and c["demo_kind"] is not None:
            if not isinstance(c["demo_kind"], str) or c["demo_kind"] not in VALID_DEMO_KINDS:
                errors.append(f"{p}.demo_kind ({cid_label}): must be one of {sorted(VALID_DEMO_KINDS)}, got {c['demo_kind']!r}")

        if "repo_kind" in c and c["repo_kind"] is not None:
            if not isinstance(c["repo_kind"], str) or c["repo_kind"] not in VALID_REPO_KINDS:
                errors.append(f"{p}.repo_kind ({cid_label}): must be one of {sorted(VALID_REPO_KINDS)}, got {c['repo_kind']!r}")

        # Media URLs (http(s) OR verified exact-case local `assets/...`)
        prev = c.get("preview_url")
        if not isinstance(prev, str) or not prev.strip():
            errors.append(f"{p}.preview_url ({cid_label}): missing preview_url")
        elif not is_safe_url(prev, purpose="remote_media"):
            errors.append(f"{p}.preview_url ({cid_label}): invalid media URL {prev!r}")
        elif prev.startswith("assets/") and not _path_exists_exact_case(ROOT, prev, set(), dir_cache):
            errors.append(f"{p}.preview_url ({cid_label}): missing or case-mismatched local asset {prev!r}")

        vid = c.get("video_url")
        if vid is not None:
            if not isinstance(vid, str) or not vid.strip() or not is_safe_url(vid, purpose="remote_media"):
                errors.append(f"{p}.video_url ({cid_label}): invalid video_url {vid!r}")
            elif vid.startswith("assets/") and not _path_exists_exact_case(ROOT, vid, set(), dir_cache):
                errors.append(f"{p}.video_url ({cid_label}): missing or case-mismatched local asset {vid!r}")

        pid = c.get("prompt_id")
        if pid is not None:
            if not isinstance(pid, str) or not pid.strip() or pid.startswith("sec-"):
                errors.append(f"{p}.prompt_id ({cid_label}): invalid prompt_id {pid!r}")
            elif PROMPTS_DOC.exists():
                if pid not in prompt_anchors:
                    errors.append(f"{p}.prompt_id ({cid_label}): broken #{pid} (not found in prompts/community-prompts.md)")
                elif pid not in parsed_prompts:
                    errors.append(f"{p}.prompt_id ({cid_label}): unparseable prompt block #{pid}")

    # Verify every prompt entry in prompts/community-prompts.md is linked by at least one case in cases.json
    if PROMPTS_DOC.exists() and parsed_prompts:
        linked_pids = {c.get("prompt_id") for c in cases if isinstance(c, dict) and c.get("prompt_id")}
        orphan_pids = sorted(set(parsed_prompts.keys()) - linked_pids)
        for op in orphan_pids:
            errors.append(f"prompts/community-prompts.md#{op}: orphan prompt entry not linked by any case in data/cases.json")

    return errors


def validate_release_config(teasers_data: dict = None) -> list:
    """M7 strict pre-deployment gate (`--release`) checking Pages path, blob path & normalized checkout channels."""
    td = teasers_data if teasers_data is not None else load_teasers()
    cfg = (td or {}).get("config") or {}
    norm = normalize_checkout_channels(cfg)
    if not norm["enabled"]:
        return []

    problems = []
    pages_base = str(cfg.get("github_pages_base") or "").strip()
    if not is_valid_pages_prompts_url(pages_base):
        problems.append(
            f"config.github_pages_base is {pages_base!r} — must be full https://<host>[/<repo>]/prompts.html (no query/fragment; bare root URLs are rejected)"
        )

    blob_base = str(cfg.get("repo_blob_base") or "").strip()
    if not is_valid_repo_blob_base(blob_base):
        problems.append(
            f"config.repo_blob_base is {blob_base!r} — must be https://github.com/<owner>/<repo>/blob/<ref>/ (with trailing '/' and branch/ref)"
        )

    for ch in norm["channels"]:
        if ch["status"] in ("placeholder", "invalid"):
            problems.append(
                f"config.{ch['key']} is {ch['status']} ({ch['url']!r}); set a live https:// URL or \"\"/null to disable that channel"
            )

    if len(norm["active"]) == 0:
        problems.append(
            "No active checkout channel configured while config.enabled=true — configure at least one live https:// checkout URL or set config.enabled=false"
        )
    return problems


def _resolve_repo_rel_posix_preserve_case(base_dir: Path, rel_path: str) -> str:
    """Resolve `rel_path` relative to `base_dir` into a case-preserved repo-relative POSIX path, or '' if outside ROOT."""
    if not isinstance(rel_path, str) or not rel_path or "\\" in rel_path or "\x00" in rel_path:
        return ""
    decoded = unquote(rel_path)
    if "\\" in decoded or "\x00" in decoded or decoded.startswith("/"):
        return ""
    try:
        base_rel = base_dir.resolve().relative_to(ROOT.resolve())
    except ValueError:
        return ""
    stack = [seg for seg in base_rel.parts if seg not in ("", ".")]
    for seg in decoded.split("/"):
        if seg in ("", "."):
            continue
        if seg == "..":
            if not stack:
                return ""  # escapes above ROOT!
            stack.pop()
        else:
            stack.append(seg)
    return "/".join(stack)


def is_allowed_public_relpath(rel_posix: str) -> bool:
    """True only for public publishable repo paths (blocks pro-product/, *.zip, .git/, dotfiles, backups, scripts/)."""
    if not rel_posix or "\\" in rel_posix:
        return False
    parts = rel_posix.split("/")
    if any(not p or p in (".", "..") or p.startswith(".") for p in parts):
        return False
    low = rel_posix.lower()
    if low == "pro-product" or low.startswith("pro-product/") or low.endswith(".zip") or low.endswith(".bak"):
        return False
    if rel_posix in PUBLIC_DOC_ROOT_FILES or rel_posix in PUBLIC_DOC_DATA_FILES:
        return True
    if any(rel_posix.startswith(pfx) for pfx in PUBLIC_DOC_DIR_PREFIXES):
        return True
    return False


def _path_exists_exact_case(base_dir: Path, rel_path: str, pending_exact_posix: set, dir_cache: dict) -> bool:
    """M6 exact-case checker across BOTH pending in-memory outputs (case-sensitive POSIX strings!) and disk."""
    cand_posix = _resolve_repo_rel_posix_preserve_case(base_dir, rel_path)
    if not cand_posix:
        return False
    if not is_allowed_public_relpath(cand_posix):
        return False
    if cand_posix in pending_exact_posix:
        return True

    parts = cand_posix.split("/")
    cur = ROOT
    for seg in parts:
        entries = dir_cache.get(cur)
        if entries is None:
            entries = set(os.listdir(cur)) if cur.is_dir() else set()
            dir_cache[cur] = entries
        if seg not in entries:
            return False
        cur = cur / seg
    return cur.is_file()


def _pending_key_to_exact_posix(p) -> str:
    """Convert a Path or relative string in `pending` to its exact-case POSIX path relative to ROOT."""
    s = str(p).replace("\\", "/")
    root_s = str(ROOT).replace("\\", "/").rstrip("/") + "/"
    if s.lower().startswith(root_s.lower()):
        rel = s[len(root_s) :]
    else:
        rel = s.lstrip("/")
    segs = [seg for seg in rel.split("/") if seg and seg != "."]
    if any(seg == ".." for seg in segs):
        return ""
    return "/".join(segs)


def audit_md_links(pending: dict = None) -> tuple:
    """M6 internal & external Markdown (links + images!) + HTML link & anchor auditor."""
    pending_raw = pending or {}
    pending_by_posix = {}
    for p, txt in pending_raw.items():
        kp = _pending_key_to_exact_posix(p)
        if kp:
            pending_by_posix[kp] = txt
    pending_exact_posix = set(pending_by_posix.keys())

    # Map canonical lowercase -> (exact_posix, Path, content)
    md_entries = {}
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT).as_posix()
        if is_allowed_public_relpath(rel):
            md_entries[rel.lower()] = (rel, p, p.read_text(encoding="utf-8"))
    for kp, txt in pending_by_posix.items():
        if kp.endswith(".md") and is_allowed_public_relpath(kp):
            md_entries[kp.lower()] = (kp, ROOT / kp, txt)

    html_entries = {}
    for name in ("index.html", "prompts.html"):
        hp = ROOT / name
        if hp.is_file():
            html_entries[name.lower()] = (name, hp, hp.read_text(encoding="utf-8"))
    for kp, txt in pending_by_posix.items():
        if kp.endswith(".html") and is_allowed_public_relpath(kp):
            html_entries[kp.lower()] = (kp, ROOT / kp, txt)

    def get_md_anchors(txt: str):
        txt_nc = re.sub(r"^(`{3,}).*?^\1[ \t]*$", "", txt, flags=re.M | re.S)
        ancs = set(re.findall(r'<a id="([^"]+)"></a>', txt_nc))
        for mh in re.finditer(r"^#{1,6}\s+(.+)$", txt_nc, flags=re.M):
            h = mh.group(1).strip()
            h = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", h)
            h = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", h).strip()
            ancs.add(gfm_anchor(h))
        return ancs, txt_nc

    def parse_html_doc(txt: str):
        no_comments = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
        script_srcs = [m.group(1).strip() for m in re.finditer(r'<script\b[^>]*\bsrc="([^"]+)"', no_comments, flags=re.I)]
        markup = re.sub(r"<script\b[^>]*>.*?</script>", "", no_comments, flags=re.S | re.I)
        markup = re.sub(r"<style\b[^>]*>.*?</style>", "", markup, flags=re.S | re.I)
        ancs = set(re.findall(r'\bid="([^"]+)"', markup))
        hrefs = script_srcs + [m.group(1).strip() for m in re.finditer(r'(?:href|src|data-md-path)="([^"]+)"', markup)]
        return ancs, hrefs

    md_map = {rel_low: (exact_rel, p, *get_md_anchors(txt)) for rel_low, (exact_rel, p, txt) in sorted(md_entries.items())}
    html_map = {rel_low: (exact_rel, p, *parse_html_doc(txt)) for rel_low, (exact_rel, p, txt) in sorted(html_entries.items())}

    dir_cache = {}
    link_errors = []
    links_checked = 0

    def clean_md_target(raw_target: str) -> str:
        t = raw_target.strip()
        if t.startswith("<") and ">" in t:
            return t[1 : t.index(">")].strip()
        # Strip optional Markdown link title: `path/to/file.md "Title"`
        m_title = re.match(r'^([^\s]+)\s+(?:"[^"]*"|\'[^\']*\'|\([^)]*\))$', t)
        return m_title.group(1) if m_title else t

    def check_href(src_rel: str, src_path: Path, href: str, is_md: bool = False):
        nonlocal links_checked
        if is_md:
            href = clean_md_target(href)
        elif href.startswith("<") and href.endswith(">"):
            href = href[1:-1].strip()
        if not href or href == "#":
            return
        if href.startswith(("mailto:", "data:")):
            return
        if href.startswith(("http://", "https://")):
            links_checked += 1
            if not is_safe_url(href, purpose="external_nav"):
                link_errors.append(f"[{src_rel}] Malformed or unsafe external URL: {href!r}")
            return
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href):
            links_checked += 1
            link_errors.append(f"[{src_rel}] Unsafe link scheme: {href}")
            return

        links_checked += 1
        rel_f, anc = href.split("#", 1) if "#" in href else (href, None)
        rel_f = rel_f.split("?", 1)[0]
        if rel_f:
            cand_posix = _resolve_repo_rel_posix_preserve_case(src_path.parent, rel_f)
            if not cand_posix or not is_allowed_public_relpath(cand_posix):
                link_errors.append(f"[{src_rel}] Forbidden, private, or out-of-bounds target: {href}")
                return
            if not _path_exists_exact_case(src_path.parent, rel_f, pending_exact_posix, dir_cache):
                link_errors.append(f"[{src_rel}] Missing or case-mismatched target file: {href}")
                return
            target_low = cand_posix.lower()
        else:
            target_low = src_rel.lower()

        if anc:
            if target_low in md_map and anc not in md_map[target_low][2]:
                link_errors.append(f"[{src_rel}] Missing anchor target: {href}")
            elif target_low in html_map and anc not in html_map[target_low][2]:
                link_errors.append(f"[{src_rel}] Missing HTML id anchor target: {href}")

    # Audit BOTH Markdown links `[label](url)` AND Markdown images `![alt](url)` + inline HTML `href`/`src`!
    md_link_or_img_re = re.compile(r"!?\[(?:\\.|[^\]])*\]\(([^)]+)\)")
    for _, (src_rel, p, _, txt_nc) in md_map.items():
        for ml in md_link_or_img_re.finditer(txt_nc):
            check_href(src_rel, p, ml.group(1), is_md=True)
        for mh in re.finditer(r'(?:href|src)="([^"]+)"', txt_nc):
            check_href(src_rel, p, mh.group(1), is_md=False)

    for _, (src_rel, p, _, html_hrefs) in html_map.items():
        for href in html_hrefs:
            check_href(src_rel, p, href, is_md=False)

    return link_errors, links_checked, len(md_map) + len(html_map)


def _report(title: str, unit: str, problems: list) -> bool:
    if problems:
        print(f"{title} with {len(problems)} {unit}:")
        for e in problems[:30]:
            print(f"  - {e}")
    return bool(problems)


def run_checks(data: dict, pending: dict = None, release: bool = False, teasers_data: dict = None) -> int:
    """Run full validation suite: Schema + H4 catalog boundaries + M6 exact-case links + H5 skill pack + M7 release gate."""
    if _report("VALIDATION FAILED", "error(s)", validate_cases(data)):
        return 1

    td = teasers_data if teasers_data is not None else load_teasers()
    if release and _report("RELEASE CONFIG CHECK FAILED", "placeholder/config issue(s)", validate_release_config(td)):
        return 1

    link_errors, links_checked, n_files = audit_md_links(pending)
    if _report("LINK AUDIT FAILED", "broken/forbidden link(s)", link_errors):
        return 1
    if n_files:
        print(f"OK: Audited {links_checked} Markdown/image/HTML/external links across {n_files} files (0 broken, exact case).")

    skill_errors, skill_summary = audit_skill_pack(data=data, teasers_data=td)
    if _report("SKILL PACK AUDIT FAILED", "problem(s)", skill_errors):
        return 1
    print(skill_summary or f"SKIP: {SKILL_SRC_DIR.relative_to(ROOT)} not present (gitignored); skill pack audit skipped.")

    ms = compute_media_breakdown(data.get("cases", []))
    n_cats = len({c["id"] for c in data.get("categories", [])})
    print(
        f"OK: Validated {ms['total']} cases across {n_cats} categories and {len(VALID_MODELS)} models "
        f"({ms['custom_thumbnails']} thumbnails, {ms['video_streams']} videos, {ms['banner_only']} banner-only, 0 duplicates)."
    )
    if release:
        print("OK: Release gate passed — GitHub Pages URLs and checkout links are production-ready.")
    else:
        rel_issues = validate_release_config(td)
        if rel_issues:
            print(f"NOTE: Local dev config active ({len(rel_issues)} deployment placeholder(s) in data/skill_teasers.json; run with --release before publishing).")
    return 0


def cmd_validate(args) -> int:
    return run_checks(load_data(), release=bool(getattr(args, "release", False)))


def build_outputs(data: dict, teasers_data: dict = None) -> dict:
    """Render all 14 public generated artifacts in memory after validating H4 output boundaries."""
    td = teasers_data if teasers_data is not None else load_teasers()
    cat_files = build_catalog_files(data, teasers_data=td)
    outputs = {
        README_ZH_PATH: build_visual_readme(data, lang="zh", teasers_data=td),
        README_EN_PATH: build_visual_readme(data, lang="en", teasers_data=td),
    }
    outputs.update(cat_files)
    outputs[JS_BUNDLE_PATH] = render_js_bundle(data, teasers_data=td)
    outputs[PROMPTS_JS_PATH] = render_prompts_js_bundle()
    outputs[TEASERS_JS_PATH] = render_teasers_js_bundle(data, teasers_data=td)
    if len(outputs) != EXPECTED_TOTAL_BUILD_OUTPUTS:
        raise ValueError(f"Expected {EXPECTED_TOTAL_BUILD_OUTPUTS} generated outputs, got {len(outputs)}")
    return outputs


def gated_build(
    data: dict,
    save_dataset: bool = False,
    release: bool = False,
    teasers_data: dict = None,
    _replace_fn=os.replace,
) -> int:
    """Validate -> render in memory -> audit rendered links -> commit all files atomically with rollback (H4, L4)."""
    td = teasers_data if teasers_data is not None else load_teasers()
    if _report("VALIDATION FAILED", "error(s)", validate_cases(data)):
        print(BUILD_ABORTED)
        return 1
    if release and _report("RELEASE CONFIG CHECK FAILED", "placeholder/config issue(s)", validate_release_config(td)):
        print(BUILD_ABORTED)
        return 1
    try:
        outputs = build_outputs(data, teasers_data=td)
    except Exception as exc:
        print(f"BUILD OUTPUT VALIDATION FAILED:\n  - {exc}")
        print(BUILD_ABORTED)
        return 1

    if run_checks(data, pending=outputs, release=release, teasers_data=td):
        print(BUILD_ABORTED)
        return 1

    batch_writes = dict(outputs)
    if save_dataset:
        batch_writes[DATA_PATH] = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    try:
        commit_files_atomic(batch_writes, _replace_fn=_replace_fn)
    except Exception as exc:
        print(f"ATOMIC COMMIT FAILED (rolled back cleanly): {exc}")
        print(BUILD_ABORTED)
        return 1

    n_catalog = len(outputs) - 5
    print(f"Built visual README.md (EN), README.zh-CN.md (ZH), {n_catalog} visual catalog files, data/cases.js, data/prompts.js, and data/teasers.js.")
    return 0


def cmd_build(args) -> int:
    return gated_build(load_data(), release=bool(getattr(args, "release", False)))


def cmd_stats(args) -> int:
    data = load_data()
    cases = data["cases"]
    by_primary = Counter(c["primary_model"] for c in cases)
    by_part = Counter(m for c in cases for m in c.get("models", []))
    by_cat = Counter(c["category"] for c in cases)
    feat = sum(1 for c in cases if c.get("featured"))
    playable = sum(1 for c in cases if is_playable_demo(c))
    benchmarks = sum(1 for c in cases if c.get("demo_url") and c.get("demo_kind") == "benchmark")
    hubs = sum(1 for c in cases if c.get("demo_url") and c.get("demo_kind") == "hub")
    direct_repos = sum(1 for c in cases if is_direct_repo(c))
    shared_repos = sum(1 for c in cases if c.get("repo_url") and c.get("repo_kind") == "shared_tool")
    ms = compute_media_breakdown(cases)
    prompts_map = parse_prompts_bundle()
    prompt_refs = sum(1 for c in cases if c.get("prompt_id"))
    prompt_distinct = count_distinct_prompt_bodies(prompts_map)

    print("=" * 66)
    print(f"Awesome Gemini Dataset Statistics (v{data['version']} · {data['updated_at']})")
    print("=" * 66)
    print(f"Total Unique Cases        : {len(cases)}")
    print(f"Work Thumbnails           : {ms['custom_thumbnails']} (+ {ms['video_with_banner']} video-with-banner + {ms['banner_only']} banner-only = {ms['total']})")
    print(f"Direct Video Streams      : {ms['video_streams']} ({ms['video_streams']*100/len(cases):.1f}%)")
    print(f"Featured on README        : {feat}")
    print(f"Live Playable Demos       : {playable} (plus {benchmarks} benchmark leaderboards, {hubs} demo hubs)")
    print(f"Open-Source Repos         : {direct_repos} direct (plus {shared_repos} shared skill/tool repos)")
    print(f"Free Public Prompts       : {prompt_refs} case references ({prompt_distinct} distinct prompt texts)")
    print("\nBy Model (Primary / Participating):")
    for m in data["models"]:
        mid = m["id"]
        print(f"  - Gemini 4 {mid:<10}: {by_primary[mid]:>4} primary  |  {by_part[mid]:>4} participating")
    print("\nBy Category:")
    for cat in data["categories"]:
        cid = cat["id"]
        print(f"  - {cat['title_zh']:<18} ({cid:<20}): {by_cat[cid]:>4}")
    print("=" * 66)
    return 0


def cmd_search(args) -> int:
    data = load_data()
    q = (args.query or "").lower()
    results = []
    for c in data["cases"]:
        if args.model and args.model.capitalize() not in c["models"]:
            continue
        if args.category and c["category"] != args.category:
            continue
        if args.playable and not (is_playable_demo(c) or is_direct_repo(c)):
            continue
        haystack = " ".join([
            c["id"], c["title"], c["description"], c.get("description_en", ""), c.get("author", ""),
            " ".join(c.get("tech_stack", []))
        ]).lower()
        if q in haystack:
            results.append(c)

    print(f"Found {len(results)} matching case(s):")
    for c in results[:args.limit]:
        demo_tag = f" [Demo: {c['demo_url']}]" if is_playable_demo(c) else ""
        print(f"  • [{'/'.join(c['models'])} | {c['category']}] {c['title']} (@{c.get('author','?')})")
        print(f"    {c['description']}")
        print(f"    URL: {c['url']}{demo_tag}")
    if len(results) > args.limit:
        print(f"  ... and {len(results) - args.limit} more (use --limit to view more).")
    return 0


def cmd_add(args) -> int:
    """Validate candidate case through `validate_cases` with exact JSON paths; zero disk writes on failure (M5)."""
    data = load_data()
    raw_title = args.title if isinstance(args.title, str) else ""
    title_clean = raw_title.strip()
    slug = re.sub(r"[^a-z0-9]+", "-", title_clean.lower()).strip("-")[:60]
    models = [m.strip().capitalize() for m in (args.models or "").split(",") if m.strip()]
    primary_m = models[0] if models else ""
    explicit_id = getattr(args, "id", None)
    cand_id = explicit_id if explicit_id is not None else (f"{primary_m.lower()}-{slug}" if (primary_m and slug) else slug)

    tech = [t.strip() for t in (args.tech or "").split(",") if t.strip()]
    desc = (args.desc or "").strip()
    if desc and not desc.endswith(("。", "！", ".")):
        desc += "。"
    raw_desc_en = getattr(args, "desc_en", None)
    if isinstance(raw_desc_en, str) and raw_desc_en.strip():
        desc_en = raw_desc_en.strip()
        if not desc_en.endswith((".", "!")):
            desc_en += "."
    else:
        m_lbl = "/".join(models) if models else "Gemini 4"
        t_lbl = f" ({', '.join(tech[:3])})" if tech else ""
        desc_en = f"Interactive {title_clean or 'showcase'} created with Gemini 4 {m_lbl}{t_lbl}."

    new_case = {
        "id": cand_id,
        "title": title_clean,
        "url": (args.url or "").strip(),
        "author": (args.author or "").lstrip("@").strip(),
        "models": models,
        "primary_model": primary_m,
        "category": (args.category or "").strip(),
        "description": desc,
        "description_en": desc_en,
        "tech_stack": tech,
        "demo_url": args.demo.strip() if args.demo else None,
        "repo_url": args.repo.strip() if args.repo else None,
        "preview_url": args.preview.strip() if args.preview else "assets/banner.svg",
        "video_url": args.video.strip() if args.video else None,
        "prompt_id": args.prompt_id.strip() if args.prompt_id else None,
        "featured": bool(args.featured),
        "date": str(date.today()),
    }
    data["cases"].append(new_case)
    data["updated_at"] = str(date.today())
    rc = gated_build(data, save_dataset=True)
    print(f"Added case '{new_case['id']}' to data/cases.json." if rc == 0 else "Case not added: data/cases.json was not changed.")
    return rc


def package_skill_archive(
    skill_dir: Path = SKILL_SRC_DIR,
    out_zip: Path = None,
    data: dict = None,
    teasers_data: dict = None,
    audit_data: dict = None,
    _replace_fn=os.replace,
) -> tuple:
    """H5 atomic, manifest-pinned, CRC & SHA-256 verified ZIP builder.

    Never deletes legacy v1 archives and never touches an existing valid `out_zip` if any gate or write fails!
    Returns `(rc, sha256_hex_or_err)`.
    """
    if not skill_dir.exists():
        msg = f"Skill directory not found at {skill_dir}"
        print(f"PACKAGE SKILL FAILED: {msg}")
        return 1, msg

    if out_zip is None:
        out_zip = ROOT / "pro-product" / "gemini-masterpiece-skill-v2.0.zip"
    if data is None:
        data = load_data()

    errors, summary = audit_skill_pack(
        data=data,
        skill_dir=skill_dir,
        teasers_data=teasers_data,
        audit_data=audit_data,
    )
    if _report("SKILL PACK GATE FAILED", "problem(s)", errors):
        print("Package aborted: existing buyer ZIP was not modified.")
        return 1, "gate_failed"
    if summary:
        print(summary)

    # Compute source file hashes & verify LF before building temp archive
    expected_hashes = {}
    for rel in SKILL_DELIVERY_MANIFEST:
        src_p = skill_dir / rel
        raw_bytes = src_p.read_bytes()
        if b"\r" in raw_bytes:
            print(f"PACKAGE SKILL FAILED: CRLF detected in {rel}")
            return 1, "crlf_detected"
        arc_name = f"gemini-masterpiece/{rel}"
        expected_hashes[arc_name] = hashlib.sha256(raw_bytes).hexdigest()

    out_zip.parent.mkdir(parents=True, exist_ok=True)
    tmp_zip = _unique_tmp_path(out_zip)
    try:
        with zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for rel in SKILL_DELIVERY_MANIFEST:
                src_p = skill_dir / rel
                arc_name = f"gemini-masterpiece/{rel}"
                # Deterministic clean ZipInfo metadata (0644 perms, no host UID leaks)
                zinfo = zipfile.ZipInfo(filename=arc_name, date_time=(2026, 12, 1, 0, 0, 0))
                zinfo.compress_type = zipfile.ZIP_DEFLATED
                zinfo.external_attr = 0o644 << 16
                zf.writestr(zinfo, src_p.read_bytes())

        # Verify temp ZIP integrity: CRC check, exact manifest list, zero CR bytes, and per-file SHA-256!
        with zipfile.ZipFile(tmp_zip, "r") as zf_check:
            bad_crc = zf_check.testzip()
            if bad_crc is not None:
                raise RuntimeError(f"ZIP CRC check failed on {bad_crc}")
            names = zf_check.namelist()
            if names != [f"gemini-masterpiece/{r}" for r in SKILL_DELIVERY_MANIFEST]:
                raise RuntimeError(f"Archive entry list mismatch: {names}")
            for arc_name, exp_sha in expected_hashes.items():
                content = zf_check.read(arc_name)
                if b"\r" in content:
                    raise RuntimeError(f"CR byte found inside packaged {arc_name}")
                act_sha = hashlib.sha256(content).hexdigest()
                if act_sha != exp_sha:
                    raise RuntimeError(f"SHA-256 mismatch inside ZIP for {arc_name}: {act_sha} != {exp_sha}")

        _replace_fn(tmp_zip, out_zip)
        final_sha = hashlib.sha256(out_zip.read_bytes()).hexdigest()
        print(
            f"Packaged {len(SKILL_DELIVERY_MANIFEST)} verified files into {out_zip} "
            f"({out_zip.stat().st_size:,} B · SHA-256: {final_sha})."
        )
        return 0, final_sha
    except Exception as exc:
        print(f"PACKAGE SKILL FAILED (previous ZIP preserved untouched): {exc}")
        return 1, str(exc)
    finally:
        if tmp_zip.exists():
            try:
                tmp_zip.unlink()
            except OSError:
                pass


def cmd_package_skill(args) -> int:
    rc, _ = package_skill_archive()
    return rc


def cmd_sync_skill(args) -> int:
    """Sync playbooks/INDEX.md and data/skill_teasers.json from 01..06 volumes behind strict H5 & H1 checks."""
    pb_dir = SKILL_SRC_DIR / "playbooks"
    index_path = pb_dir / "INDEX.md"
    if not pb_dir.exists():
        print(f"Error: skill playbooks directory not found at {pb_dir}")
        return 1

    data = load_data()
    cases_by_id = {c["id"]: c for c in data["cases"]}
    audit = load_thread_audit()
    checked_audit = audit.get("checked") or {}

    if index_path.exists():
        old_idx = index_path.read_text(encoding="utf-8")
        old_idx = old_idx.replace("read ~16 lines", "read ~18 lines")
        m_v1 = re.search(r"^## Vol 01\b", old_idx, flags=re.M)
        preamble = old_idx[: m_v1.start()].rstrip() if m_v1 else "# Master Playbook Index — 220 Reverse-Engineered Gemini 4 Masterpieces"
    else:
        preamble = "# Master Playbook Index — 220 Reverse-Engineered Gemini 4 Masterpieces"

    idx_lines = [preamble, ""]
    new_teasers = {}
    seen_nums = []
    seen_cids = set()

    for fname, vlabel in SKILL_VOLUME_TITLES:
        vp = pb_dir / fname
        if not vp.exists():
            print(f"Error: missing volume {vp}")
            return 1
        vtxt = vp.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
        raw_aids = re.findall(r'^<a id="([^"]+)"></a>\s*$', vtxt, flags=re.M)
        raw_heads = re.findall(r"^## (\d{3})\.\s+", vtxt, flags=re.M)
        blocks = list(_PLAYBOOK_BLOCK_RE.finditer(vtxt))
        if len(blocks) != len(raw_aids) or len(blocks) != len(raw_heads):
            print(
                f"SYNC FAILED: {fname} has {len(blocks)} valid blocks vs {len(raw_aids)} anchors / {len(raw_heads)} headings (broken fence?)"
            )
            return 1

        idx_lines.extend([
            f"## {vlabel} (`playbooks/{fname}` — {len(blocks)} Playbooks)",
            "",
            "| # | Case ID | Title | Model | Core Engineering Modules |",
            "| :---: | :--- | :--- | :--- | :--- |",
        ])
        for m in blocks:
            cid, num, title, meta, _ticks, body = m.groups()
            seen_nums.append(int(num))
            if cid in seen_cids:
                print(f"SYNC FAILED: duplicate playbook Case ID {cid}")
                return 1
            seen_cids.add(cid)
            if cid not in cases_by_id:
                print(f"SYNC FAILED: playbook {num} ({cid}) does not exist in data/cases.json")
                return 1
            if cases_by_id[cid].get("prompt_id"):
                print(f"SYNC FAILED: playbook {num} ({cid}) overlaps with free prompt_id={cases_by_id[cid]['prompt_id']}")
                return 1
            aud = checked_audit.get(cid) or {}
            if aud.get("has_public_prompt") or (aud.get("creator_public_prompt") or "").strip():
                print(f"SYNC FAILED: playbook {num} ({cid}) is flagged has_public_prompt in x_thread_audit.json")
                return 1
            if aud.get("attribution_status") == "paraphrased_pending_creator_confirmation":
                print(f"SYNC FAILED: playbook {num} ({cid}) has pending attribution and cannot be in paid pack")
                return 1

            m_mod = re.search(r"\*\*推荐模型\*\*:\s*`([^`]+)`", meta)
            m_hl = re.search(r"\*\*核心解锁\*\*:\s*([^\n]+)", meta)
            if not m_mod or not m_hl:
                print(f"SYNC FAILED: playbook {num} ({cid}) missing 推荐模型 or 核心解锁")
                return 1
            rec_mod = m_mod.group(1).strip()
            unlock = m_hl.group(1).strip()
            snippet, rem_words = smart_teaser_snippet(body)

            new_teasers[cid] = {
                "recommended_model": rec_mod,
                "preview_snippet": snippet,
                "remaining_words": rem_words,
                "unlock_highlights": unlock,
            }
            t_esc = title.strip().replace("|", "\\|")
            u_esc = unlock.replace("|", "\\|")
            idx_lines.append(f"| {num} | [`{cid}`]({fname}#{cid}) | {t_esc} | `{rec_mod}` | {u_esc} |")
        idx_lines.append("")

    if seen_nums != list(range(1, EXPECTED_PLAYBOOK_COUNT + 1)):
        print(f"SYNC FAILED: playbook numbers are not continuous 001..{EXPECTED_PLAYBOOK_COUNT:03d} (got {len(seen_nums)})")
        return 1

    new_index_txt = "\n".join(idx_lines).rstrip() + "\n"
    td = load_teasers()
    td["teasers"] = new_teasers
    new_teasers_txt = json.dumps(td, ensure_ascii=False, indent=2) + "\n"

    writes = {
        index_path: new_index_txt,
        TEASERS_PATH: new_teasers_txt,
    }
    for rel in SKILL_DELIVERY_MANIFEST:
        p = SKILL_SRC_DIR / rel
        if p != index_path and p.is_file():
            raw_txt = p.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
            writes[p] = raw_txt

    commit_files_atomic(writes)
    errs, summary = audit_skill_pack(data=data, teasers_data=td, audit_data=audit)
    if _report("POST-SYNC AUDIT FAILED", "problem(s)", errs):
        return 1
    print(summary)
    return 0


CAT_TO_PROMPT_SEC = {
    "games": "sec-games",
    "mechanical-cutaways": "sec-mechanical",
    "3d-scenes": "sec-3d",
    "voxels-architecture": "sec-voxels",
    "shaders-particles": "sec-shaders",
    "svg-motion-film": "sec-svg",
    "apps-tools-agents": "sec-apps",
    "comparisons": "sec-3d",
}

PROMPT_SEC_ORDER = [
    "sec-games",
    "sec-mechanical",
    "sec-3d",
    "sec-voxels",
    "sec-shaders",
    "sec-film",
    "sec-svg",
    "sec-apps",
]

GROK_THREAD_SCHEMA = json.dumps({
    "type": "object",
    "required": ["items"],
    "properties": {
        "items": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "case_id",
                    "url",
                    "demo_url",
                    "repo_url",
                    "has_public_prompt",
                    "creator_public_prompt",
                    "notes",
                ],
                "properties": {
                    "case_id": {"type": "string"},
                    "url": {"type": "string"},
                    "demo_url": {"type": ["string", "null"]},
                    "repo_url": {"type": ["string", "null"]},
                    "has_public_prompt": {"type": "boolean"},
                    "creator_public_prompt": {"type": ["string", "null"]},
                    "notes": {"type": ["string", "null"]},
                },
            },
        }
    },
})


def load_thread_audit() -> dict:
    if THREAD_AUDIT_PATH.exists():
        return json.loads(THREAD_AUDIT_PATH.read_text(encoding="utf-8"))
    return {"updated_at": None, "checked": {}}


def save_thread_audit(audit: dict) -> None:
    audit["updated_at"] = datetime.now().isoformat(timespec="seconds")
    write_text_atomic(THREAD_AUDIT_PATH, json.dumps(audit, ensure_ascii=False, indent=2) + "\n")


def refresh_prompts_doc_counts(txt: str) -> str:
    """ deterministically recalculate per-section TOC counts, total reference count & distinct prompt count (M1, L2)."""
    parsed, _ = parse_prompts_doc_text(txt)
    total_entries = len(parsed)
    distinct_bodies = count_distinct_prompt_bodies(parsed)

    # Count entries inside each `<a id="sec-..."></a>` block
    sec_positions = []
    for sec_id in PROMPT_SEC_ORDER:
        m = re.search(rf'<a id="{re.escape(sec_id)}"></a>', txt)
        if m:
            sec_positions.append((m.start(), sec_id))
    sec_positions.sort()

    sec_counts = {}
    for idx, (pos, sec_id) in enumerate(sec_positions):
        end_pos = sec_positions[idx + 1][0] if idx + 1 < len(sec_positions) else len(txt)
        sec_slice = txt[pos:end_pos]
        sec_counts[sec_id] = len(re.findall(r'<a id="(?!sec-)[^"]+"></a>', sec_slice))

    for sec_id, cnt in sec_counts.items():
        txt = re.sub(
            rf"(\(#{re.escape(sec_id)}\)\s*\()\d+(\))",
            rf"\g<1>{cnt}\g<2>",
            txt,
            count=1,
        )

    # Update top blockquote summary count (supports old or new phrasing)
    txt = re.sub(
        r"\*\*\d+\s*(?:个高复用价值真实 Prompt 原文|条作品公开 Prompt 引用（\d+ 份不同正文）)\*\*",
        f"**{total_entries} 条作品公开 Prompt 引用（{distinct_bodies} 份不同正文）**",
        txt,
    )
    return txt


def render_free_prompt_insertion(
    doc_txt: str,
    case: dict,
    verbatim_prompt: str,
    evidence_note: str = "",
    entry_kind: str = "",
) -> tuple:
    """Pure in-memory insertion of a verbatim public prompt using lossless variable-length fences (L4, H1, M12)."""
    pid = case["id"]
    if f'<a id="{pid}"></a>' in doc_txt:
        return pid, refresh_prompts_doc_counts(doc_txt), False

    sec_id = CAT_TO_PROMPT_SEC.get(case["category"], "sec-3d")
    models_str = " / ".join(f"Gemini 4 {m}" for m in case["models"])
    author = (case.get("author") or "creator").lstrip("@")
    cred_part = f"（演示/原作：{case['credited_creator']}）" if case.get("credited_creator") else ""
    demo_part = f" · [🕹️ 在线试玩]({case['demo_url']})" if is_playable_demo(case) else ""
    repo_part = f" · [📦 开源源码]({case['repo_url']})" if is_direct_repo(case) else ""
    tip_text = case["description"]
    cleaned_prompt = re.sub(r"^(?:Prompt|Starter Prompt)\s*[:：]?\s*\n+", "", verbatim_prompt.strip(), flags=re.I)
    fenced_block = make_code_fence(cleaned_prompt, info="text")

    extra_meta = ""
    if entry_kind:
        extra_meta += f"- **🏷️ 条目类型**：{entry_kind}\n"
    if evidence_note:
        extra_meta += f"- **📌 来源存证**：{evidence_note}\n"

    entry_md = (
        f'\n<a id="{pid}"></a>\n'
        f'### {case["title"]}\n'
        f'- **适用/验证模型**：`{models_str}` · **发帖人**：[@{author}]({case["url"]}){cred_part} · '
        f'[🔗 原帖与评论区串推]({case["url"]}){demo_part}{repo_part}\n'
        f'- **💡 复用看点**：{tip_text}\n'
        f'{extra_meta}\n'
        f'{fenced_block}\n\n---\n'
    )

    sec_marker = f'<a id="{sec_id}"></a>'
    idx = doc_txt.find(sec_marker)
    if idx != -1:
        next_sec = doc_txt.find('<a id="sec-', idx + len(sec_marker))
        if next_sec != -1:
            doc_txt = doc_txt[:next_sec].rstrip() + "\n" + entry_md + "\n" + doc_txt[next_sec:]
        else:
            doc_txt = doc_txt.rstrip() + "\n" + entry_md
    else:
        doc_txt = doc_txt.rstrip() + "\n" + entry_md

    return pid, refresh_prompts_doc_counts(doc_txt), True


def append_free_prompt_to_doc(case: dict, verbatim_prompt: str, notes: str = "", doc_path: Path = PROMPTS_DOC) -> str:
    """Backwards-compatible atomic file wrapper around `render_free_prompt_insertion`."""
    txt = doc_path.read_text(encoding="utf-8")
    pid, updated_txt, changed = render_free_prompt_insertion(txt, case, verbatim_prompt, evidence_note=notes)
    if changed:
        write_text_atomic(doc_path, updated_txt)
    return pid


def _is_pending_placeholder_item(it: dict) -> bool:
    if not isinstance(it, dict):
        return True
    if str(it.get("status") or "").strip().lower() == "pending":
        return True
    notes = str(it.get("notes") or "").strip().lower()
    if notes in ("pending", "in_progress", "fetching...", "todo") and not it.get("creator_public_prompt"):
        return True
    return False


def decode_concat_items(text: str):
    """Decode concatenated JSON objects/arrays while skipping intermediate `pending` items (M12)."""
    dec = json.JSONDecoder()
    pos = 0
    n = len(text)
    by_key = {}
    order = []
    found_valid = False
    while pos < n:
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            break
        try:
            obj, next_pos = dec.raw_decode(text, pos)
            pos = next_pos
            batch_list = None
            if isinstance(obj, list):
                batch_list = obj
            elif isinstance(obj, dict) and isinstance(obj.get("items"), list):
                batch_list = obj["items"]
            if batch_list is not None:
                found_valid = True
                for idx, it in enumerate(batch_list):
                    if isinstance(it, dict) and not _is_pending_placeholder_item(it):
                        k = it.get("case_id") or it.get("url") or f"idx_{len(order)}_{idx}"
                        if k not in by_key:
                            order.append(k)
                        by_key[k] = it
        except Exception:
            nxt = re.search(r"[\{\[]", text[pos + 1 :])
            if not nxt:
                break
            pos = pos + 1 + nxt.start()
    if found_valid:
        return [by_key[k] for k in order]
    return None


def scanned_url(raw, cid: str, field: str, log_lines: list) -> str:
    val = raw.strip() if isinstance(raw, str) else ""
    if val and not is_safe_url(val, purpose="external_nav"):
        log_lines.append(f"  [!] REJECTED unsafe {field} for {cid}: {val[:80]!r}")
        return ""
    return val


def extract_grok_json(raw_stdout: str) -> list:
    """M12 parser: prioritize `structuredOutput.items` (camelCase!) before falling back to `text`."""
    s = (raw_stdout or "").strip()
    if not s:
        raise ValueError("Empty Grok CLI stdout")

    # 1. Try parsing full stdout or reversed JSON lines as structured JSON envelope FIRST!
    envelope_candidates = [s]
    for line in reversed(s.splitlines()):
        ln = line.strip()
        if ln.startswith("{") or ln.startswith("["):
            envelope_candidates.append(ln)

    for cand in envelope_candidates:
        try:
            obj = json.loads(cand)
        except Exception:
            continue
        if isinstance(obj, list):
            return [it for it in obj if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
        if isinstance(obj, dict):
            # Highest priority: final schema-validated `structuredOutput` (camelCase) or `structured_output`
            for skey in ("structuredOutput", "structured_output"):
                so = obj.get(skey)
                if isinstance(so, dict) and isinstance(so.get("items"), list):
                    return [it for it in so["items"] if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
                if isinstance(so, list):
                    return [it for it in so if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
            if isinstance(obj.get("items"), list):
                return [it for it in obj["items"] if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
            for key in ("result", "output", "content", "text"):
                val = obj.get(key)
                if isinstance(val, dict) and isinstance(val.get("items"), list):
                    return [it for it in val["items"] if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
                if isinstance(val, list):
                    return [it for it in val if isinstance(it, dict) and not _is_pending_placeholder_item(it)]
                if isinstance(val, str) and val.strip():
                    res = decode_concat_items(val)
                    if res is not None:
                        return res
                    m_in = re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", val, flags=re.S)
                    if m_in:
                        res2 = decode_concat_items(m_in.group(1))
                        if res2 is not None:
                            return res2

    # 2. Fallback: fenced JSON or concatenated raw JSON streams
    m_fence = re.search(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", s, flags=re.S)
    if m_fence:
        res_f = decode_concat_items(m_fence.group(1))
        if res_f is not None:
            return res_f
    res_raw = decode_concat_items(s)
    if res_raw is not None:
        return res_raw

    raise ValueError(f"Could not parse JSON items from Grok output (first 400 chars): {s[:400]}")


def classify_cli_failure(returncode: int, stdout: str, stderr: str) -> str:
    """M11 status classifier: NEVER flags 'rate limit' prose inside a successful (`returncode == 0`) JSON response!"""
    combined_err = (stderr or "") + "\n" + (stdout or "")
    if returncode == 0:
        # Even if returncode == 0, check if top-level JSON has an explicit error object without items
        try:
            obj = json.loads((stdout or "").strip())
            if isinstance(obj, dict) and obj.get("stopReason") in ("error", "rate_limit", "unauthorized"):
                err_txt = json.dumps(obj.get("error") or obj.get("stopReason"))
                if _AUTH_ERR_RE.search(err_txt):
                    return "auth"
                if _RATE_LIMIT_RE.search(err_txt):
                    return "rate_limit"
        except Exception:
            pass
        return "ok"

    # Non-zero exit code: inspect stderr first, then structured error fields (NOT arbitrary tweet prose if avoidable)
    if _AUTH_ERR_RE.search(combined_err):
        return "auth"
    if _RATE_LIMIT_RE.search(stderr or ""):
        return "rate_limit"
    # Check stdout only if stdout is NOT a valid items response
    try:
        extract_grok_json(stdout or "")
    except Exception:
        if _RATE_LIMIT_RE.search(stdout or ""):
            return "rate_limit"
    return "error"


def apply_verified_scan_items_in_memory(
    items_with_cases: list,
    data: dict,
    prompts_txt: str,
    teasers_data: dict,
    audit: dict,
    apply_changes: bool,
    today_str: str,
    log_lines: list,
) -> tuple:
    """M12 + H1 pure in-memory mutation & validation before atomic commit.

    - Accepts short verbatim prompts of ANY non-empty length (no 35-char / 45-byte cutoff!).
    - Flags paraphrased / second-hand prompts (`attribution_status='paraphrased_pending_creator_confirmation'`)
      and removes/blocks them from paid teasers!
    """
    checked = audit.setdefault("checked", {})
    b_prompts = 0
    b_demos = 0
    b_repos = 0
    t_map = (teasers_data.get("teasers") or {}) if teasers_data else {}

    for c, item in items_with_cases:
        cid = c["id"]
        pub_p = (item.get("creator_public_prompt") or "").strip()
        has_pub = bool(item.get("has_public_prompt") and pub_p)
        notes_str = (item.get("notes") or "").strip()
        is_paraphrase = bool(has_pub and _PARAPHRASE_NOTE_RE.search(notes_str))

        prev_rec = checked.get(cid) or {}
        rec = {
            "url": c["url"],
            "demo_url": item.get("demo_url"),
            "repo_url": item.get("repo_url"),
            "has_public_prompt": has_pub,
            "creator_public_prompt": pub_p if has_pub else None,
            "notes": notes_str or None,
            "checked_at": prev_rec.get("checked_at") or today_str,
            "observed": True,
            "applied": bool(prev_rec.get("applied")) if not apply_changes else True,
        }
        if is_paraphrase:
            rec["attribution_status"] = "paraphrased_pending_creator_confirmation"
            rec["prompt_review_status"] = "needs_attribution_review"
        elif has_pub and len(pub_p) < 35:
            rec["prompt_review_status"] = "verified_short_prompt"
        checked[cid] = rec

        if not apply_changes:
            continue

        d_url = scanned_url(item.get("demo_url"), cid, "demo_url", log_lines)
        if d_url and not any(h in d_url for h in ("x.com/", "twitter.com/", "t.co/", "github.com/")):
            if not c.get("demo_url"):
                c["demo_url"] = d_url
                b_demos += 1

        r_url = scanned_url(item.get("repo_url"), cid, "repo_url", log_lines)
        if r_url and ("github.com/" in r_url or "gitlab.com/" in r_url):
            if not c.get("repo_url"):
                c["repo_url"] = r_url
                b_repos += 1

        if has_pub:
            # Always isolate from paid teasers immediately (whether direct or paraphrased!)
            if cid in t_map:
                t_map.pop(cid, None)
                log_lines.append(f"  [!] REMOVED FROM PAID TEASERS (public prompt detected): {cid}")

            if not c.get("prompt_id"):
                ev_note = (
                    f"转述公开指令（创作者归属待核）：{notes_str}"
                    if is_paraphrase
                    else f"串推核查摘录（{today_str}）"
                )
                pid, prompts_txt, inserted = render_free_prompt_insertion(
                    prompts_txt, c, pub_p, evidence_note=ev_note
                )
                c["prompt_id"] = pid
                if inserted:
                    b_prompts += 1
                    log_lines.append(f"  [+] FREE PROMPT ({len(pub_p)} chars): {cid} (@{c.get('author')})")
        elif (d_url and c.get("demo_url") == d_url) or (r_url and c.get("repo_url") == r_url):
            log_lines.append(f"  [*] ENRICHED: {cid}")

    return prompts_txt, b_prompts, b_demos, b_repos


def match_batch_items(items: list, batch: list, log_lines: list) -> list:
    """M12 strict matcher: accept ONLY items belonging to `batch` with exact matching X status ID."""
    expected_by_id = {c["id"]: (c, extract_x_status_id(c["url"])) for c in batch}
    expected_by_sid = {extract_x_status_id(c["url"]): c for c in batch if extract_x_status_id(c["url"])}
    matched = []
    seen_in_batch = set()

    for item in items:
        if not isinstance(item, dict) or _is_pending_placeholder_item(item):
            continue
        raw_cid = (item.get("case_id") or "").strip()
        raw_sid = extract_x_status_id(item.get("url") or "")

        target_case = None
        if raw_cid in expected_by_id:
            cand_c, exp_sid = expected_by_id[raw_cid]
            if raw_sid and exp_sid and raw_sid != exp_sid:
                log_lines.append(
                    f"  [!] REJECTED mismatched status ID for {raw_cid}: expected {exp_sid}, got {raw_sid}"
                )
                continue
            target_case = cand_c
        elif not raw_cid and raw_sid and raw_sid in expected_by_sid:
            target_case = expected_by_sid[raw_sid]
        else:
            log_lines.append(
                f"  [!] REJECTED out-of-batch item case_id={raw_cid!r} sid={raw_sid!r}"
            )
            continue

        if target_case["id"] in seen_in_batch:
            continue
        seen_in_batch.add(target_case["id"])
        matched.append((target_case, item))

    return matched


def run_scan_threads_engine(
    args,
    data_path: Path = DATA_PATH,
    prompts_path: Path = PROMPTS_DOC,
    teasers_path: Path = TEASERS_PATH,
    audit_path: Path = THREAD_AUDIT_PATH,
    raw_dump_dir: Path = None,
    scan_lock_path: Path = SCAN_LOCK_PATH,
    runner_fn=None,
    clock_fn=time.monotonic,
    sleep_fn=time.sleep,
    rng_fn=random.uniform,
    rebuild_fn=None,
) -> int:
    """M11 + M12 + H1 testable scan-threads engine with mockable CLI runner, controllable clock & cross-process lease."""
    data = json.loads(data_path.read_text(encoding="utf-8"))
    cases = data["cases"]
    case_by_id = {c["id"]: c for c in cases}
    audit = json.loads(audit_path.read_text(encoding="utf-8")) if audit_path.exists() else {"updated_at": None, "checked": {}}
    checked = audit.setdefault("checked", {})
    today_str = str(date.today())

    # Step A: If `--apply-cached` (or normal apply mode with previously `--no-apply` observed records), apply cached records idempotently!
    if getattr(args, "apply_cached", False):
        unapplied = []
        for cid, rec in checked.items():
            if cid in case_by_id and rec.get("applied") is False:
                unapplied.append((case_by_id[cid], rec))
        if not unapplied:
            print("No unapplied cached thread-audit records to apply.")
            return 0
        log_lines = [f"[Applying {len(unapplied)} cached --no-apply audit record(s)]"]
        prompts_txt = prompts_path.read_text(encoding="utf-8")
        td = json.loads(teasers_path.read_text(encoding="utf-8")) if teasers_path.exists() else {"config": {"enabled": False}, "teasers": {}}
        prompts_txt, bp, bd, br = apply_verified_scan_items_in_memory(
            unapplied, data, prompts_txt, td, audit, True, today_str, log_lines
        )
        # Validate in memory before writing!
        if data_path == DATA_PATH:
            val_errs = validate_cases(data)
            if val_errs:
                print("APPLY CACHED ABORTED — validation failed:\n  - " + "\n  - ".join(val_errs[:15]))
                return 1
        audit["updated_at"] = datetime.now().isoformat(timespec="seconds")
        writes = {audit_path: json.dumps(audit, ensure_ascii=False, indent=2) + "\n"}
        if bp or bd or br:
            data["updated_at"] = today_str
            writes[data_path] = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            writes[prompts_path] = prompts_txt
            if teasers_path.exists():
                writes[teasers_path] = json.dumps(td, ensure_ascii=False, indent=2) + "\n"
        commit_files_atomic(writes)
        print("\n".join(log_lines))
        if (bp or bd or br) and rebuild_fn is not None:
            return rebuild_fn(args)
        return 0

    x_cases = [c for c in cases if ("x.com/" in c["url"] or "twitter.com/" in c["url"]) and "/status/" in c["url"]]
    already_has_prompt = [c for c in x_cases if c.get("prompt_id")]

    # First, if running WITHOUT --no-apply and there are cached `applied == False` items, apply them before queueing!
    pre_applied_any = False
    if not getattr(args, "no_apply", False):
        cached_unapplied = [
            (case_by_id[cid], rec)
            for cid, rec in checked.items()
            if cid in case_by_id and rec.get("applied") is False
        ]
        if cached_unapplied:
            log_lines = [f"[Auto-applying {len(cached_unapplied)} previously observed (--no-apply) record(s)]"]
            prompts_txt = prompts_path.read_text(encoding="utf-8")
            td = json.loads(teasers_path.read_text(encoding="utf-8")) if teasers_path.exists() else {"config": {"enabled": False}, "teasers": {}}
            prompts_txt, bp, bd, br = apply_verified_scan_items_in_memory(
                cached_unapplied, data, prompts_txt, td, audit, True, today_str, log_lines
            )
            audit["updated_at"] = datetime.now().isoformat(timespec="seconds")
            writes = {audit_path: json.dumps(audit, ensure_ascii=False, indent=2) + "\n"}
            if bp or bd or br:
                data["updated_at"] = today_str
                writes[data_path] = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
                writes[prompts_path] = prompts_txt
                if teasers_path.exists():
                    writes[teasers_path] = json.dumps(td, ensure_ascii=False, indent=2) + "\n"
                pre_applied_any = True
            commit_files_atomic(writes)
            print("\n".join(log_lines))

    pending = []
    for c in x_cases:
        if not args.recheck and (c.get("prompt_id") or c["id"] in checked):
            continue
        if args.featured_only and not c.get("featured"):
            continue
        if args.model and args.model.capitalize() not in c["models"]:
            continue
        if args.category and c["category"] != args.category:
            continue
        pending.append(c)

    model_prio = {"Neon": 0, "Carbon": 1, "Hydrogen": 2, "Argon": 3}
    pending.sort(key=lambda c: (0 if c.get("featured") else 1, model_prio.get(c["primary_model"], 9)))

    found_pub = sum(1 for v in checked.values() if v.get("has_public_prompt"))
    confirmed_priv = sum(1 for v in checked.values() if not v.get("has_public_prompt"))

    print("==============================================================")
    print("Grok Build X-Thread Prompt & Link Scanner")
    print("==============================================================")
    print(f"Total X Status Cases          : {len(x_cases)}")
    print(f"Already Linked Free Prompts   : {len(already_has_prompt)}")
    print(f"Audited via Grok Thread Scan  : {len(checked)} (Public prompt: {found_pub} | Confirmed unshared: {confirmed_priv})")
    print(f"Remaining Matching Queue      : {len(pending)}")
    print("==============================================================")

    if args.status or not pending:
        if pre_applied_any and rebuild_fn is not None:
            return rebuild_fn(args)
        return 0

    bsize = max(1, args.batch_size)
    batches = [pending[i : i + bsize] for i in range(0, len(pending), bsize)]
    if args.max_batches > 0:
        batches = batches[: args.max_batches]

    if raw_dump_dir is None:
        raw_dump_dir = ROOT / "pro-product" / "raw_grok_batches"
    raw_dump_dir.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        for b_idx, batch in enumerate(batches, 1):
            print(f"\n[Dry-Run Batch {b_idx}/{len(batches)} — {len(batch)} tweets]: {[c['id'] for c in batch]}")
        return 0

    cli_bin = getattr(args, "grok_bin", "grok") or "grok"
    if runner_fn is None and not shutil.which(cli_bin):
        print(f"Error: `{cli_bin}` (Grok Build CLI) not found on PATH.")
        return 1

    workers = max(1, getattr(args, "concurrency", 1))
    cli_timeout = max(5.0, float(getattr(args, "cli_timeout", 180.0)))
    state_lock = threading.Lock()
    rate_gate_lock = threading.Lock()
    last_call_end = [0.0]
    stats = {
        "done_batches": 0,
        "failed_batches": 0,
        "demos": 0,
        "repos": 0,
        "prompts": 0,
        "auth_err": False,
        "rate_limit_err": False,
        "timeout_err": False,
    }

    # Isolated empty sandbox cwd so the external CLI has no relative workspace files in its working directory (M11)
    sandbox_cwd = raw_dump_dir / "_isolated_cli_cwd"
    sandbox_cwd.mkdir(parents=True, exist_ok=True)

    def any_halt() -> bool:
        return stats["auth_err"] or stats["rate_limit_err"] or stats["timeout_err"]

    def invoke_grok_serialized(cmd: list, b_idx: int, attempt: int):
        """M11: Cross-thread + cross-process lease lock, spacing enforcement, timeout, and INSIDE-lock status check!"""
        with rate_gate_lock:
            if any_halt():
                return None, "halted"
            with exclusive_file_lock(scan_lock_path, timeout_sec=max(60.0, cli_timeout * 2)):
                if any_halt():
                    return None, "halted"
                lease_state_file = scan_lock_path.with_suffix(".timestamp")
                prev_ts = last_call_end[0]
                if lease_state_file.exists():
                    try:
                        disk_ts = float(lease_state_file.read_text(encoding="utf-8").strip())
                        prev_ts = max(prev_ts, disk_ts)
                    except Exception:
                        pass
                if prev_ts > 0:
                    gap = rng_fn(8.5, 12.5)
                    elapsed = clock_fn() - prev_ts
                    if elapsed < gap:
                        sleep_fn(gap - elapsed)
                if any_halt():
                    return None, "halted"

                try:
                    if runner_fn is not None:
                        proc = runner_fn(cmd, timeout=cli_timeout, cwd=str(sandbox_cwd))
                    else:
                        proc = subprocess.run(
                            cmd,
                            capture_output=True,
                            text=True,
                            encoding="utf-8",
                            errors="replace",
                            timeout=cli_timeout,
                            cwd=str(sandbox_cwd),
                        )
                except subprocess.TimeoutExpired:
                    now_t = clock_fn()
                    last_call_end[0] = now_t
                    lease_state_file.write_text(str(now_t), encoding="utf-8")
                    stats["timeout_err"] = True
                    print(f"\n[!] Grok CLI timed out after {cli_timeout}s on batch {b_idx} — halting subsequent calls.", flush=True)
                    return None, "timeout"

                now_t = clock_fn()
                last_call_end[0] = now_t
                lease_state_file.write_text(str(now_t), encoding="utf-8")

                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                write_text_atomic(
                    raw_dump_dir / f"batch_{ts}_{b_idx:03d}_try{attempt}.json",
                    proc.stdout or "",
                )

                # Evaluate auth / rate-limit INSIDE the lock BEFORE any waiting thread can launch!
                status_kind = classify_cli_failure(proc.returncode, proc.stdout or "", proc.stderr or "")
                if status_kind == "auth":
                    stats["auth_err"] = True
                    print("\n[!] Grok Build CLI authentication failed — halting immediately.", flush=True)
                    return proc, "auth"
                if status_kind == "rate_limit":
                    stats["rate_limit_err"] = True
                    print(
                        f"\n[!] HTTP 403/429/503 or rate-limit error on batch {b_idx} — halting immediately.",
                        flush=True,
                    )
                    return proc, "rate_limit"
                return proc, status_kind

    def run_single_batch(b_idx: int, batch: list):
        if any_halt():
            return
        lines = [
            "Use your built-in X thread tools (`x_thread_fetch` / `x_search`) to read each X post below AND all replies by the same author in that conversation thread.",
            "For each post, check:",
            "1. Did the author share a live playable demo link in the post or thread replies?",
            "2. Did the author share a GitHub/GitLab source repository URL in the post or thread replies?",
            "3. Did the author share the actual verbatim Prompt used to generate the work (including short single-line prompts)? If another person's input was paraphrased, state that explicitly in `notes`.",
            "",
            "Posts to audit:",
        ]
        for idx, c in enumerate(batch, 1):
            lines.append(f"{idx}. case_id: {c['id']} | author: @{c.get('author','')} | url: {c['url']} | title: {c['title']}")
        lines.append("\nReturn ONLY JSON matching the required schema (`{\"items\": [...]}`).")
        prompt_text = "\n".join(lines) + "\n"

        prompt_file = raw_dump_dir / f"prompt_batch_{b_idx:03d}.txt"
        write_text_atomic(prompt_file, prompt_text)

        cmd = [
            cli_bin,
            "--no-plan",
            "--no-subagents",
            "--rules",
            "STRICT READ-ONLY X AUDIT. Never invoke file-read, file-write, edit, or shell tools. Inspect ONLY the listed X status IDs via X thread tools.",
            "--json-schema",
            GROK_THREAD_SCHEMA,
            "--prompt-file",
            str(prompt_file),
        ]
        if getattr(args, "grok_model", ""):
            cmd.extend(["--model", args.grok_model])

        items = None
        last_err = ""
        for attempt in (1, 2):
            proc, status_kind = invoke_grok_serialized(cmd, b_idx, attempt)
            if proc is None or status_kind in ("halted", "auth", "rate_limit", "timeout"):
                return
            if proc.returncode != 0:
                last_err = f"exit {proc.returncode}: {(proc.stderr or proc.stdout or '')[:240]}"
                continue
            try:
                parsed = extract_grok_json(proc.stdout or "")
                if parsed:
                    items = parsed
                    break
                last_err = "empty items array"
            except Exception as exc:
                last_err = str(exc)

        with state_lock:
            stats["done_batches"] += 1
            done_b = stats["done_batches"]
            if not items:
                stats["failed_batches"] += 1
                print(f"[!] Batch {b_idx}/{len(batches)} failed after retry ({last_err})", flush=True)
                return

            log_lines = [f"[Batch {b_idx}/{len(batches)} Done ({done_b}/{len(batches)})]"]
            matched = match_batch_items(items, batch, log_lines)
            if not matched:
                stats["failed_batches"] += 1
                log_lines.append("  [!] 0 valid in-batch items matched; skipping commit.")
                print("\n".join(log_lines), flush=True)
                return

            # Stage mutations on deep-copied / in-memory structures so any validation error leaves everything clean!
            cand_data = json.loads(json.dumps(data))
            cand_case_by_id = {cc["id"]: cc for cc in cand_data["cases"]}
            cand_matched = [(cand_case_by_id[c["id"]], it) for c, it in matched]
            cand_prompts_txt = prompts_path.read_text(encoding="utf-8") if prompts_path.exists() else ""
            cand_td = (
                json.loads(teasers_path.read_text(encoding="utf-8"))
                if teasers_path.exists()
                else {"config": {"enabled": False}, "teasers": {}}
            )
            cand_audit = json.loads(json.dumps(audit))

            apply_now = not getattr(args, "no_apply", False)
            cand_prompts_txt, bp, bd, br = apply_verified_scan_items_in_memory(
                cand_matched, cand_data, cand_prompts_txt, cand_td, cand_audit, apply_now, today_str, log_lines
            )

            if apply_now and (bp or bd or br) and data_path == DATA_PATH:
                val_errs = validate_cases(cand_data)
                if val_errs:
                    stats["failed_batches"] += 1
                    print(f"[!] Batch {b_idx} validation failed; rolling back in memory: {val_errs[:3]}", flush=True)
                    return

            cand_audit["updated_at"] = datetime.now().isoformat(timespec="seconds")
            writes = {audit_path: json.dumps(cand_audit, ensure_ascii=False, indent=2) + "\n"}
            if apply_now and (bp or bd or br):
                cand_data["updated_at"] = today_str
                writes[data_path] = json.dumps(cand_data, ensure_ascii=False, indent=2) + "\n"
                if prompts_path.exists() or bp:
                    writes[prompts_path] = cand_prompts_txt
                if teasers_path.exists():
                    writes[teasers_path] = json.dumps(cand_td, ensure_ascii=False, indent=2) + "\n"

            commit_files_atomic(writes)
            # Update live references only AFTER atomic commit succeeds!
            data.clear()
            data.update(cand_data)
            audit.clear()
            audit.update(cand_audit)
            checked = audit["checked"]
            stats["prompts"] += bp
            stats["demos"] += bd
            stats["repos"] += br

            log_lines.append(
                f"  -> Progress: {len(checked)} audited | Session totals: +{stats['prompts']} prompts, +{stats['demos']} demos, +{stats['repos']} repos"
            )
            print("\n".join(log_lines), flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(run_single_batch, b_idx, batch) for b_idx, batch in enumerate(batches, 1)]
        for fut in concurrent.futures.as_completed(futures):
            fut.result()

    if stats["auth_err"]:
        return 2
    if stats["rate_limit_err"]:
        return 3
    if stats["timeout_err"]:
        return 4
    if stats["failed_batches"] > 0:
        return 5

    if not getattr(args, "no_apply", False) and (pre_applied_any or stats["demos"] or stats["repos"] or stats["prompts"]):
        if rebuild_fn is not None:
            return rebuild_fn(args)
    return 0


def cmd_scan_threads(args) -> int:
    return run_scan_threads_engine(args, rebuild_fn=cmd_build)


def resolve_public_preview_file(raw_request_path: str, root_dir: Path = ROOT) -> Path:
    """L6 allowlisted static file resolver for `serve`: serves ONLY public artifacts, never pro-product/ or *.zip!"""
    path_only = (raw_request_path or "/").split("?", 1)[0].split("#", 1)[0]
    decoded = unquote(path_only)
    if "\\" in decoded or "\x00" in decoded:
        return None
    if decoded == "/" or decoded == "":
        rel = "index.html"
    else:
        rel = decoded.lstrip("/")

    segs = [s for s in rel.split("/") if s != ""]
    if any(s in (".", "..") or s.startswith(".") for s in segs):
        return None
    rel_posix = "/".join(segs)
    if not is_allowed_public_relpath(rel_posix):
        return None

    # Exact-case segment walk inside `root_dir` so private/wrong-case/symlink paths cannot slip through
    cur = root_dir
    for seg in segs:
        if not cur.is_dir():
            return None
        try:
            entries = os.listdir(cur)
        except OSError:
            return None
        if seg not in entries:
            return None
        cur = cur / seg
        if cur.is_symlink():
            return None
    return cur if cur.is_file() else None


def make_public_preview_handler(root_dir: Path = ROOT):
    class PublicPreviewHandler(http.server.BaseHTTPRequestHandler):
        def do_HEAD(self):
            self._serve(send_body=False)

        def do_GET(self):
            self._serve(send_body=True)

        def _serve(self, send_body: bool):
            target = resolve_public_preview_file(self.path, root_dir=root_dir)
            if target is None:
                self.send_error(404, "Not Found (restricted to public gallery artifacts)")
                return
            data_bytes = target.read_bytes()
            ctype, _ = mimetypes.guess_type(target.name)
            if not ctype:
                ctype = "application/octet-stream"
            if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"):
                ctype = f"{ctype}; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data_bytes)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            if send_body:
                self.wfile.write(data_bytes)

        def log_message(self, fmt, *args):
            sys.stderr.write(f"[serve 127.0.0.1] {fmt % args}\n")

    return PublicPreviewHandler


def cmd_serve(args) -> int:
    """L6 hardened loopback preview server: serves ONLY public artifacts; never auto-opens remote media unless --open."""
    port = args.port
    handler_cls = make_public_preview_handler(ROOT)
    with socketserver.TCPServer(("127.0.0.1", port), handler_cls) as httpd:
        url = f"http://127.0.0.1:{port}/index.html"
        print(f"Serving public-only Awesome Gemini Gallery at {url} (pro-product/ & *.zip blocked; Ctrl+C to stop)")
        if getattr(args, "open_browser", False) and not getattr(args, "no_open", False):
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Awesome Gemini Case Library Manager")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("stats", help="Show dataset statistics")
    p_val = sub.add_parser("validate", help="Validate data/cases.json, assets, all HTML/MD links, and skill pack")
    p_val.add_argument("--release", action="store_true", help="Also fail if GitHub Pages or checkout URLs are not production-ready")
    p_bld = sub.add_parser("build", help="Validate, then atomically generate READMEs, catalog/*.md, data/cases.js & data/teasers.js")
    p_bld.add_argument("--release", action="store_true", help="Abort build if GitHub Pages or checkout URLs are not production-ready")

    p_search = sub.add_parser("search", help="Search cases locally")
    p_search.add_argument("query", nargs="?", default="", help="Keyword to search")
    p_search.add_argument("--model", help="Filter by model (Neon / Carbon / Hydrogen / Argon)")
    p_search.add_argument("--category", help="Filter by category id")
    p_search.add_argument("--playable", action="store_true", help="Only show playable/open-source cases")
    p_search.add_argument("--limit", type=int, default=15, help="Max results to print")

    p_add = sub.add_parser("add", help="Add a new case and rebuild docs")
    p_add.add_argument("--id", default=None, help="Optional explicit case slug ID")
    p_add.add_argument("--title", required=True, help="Case title")
    p_add.add_argument("--url", required=True, help="Primary X post or GitHub URL")
    p_add.add_argument("--models", required=True, help="Comma-separated models, e.g. Neon")
    p_add.add_argument("--category", required=True, help="Category ID")
    p_add.add_argument("--desc", required=True, help="Concise Chinese description")
    p_add.add_argument("--desc-en", default="", help="Concise English description")
    p_add.add_argument("--author", default="", help="Creator handle")
    p_add.add_argument("--tech", default="", help="Comma-separated tech tags")
    p_add.add_argument("--demo", default="", help="Optional live playable demo URL")
    p_add.add_argument("--repo", default="", help="Optional GitHub repo URL")
    p_add.add_argument("--preview", default="", help="Optional thumbnail image URL")
    p_add.add_argument("--video", default="", help="Optional MP4 video URL")
    p_add.add_argument("--prompt-id", default="", help="Optional anchor ID in prompts/community-prompts.md")
    p_add.add_argument("--featured", action="store_true", help="Also feature on main README.md")

    p_serve = sub.add_parser("serve", help="Launch local loopback public-only web gallery server")
    p_serve.add_argument("--port", type=int, default=8080, help="Port number")
    p_serve.add_argument("--open", dest="open_browser", action="store_true", help="Explicitly open system browser (may load external media)")
    p_serve.add_argument("--no-open", action="store_true", help="Do not auto-open browser (default)")

    sub.add_parser("package-skill", help="Gate-check & atomically build gemini-masterpiece-skill-v2.0.zip inside pro-product/")
    sub.add_parser("sync-skill", help="Sync playbooks/INDEX.md and data/skill_teasers.json from playbook volumes")

    p_scan = sub.add_parser(
        "scan-threads",
        help="Batch-query X reply threads via local Grok Build CLI to extract hidden prompts, demos & repos",
    )
    p_scan.add_argument("--status", action="store_true", help="Show X thread audit progress without running Grok")
    p_scan.add_argument("--dry-run", action="store_true", help="Preview next batch prompt without invoking Grok")
    p_scan.add_argument("--featured-only", action="store_true", help="Only scan README featured cases first")
    p_scan.add_argument("--model", help="Filter cases by model (Neon / Carbon / Hydrogen / Argon)")
    p_scan.add_argument("--category", help="Filter cases by category id")
    p_scan.add_argument("--batch-size", type=int, default=12, help="Tweets per Grok CLI call (default: 12)")
    p_scan.add_argument("--max-batches", type=int, default=5, help="Max batches in one run (0 = all remaining)")
    p_scan.add_argument("--concurrency", type=int, default=1, help="Parallel Grok CLI workers (serialized by rate gate)")
    p_scan.add_argument("--grok-model", default="", help="Optional Grok model override (e.g. grok-4.6)")
    p_scan.add_argument("--grok-bin", default="grok", help="Grok CLI binary name/path")
    p_scan.add_argument("--cli-timeout", type=float, default=180.0, help="Per-CLI invocation timeout in seconds")
    p_scan.add_argument("--recheck", action="store_true", help="Re-query cases even if already audited")
    p_scan.add_argument("--no-apply", action="store_true", help="Record observed results in x_thread_audit.json without applying yet")
    p_scan.add_argument("--apply-cached", action="store_true", help="Idempotently apply previously --no-apply cached audit records")

    args = parser.parse_args()
    dispatch = {
        "stats": cmd_stats,
        "validate": cmd_validate,
        "build": cmd_build,
        "search": cmd_search,
        "add": cmd_add,
        "serve": cmd_serve,
        "package-skill": cmd_package_skill,
        "sync-skill": cmd_sync_skill,
        "scan-threads": cmd_scan_threads,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
