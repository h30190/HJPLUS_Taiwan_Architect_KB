#!/usr/bin/env python3
# Copyright 2026 Google LLC (adapted from open-knowledge-format/open-knowledge-format)
# Modifications Copyright 2026 HJPLUS Taiwan Architect KB contributors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Generate an interactive OKF v0.3 knowledge graph HTML page for raw/.

Adapted from the official Open Knowledge Format (OKF) v0.3 bundle viewer
(https://github.com/open-knowledge-format/open-knowledge-format) so it runs
with Python stdlib only — zero pip dependencies required in CI or locally.

Usage:
    python scripts/build_okf_graph.py
    python scripts/build_okf_graph.py --bundle raw --out docs/graph/index.html
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import unquote

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

try:
    import yaml as _yaml  # optional: use PyYAML when available
except ImportError:
    _yaml = None

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BUNDLE = ROOT / "raw"
DEFAULT_OUT = ROOT / "docs" / "graph" / "index.html"
VIEWER_DIR = ROOT / "site" / "okf-viewer"

_INDEX_NAME = "index.md"
_LOG_NAME = "log.md"
_LINK_RE = re.compile(r"\]\(([^)\s]+\.md)(?:#[^)\s]*)?\)")

_TYPE_PALETTE = {
    "Skill": "#3b82f6",
    "Knowledge Entry": "#8b5cf6",
    "Reference": "#10b981",
}
_DEFAULT_NODE_COLOR = "#94a3b8"


def _unquote_scalar(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
        return val[1:-1]
    return val


def _parse_inline_mapping(text: str) -> dict[str, Any]:
    """Parse a flat YAML flow mapping like `{ by: human:foo, at: 2026-07-10T00:00:00Z }`."""
    inner = text.strip()[1:-1].strip()
    out: dict[str, Any] = {}
    for part in inner.split(","):
        if ":" not in part:
            continue
        k, v = part.split(":", 1)
        out[k.strip()] = _unquote_scalar(v)
    return out


def _parse_frontmatter_stdlib(fm_text: str) -> dict[str, Any]:
    """Minimal stdlib YAML parser covering OKF v0.3 frontmatter used in this repo."""
    lines = fm_text.splitlines()
    data: dict[str, Any] = {}
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z_][\w.-]*)\s*:\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key, raw_val = m.group(1), m.group(2).strip()
        if raw_val:
            if raw_val.startswith("[") and raw_val.endswith("]"):
                inner = raw_val[1:-1].strip()
                data[key] = [_unquote_scalar(x) for x in inner.split(",") if x.strip()] if inner else []
            elif raw_val.startswith("{") and raw_val.endswith("}"):
                data[key] = _parse_inline_mapping(raw_val)
            else:
                data[key] = _unquote_scalar(raw_val)
            i += 1
            continue

        # Block value (list or mapping)
        i += 1
        block_lines: list[str] = []
        while i < n:
            nxt = lines[i]
            if nxt.strip() and not nxt.startswith((" ", "\t", "-")):
                break
            block_lines.append(nxt)
            i += 1

        non_empty = [bl for bl in block_lines if bl.strip() and not bl.lstrip().startswith("#")]
        if not non_empty:
            data[key] = None
            continue

        if non_empty[0].lstrip().startswith("-"):
            items: list[Any] = []
            cur_dict: dict[str, Any] | None = None
            for bl in non_empty:
                stripped = bl.lstrip()
                if stripped.startswith("-"):
                    if cur_dict is not None:
                        items.append(cur_dict)
                        cur_dict = None
                    item_val = stripped[1:].strip()
                    if item_val.startswith("{") and item_val.endswith("}"):
                        items.append(_parse_inline_mapping(item_val))
                    elif ":" in item_val:
                        k2, v2 = item_val.split(":", 1)
                        cur_dict = {k2.strip(): _unquote_scalar(v2)}
                    elif item_val:
                        items.append(_unquote_scalar(item_val))
                elif cur_dict is not None and ":" in stripped:
                    k2, v2 = stripped.split(":", 1)
                    cur_dict[k2.strip()] = _unquote_scalar(v2)
            if cur_dict is not None:
                items.append(cur_dict)
            data[key] = items
        else:
            mapping: dict[str, Any] = {}
            for bl in non_empty:
                stripped = bl.lstrip()
                if ":" in stripped:
                    k2, v2 = stripped.split(":", 1)
                    mapping[k2.strip()] = _unquote_scalar(v2)
            data[key] = mapping
    return data


def _split_document(text: str) -> tuple[dict[str, Any] | None, str]:
    """Split a Markdown file into (frontmatter_dict, body). Returns (None, text) if no valid frontmatter."""
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines()
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, text
    fm_text = "\n".join(lines[1:end])
    body = "\n".join(lines[end + 1 :]).lstrip("\r\n")
    if _yaml is not None:
        try:
            parsed = _yaml.safe_load(fm_text)
            if isinstance(parsed, dict):
                return parsed, body
            return None, body
        except Exception:
            pass
    return _parse_frontmatter_stdlib(fm_text), body


