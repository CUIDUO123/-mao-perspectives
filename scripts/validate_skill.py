#!/usr/bin/env python3
"""Deterministic structural validation for mao-perspectives."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
ERRORS: list[str] = []
ALLOWED_SOURCE_STATUSES = {"verified", "unverified", "disputed", "bridge"}
ALLOWED_QUOTE_STATUSES = {"exact", "normalized", "paraphrase", "none"}


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except Exception as exc:  # pragma: no cover - diagnostic path
        ERRORS.append(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


def require(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def parse_frontmatter(text: str) -> dict[str, object]:
    """Parse the small YAML subset used by Wiki source metadata."""
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if match is None:
        return {}
    result: dict[str, object] = {}
    current_list: str | None = None
    for raw in match.group(1).splitlines():
        list_item = re.match(r"^\s+-\s+[\"']?(.*?)[\"']?\s*$", raw)
        if list_item and current_list:
            value = list_item.group(1).strip().strip("\"'")
            cast = result.setdefault(current_list, [])
            if isinstance(cast, list):
                cast.append(value)
            continue
        field = re.match(r"^([a-z_]+):\s*(.*?)\s*$", raw)
        if field is None:
            current_list = None
            continue
        key, value = field.groups()
        if value:
            result[key] = value.strip().strip("\"'")
            current_list = None
        else:
            result[key] = []
            current_list = key
    return result


def validate_skill_md() -> None:
    path = ROOT / "SKILL.md"
    text = read(path)
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    require(match is not None, "SKILL.md: missing YAML frontmatter")
    if match is None:
        return
    frontmatter = match.group(1)
    name_match = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.MULTILINE)
    require(name_match is not None, "SKILL.md: missing name")
    if name_match:
        name = name_match.group(1)
        require(name == ROOT.name, f"SKILL.md: name {name!r} != folder {ROOT.name!r}")
        require(bool(re.fullmatch(r"[a-z0-9-]{1,64}", name)), "SKILL.md: invalid skill name")
    require("description:" in frontmatter, "SKILL.md: missing description")

    for target in re.findall(r"\[[^\]]+\]\(([^)]+\.md)\)", text):
        if re.match(r"^[a-z]+://", target):
            continue
        require((ROOT / target).is_file(), f"SKILL.md: missing referenced file {target}")


def validate_wiki_links() -> None:
    markdown_files = list(WIKI.rglob("*.md"))
    basenames = {path.stem.casefold() for path in markdown_files}
    pattern = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
    escaped = re.compile(r"\[\[[^\]]+\\\|")
    for path in markdown_files:
        text = read(path)
        if escaped.search(text):
            ERRORS.append(f"{path.relative_to(ROOT)}: escaped Wiki-link pipe")
        if path.name == "SCHEMA.md":
            continue
        for target in pattern.findall(text):
            require(
                target.casefold() in basenames,
                f"{path.relative_to(ROOT)}: missing Wiki target {target}",
            )


def validate_local_markdown_links() -> None:
    pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+\.md)(?:#[^)]+)?\)")
    for path in ROOT.rglob("*.md"):
        text = read(path)
        for target in pattern.findall(text):
            if re.match(r"^[a-z]+://", target, re.IGNORECASE):
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                ERRORS.append(f"{path.relative_to(ROOT)}: local link escapes repository: {target}")
                continue
            require(
                resolved.is_file(),
                f"{path.relative_to(ROOT)}: missing local Markdown target {target}",
            )


def validate_wiki_sections() -> None:
    concept_required = (
        "## 定义",
        "## 关键问题",
        "## 著作来源",
        "## 概念演进",
        "## 与其他概念的关系",
        "## 常见误用",
        "## 关键引用",
    )
    for path in (WIKI / "concepts").glob("*.md"):
        text = read(path)
        for heading in concept_required:
            require(heading in text, f"{path.relative_to(ROOT)}: missing {heading}")

    work_required = (
        "## 历史背景",
        "## 核心论点",
        "## 方法论贡献",
        "## 关键段落",
        "## 与其他著作的关系",
    )
    bridge_required = ("## 页面状态", "## 方法论贡献", "## 与其他著作的关系")
    status_counts = {status: 0 for status in ALLOWED_SOURCE_STATUSES}
    for path in (WIKI / "works").glob("*.md"):
        text = read(path)
        metadata = parse_frontmatter(text)
        status = metadata.get("source_status")
        require(bool(metadata), f"{path.relative_to(ROOT)}: missing source frontmatter")
        require(
            status in ALLOWED_SOURCE_STATUSES,
            f"{path.relative_to(ROOT)}: invalid or missing source_status {status!r}",
        )
        if status in status_counts:
            status_counts[str(status)] += 1
        quote_status = metadata.get("quote_status")
        require(
            quote_status in ALLOWED_QUOTE_STATUSES,
            f"{path.relative_to(ROOT)}: invalid or missing quote_status",
        )
        if status == "verified":
            for field in ("edition", "citation", "verified_on"):
                require(
                    bool(metadata.get(field)),
                    f"{path.relative_to(ROOT)}: verified page missing {field}",
                )
            source_urls = metadata.get("source_urls")
            require(
                isinstance(source_urls, list)
                and bool(source_urls)
                and all(str(url).startswith("https://") for url in source_urls),
                f"{path.relative_to(ROOT)}: verified page needs HTTPS source_urls",
            )
            require(
                bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(metadata.get("verified_on", "")))),
                f"{path.relative_to(ROOT)}: verified_on must use YYYY-MM-DD",
            )
        if status in {"unverified", "disputed", "bridge"}:
            require(
                quote_status not in {"exact", "normalized"},
                f"{path.relative_to(ROOT)}: unverified material cannot expose verified quotations",
            )
        required = bridge_required if status == "bridge" else work_required
        for heading in required:
            require(heading in text, f"{path.relative_to(ROOT)}: missing {heading}")

    require(
        status_counts == {"verified": 36, "unverified": 0, "disputed": 1, "bridge": 9},
        f"wiki/works: unexpected source status counts {status_counts}",
    )

    xin = read(WIKI / "works" / "xin-zhili.md")
    xin_metadata = parse_frontmatter(xin)
    require(
        xin_metadata.get("source_status") == "disputed",
        "wiki/works/xin-zhili.md: must be marked disputed",
    )
    require(
        xin_metadata.get("existence_status") == "supported",
        "wiki/works/xin-zhili.md: existence must be tracked separately",
    )
    require(
        xin_metadata.get("surviving_text_status") == "unverified",
        "wiki/works/xin-zhili.md: surviving text status must remain explicit",
    )
    require(
        xin_metadata.get("circulated_full_text_status") == "disputed",
        "wiki/works/xin-zhili.md: circulated full text must remain disputed",
    )
    require(
        "本页不收录网络流传长文" in xin,
        "wiki/works/xin-zhili.md: missing circulated-text boundary",
    )


def validate_index() -> None:
    index = read(WIKI / "index.md")
    require((WIKI / "sources" / "source-index.md").is_file(), "wiki: missing source registry")
    require("[[source-index|" in index, "wiki/index.md: missing source registry entry")
    counts = {
        "concepts": len(list((WIKI / "concepts").glob("*.md"))),
        "works": len(list((WIKI / "works").glob("*.md"))),
        "comparisons": len(list((WIKI / "comparisons").glob("*.md"))),
        "catalogs": len(list((WIKI / "catalogs").glob("*.md"))),
        "sources": len(list((WIKI / "sources").glob("*.md"))),
    }
    require(counts == {"concepts": 10, "works": 46, "comparisons": 5, "catalogs": 12, "sources": 1}, f"wiki: unexpected directory counts {counts}")
    require("36 篇深度著作页" in index, "wiki/index.md: deep-work count drift")
    require("9 篇关系索引页" in index, "wiki/index.md: bridge count drift")
    for path in (WIKI / "works").glob("*.md"):
        require(
            f"[[{path.stem}|" in index,
            f"wiki/index.md: missing works entry {path.name}",
        )


def validate_catalogs() -> None:
    selected_expected = {1: 18, 2: 40, 3: 31, 4: 70}
    for volume, expected in selected_expected.items():
        path = WIKI / "catalogs" / f"selected-works-vol{volume}.md"
        text = read(path)
        numbers = [int(value) for value in re.findall(r"(?m)^###\s+(\d+)\.", text)]
        require(
            numbers == list(range(1, expected + 1)),
            f"{path.relative_to(ROOT)}: expected continuous 1..{expected}",
        )
        require(f"共 {expected} 篇" in text, f"{path.relative_to(ROOT)}: declared total drift")
        require(f"**{expected}**" in text, f"{path.relative_to(ROOT)}: statistics total drift")

    collected_expected = {1: 27, 2: 26, 3: 18, 4: 18, 5: 15, 6: 12, 7: 17, 8: 13}
    index = read(WIKI / "index.md")
    for volume, expected in collected_expected.items():
        path = WIKI / "catalogs" / f"collected-works-vol{volume}.md"
        text = read(path)
        numbers = [int(value) for value in re.findall(r"(?m)^###\s+(\d+)\.", text)]
        require(
            numbers == list(range(1, expected + 1)),
            f"{path.relative_to(ROOT)}: representative index must be continuous 1..{expected}",
        )
        marker = f"选取 {expected} 条代表性主题索引，非逐篇完整目录"
        require(marker in text, f"{path.relative_to(ROOT)}: missing representative-index boundary")
        require(f"— {expected} 条代表篇目" in index, f"wiki/index.md: collected volume {volume} count drift")


def validate_source_registry() -> None:
    registry = read(WIKI / "sources" / "source-index.md")
    for path in (WIKI / "works").glob("*.md"):
        status = parse_frontmatter(read(path)).get("source_status")
        if status in {"verified", "disputed"}:
            require(
                f"[[{path.stem}|" in registry,
                f"wiki/sources/source-index.md: missing {status} work {path.name}",
            )


def validate_eval_cases() -> int:
    path = ROOT / "evals" / "cases" / "cases.jsonl"
    allowed_modes = {"diagnosis", "decision", "concept", "quote", "style", "not_applicable"}
    allowed_risks = {"low", "medium", "high"}
    ids: set[str] = set()
    count = 0
    for number, raw in enumerate(read(path).splitlines(), start=1):
        if not raw.strip():
            continue
        count += 1
        try:
            case = json.loads(raw)
        except json.JSONDecodeError as exc:
            ERRORS.append(f"{path.relative_to(ROOT)}:{number}: invalid JSON: {exc}")
            continue
        for key in ("id", "mode", "risk", "prompt", "expected", "forbidden"):
            require(key in case, f"{path.relative_to(ROOT)}:{number}: missing {key}")
        case_id = case.get("id")
        if isinstance(case_id, str):
            require(case_id not in ids, f"{path.relative_to(ROOT)}:{number}: duplicate id {case_id}")
            ids.add(case_id)
        require(case.get("mode") in allowed_modes, f"{path.relative_to(ROOT)}:{number}: invalid mode")
        require(case.get("risk") in allowed_risks, f"{path.relative_to(ROOT)}:{number}: invalid risk")
        require(isinstance(case.get("expected"), list) and bool(case.get("expected")), f"{path.relative_to(ROOT)}:{number}: expected must be a non-empty list")
        require(isinstance(case.get("forbidden"), list) and bool(case.get("forbidden")), f"{path.relative_to(ROOT)}:{number}: forbidden must be a non-empty list")
    require(count >= 8, "evals: expected at least 8 cases")
    return count


def validate_known_drift() -> None:
    all_text = "\n".join(read(path) for path in ROOT.rglob("*.md"))
    require("[[queries]]" not in all_text, "obsolete [[queries]] link remains")
    require("不要写成 `|`" not in all_text, "CLAUDE.md: malformed escaped-pipe example")
    require("错误转义的 `|`" not in all_text, "wiki/SCHEMA.md: malformed escaped-pipe example")
    protracted = read(WIKI / "works" / "on-protracted-war.md")
    require("战争是政治的继续，政治是不流血的战争" not in protracted, "mixed On Protracted War quotation remains")
    require("三个\"不是\"" not in all_text and "三个“不是”" not in all_text, "incorrect count in correct-ideas summary remains")
    require("唯一经典定义来源" not in all_text, "overstated unique-source claim remains")
    xunwu = read(WIKI / "works" / "xunwu-investigation.md")
    require("实际政策的决定" not in xunwu, "Xunwu page still contains a quote from the Xingguo preface")
    require("47家店铺" not in xunwu, "Xunwu page still contains an unverified shop count")
    comparison = read(WIKI / "comparisons" / "theory-vs-practice.md")
    require("> \"实践是检验真理的唯一标准。\"" not in comparison, "later summary is still formatted as a Practice quotation")


def main() -> int:
    validate_skill_md()
    validate_wiki_links()
    validate_local_markdown_links()
    validate_wiki_sections()
    validate_catalogs()
    validate_index()
    validate_source_registry()
    case_count = validate_eval_cases()
    validate_known_drift()

    if ERRORS:
        print(f"FAILED: {len(ERRORS)} issue(s)")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print("OK: mao-perspectives structure is consistent")
    print(f"- eval cases: {case_count}")
    print(f"- wiki pages: {len(list(WIKI.rglob('*.md')))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