def _parse_timestamp(val: Any) -> dt.datetime | None:
    if isinstance(val, dt.datetime):
        return val if val.tzinfo else val.replace(tzinfo=dt.timezone.utc)
    if isinstance(val, dt.date):
        return dt.datetime(val.year, val.month, val.day, tzinfo=dt.timezone.utc)
    if not isinstance(val, str) or not val.strip():
        return None
    s = val.strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}$", s):
        y, m, d = (int(p) for p in s.split("-"))
        return dt.datetime(y, m, d, tzinfo=dt.timezone.utc)
    try:
        parsed = dt.datetime.fromisoformat(s.replace("Z", "+00:00").replace("z", "+00:00"))
        return parsed if parsed.tzinfo else None
    except ValueError:
        return None


def _normalize_verified(fm: dict[str, Any]) -> list[dict[str, Any]]:
    raw = fm.get("verified")
    if isinstance(raw, dict):
        raw = [raw]
    if not isinstance(raw, list):
        return []
    out: list[dict[str, Any]] = []
    for entry in raw:
        if not isinstance(entry, dict):
            continue
        by = entry.get("by")
        at = entry.get("at")
        if by and at:
            item = dict(entry)
            item["by"] = str(by)
            item["at"] = at.isoformat() if isinstance(at, (dt.date, dt.datetime)) else str(at)
            out.append(item)
    return out


def _trust_tier(fm: dict[str, Any], verified: list[dict[str, Any]]) -> str:
    """Compute OKF v0.3 §5.3 trust tier from current verification events."""
    if not verified:
        return "unverified"
    gen = fm.get("generated")
    gen_at = _parse_timestamp(gen.get("at")) if isinstance(gen, dict) else None
    current: list[dict[str, Any]] = []
    for v in verified:
        v_at = _parse_timestamp(v.get("at"))
        if gen_at is not None:
            if v_at is not None and v_at >= gen_at:
                current.append(v)
        else:
            current.append(v)
    if not current:
        return "unverified"
    for v in current:
        by = str(v.get("by", ""))
        if by.startswith(("human:", "team:")):
            return "human-reviewed"
    return "machine-confirmed"


def _is_stale(fm: dict[str, Any]) -> bool:
    """Compute OKF v0.3 §5.5 staleness from stale_after."""
    raw = fm.get("stale_after")
    if not raw:
        return False
    ts = _parse_timestamp(raw)
    if ts is None:
        return True  # §11.2: unparseable stale_after is never fresh
    return dt.datetime.now(dt.timezone.utc) >= ts


@dataclass
class Concept:
    id: str
    type: str
    title: str
    description: str
    resource: str
    tags: list[str]
    body: str
    status: str = "stable"
    generated: dict[str, Any] = field(default_factory=dict)
    verified: list[dict[str, Any]] = field(default_factory=list)
    stale_after: str = ""
    sources: list[dict[str, Any]] = field(default_factory=list)
    trust_tier: str = "unverified"
    stale: bool = False
    links_to: list[str] = field(default_factory=list)

    def to_node(self) -> dict[str, Any]:
        color = _TYPE_PALETTE.get(self.type, _DEFAULT_NODE_COLOR)
        return {
            "data": {
                "id": self.id,
                "label": self.title or self.id,
                "type": self.type,
                "description": self.description,
                "resource": self.resource,
                "tags": self.tags,
                "status": self.status,
                "generated": self.generated,
                "verified": self.verified,
                "stale_after": self.stale_after,
                "sources": self.sources,
                "trust_tier": self.trust_tier,
                "stale": self.stale,
                "color": color,
                "size": 30 + min(60, len(self.body) // 200),
            }
        }


def _extract_links(body: str, doc_dir: Path, bundle_root: Path) -> list[str]:
    """Concept ids that the body links to (OKF v0.3 §6)."""
    out: list[str] = []
    seen: set[str] = set()
    bundle_root_resolved = bundle_root.resolve()
    for m in _LINK_RE.finditer(body):
        target = unquote(m.group(1))
        if "://" in target:
            continue
        base = bundle_root if target.startswith("/") else doc_dir
        try:
            resolved = (base / target.lstrip("/")).resolve().relative_to(bundle_root_resolved)
        except ValueError:
            continue
        rel = resolved.as_posix()
        if rel.endswith(".md"):
            rel = rel[:-3]
        if rel and rel not in seen:
            seen.add(rel)
            out.append(rel)
    return out


def _walk_concepts(bundle_root: Path) -> list[Concept]:
    concepts: list[Concept] = []
    for md_path in sorted(bundle_root.rglob("*.md")):
        # Reserved files are not concepts (OKF v0.3 §3.1).
        if md_path.name in (_INDEX_NAME, _LOG_NAME):
            continue
        fm, body = _split_document(md_path.read_text(encoding="utf-8"))
        # OKF v0.3 §3.2: .md without frontmatter or non-empty `type` is not a concept.
        if not fm or not fm.get("type"):
            continue
        rel = md_path.relative_to(bundle_root).with_suffix("")
        concept_id = "/".join(rel.parts)

        tags = fm.get("tags") or []
        if not isinstance(tags, list):
            tags = [str(tags)]
        # Also surface category as a tag for easy search in the viewer.
        if len(rel.parts) >= 2 and rel.parts[0] not in tags:
            tags = [rel.parts[0], *[str(t) for t in tags]]

        generated = fm.get("generated") if isinstance(fm.get("generated"), dict) else {}
        sources = fm.get("sources")
        if isinstance(sources, dict):
            sources = [sources]
        elif not isinstance(sources, list):
            sources = []
        verified = _normalize_verified(fm)

        title = str(fm.get("title") or fm.get("name") or concept_id)
        links = _extract_links(body, md_path.parent, bundle_root)

        # Pair each domain.md (Knowledge Entry) with its sibling/child SKILL.md
        # so bilingual entries stay visibly connected in the graph.
        if md_path.name == "domain.md":
            for skill_md in sorted(md_path.parent.rglob("SKILL.md")):
                if skill_md.parent == md_path.parent or skill_md.parent.parent == md_path.parent:
                    skill_id = "/".join(skill_md.relative_to(bundle_root).with_suffix("").parts)
                    if skill_id not in links:
                        links.append(skill_id)

        concepts.append(
            Concept(
                id=concept_id,
                type=str(fm["type"]),
                title=title,
                description=str(fm.get("description") or ""),
                resource=str(fm.get("resource") or ""),
                tags=[str(t) for t in tags],
                body=body,
                status=str(fm.get("status") or "stable"),
                generated=generated,
                verified=verified,
                stale_after=str(fm.get("stale_after") or ""),
                sources=[s for s in sources if isinstance(s, dict)],
                trust_tier=_trust_tier(fm, verified),
                stale=_is_stale(fm),
                links_to=links,
            )
        )
    return concepts


def _build_graph(concepts: list[Concept]) -> dict[str, Any]:
    ids = {c.id for c in concepts}
    nodes = [c.to_node() for c in concepts]
    edges: list[dict[str, Any]] = []
    seen_edges: set[tuple[str, str]] = set()
    for c in concepts:
        for target in c.links_to:
            if target == c.id or target not in ids:
                continue
            key = (c.id, target)
            if key in seen_edges:
                continue
            seen_edges.add(key)
            edges.append(
                {
                    "data": {
                        "id": f"{c.id}__{target}",
                        "source": c.id,
                        "target": target,
                    }
                }
            )
    bodies = {c.id: c.body for c in concepts}
    types = sorted({c.type for c in concepts})
    return {
        "nodes": nodes,
        "edges": edges,
        "bodies": bodies,
        "types": types,
        "palette": _TYPE_PALETTE,
    }


def _safe_json(obj: Any) -> str:
    # Escape </ so embedded Markdown containing </script> cannot close the tag.
    return json.dumps(obj, ensure_ascii=False, default=str).replace("</", r"<\/")


def generate_visualization(
    bundle_root: Path,
    out_path: Path,
    *,
    bundle_name: str = "Taiwan Architect KB",
) -> dict[str, int]:
    if not bundle_root.is_dir():
        raise FileNotFoundError(f"Bundle directory not found: {bundle_root}")

    concepts = _walk_concepts(bundle_root)
    graph = _build_graph(concepts)
    template = (VIEWER_DIR / "viz.html").read_text(encoding="utf-8")
    css = (VIEWER_DIR / "viz.css").read_text(encoding="utf-8")
    js = (VIEWER_DIR / "viz.js").read_text(encoding="utf-8")

    html = (
        template.replace("/*__VIZ_CSS__*/", css)
        .replace("/*__VIZ_JS__*/", js)
        .replace("__BUNDLE_NAME__", _safe_json(bundle_name))
        .replace("__BUNDLE_DATA__", _safe_json(graph))
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    return {
        "concepts": len(concepts),
        "edges": len(graph["edges"]),
        "bytes": len(html.encode("utf-8")),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bundle", default=str(DEFAULT_BUNDLE), help="OKF bundle root directory")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="Output HTML file path")
    ap.add_argument("--name", default="台灣建築師開源知識庫", help="Display name in viewer header")
    args = ap.parse_args()

    stats = generate_visualization(
        Path(args.bundle),
        Path(args.out),
        bundle_name=args.name,
    )
    kb = stats["bytes"] / 1024
    print(
        f"OKF graph viewer built: {stats['concepts']} concepts, "
        f"{stats['edges']} edges ({kb:.1f} KB) -> {args.out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
