"""Refresh upstream revision metadata and check local Markdown navigation."""

from concurrent.futures import ThreadPoolExecutor
from datetime import date
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
CONFIG = Path(__file__).with_name("upstreams.json")
OUTPUT = ROOT / "upstream-updates.md"
PAPER_NOTES = "https://papernotes.org/"
REPO_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*")
COMMIT = re.compile(r"[0-9a-f]{40}")
EDITION = re.compile(r"/(AAAI|CVPR|ECCV|ICCV|ICLR|ICML|NeurIPS|CoRL|RSS)(20\d{2})/?")
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
ANCHOR = re.compile(r"""<a\s+[^>]*\b(?:id|name)=["']([^"']+)["']""")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def fetch(url, *, github=False):
    command = [
        "curl", "--fail", "--silent", "--show-error", "--location",
        "--max-redirs", "3", "--max-time", "15", "--retry", "1", "--retry-all-errors",
        "--proto", "=https", "--proto-redir", "=https",
        "--user-agent", "embodied-ai-research-directory",
    ]
    config = ""
    if github:
        token = os.environ.get("GITHUB_TOKEN", "")
        if token:
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", token):
                raise ValueError("Invalid GitHub token format")
            config = f'header = "Authorization: Bearer {token}"\n'
            command.extend(["--config", "-"])
        command.extend(["--header", "Accept: application/vnd.github+json"])
    result = subprocess.run(
        [*command, "--", url],
        input=config,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=45,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(f"{url}: {result.stderr.strip() or 'request failed'}")
    return result.stdout


def repo_id(value):
    if not isinstance(value, str) or not REPO_ID.fullmatch(value):
        raise ValueError(f"Invalid upstream repository ID: {value!r}")
    return value


def revision_link(base, sha):
    if not isinstance(sha, str) or not COMMIT.fullmatch(sha):
        raise ValueError(f"Invalid revision for {base}")
    return f"[{sha[:8]}]({base}/commit/{sha})"


def github_row(name):
    api = f"https://api.github.com/repos/{repo_id(name)}"
    metadata = json.loads(fetch(api, github=True))
    canonical = repo_id(metadata["full_name"])
    commits = json.loads(fetch(f"https://api.github.com/repos/{canonical}/commits?per_page=1", github=True))
    commit = commits[0]
    base = f"https://github.com/{canonical}"
    timestamp = date.fromisoformat(commit["commit"]["committer"]["date"][:10])
    status, status_zh = ("Archived", "已归档") if metadata["archived"] else ("Available", "可浏览")
    if canonical.casefold() != name.casefold():
        status += f" · Previously {name}"
        status_zh += f" · 原引用 {name}"
    return f"| [{canonical}]({base}) | {revision_link(base, commit['sha'])} | {timestamp} | {status}<br><sub>{status_zh}</sub> |"


def hub_row(kind, name):
    name = repo_id(name)
    response = json.loads(fetch(f"https://huggingface.co/api/{kind}/{name}"))
    base = f"https://huggingface.co/{'datasets/' if kind == 'datasets' else ''}{name}"
    timestamp = date.fromisoformat(response["lastModified"][:10])
    status = "Access terms required<br><sub>需接受访问条款</sub>" if response.get("gated") else "Available<br><sub>可浏览</sub>"
    return f"| [{name}]({base}) | {revision_link(base, response['sha'])} | {timestamp} | {status} |"


class PaperNotesIndex(HTMLParser):
    def __init__(self):
        super().__init__()
        self.editions = set()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = urlsplit(dict(attrs).get("href") or "")
        if href.netloc and (href.scheme, href.netloc) != ("https", "papernotes.org"):
            return
        match = EDITION.fullmatch("/" + href.path.lstrip("/"))
        if match:
            conference, year = match.groups()
            self.editions.add((int(year), conference))


def notes_rows():
    index = PaperNotesIndex()
    index.feed(fetch(PAPER_NOTES))
    if not index.editions:
        raise ValueError("PaperNotes conference links could not be read")
    editions = sorted(index.editions, key=lambda item: (-item[0], item[1].lower()))
    newest_year = editions[0][0]
    return [
        f"| {year} | [{conference} {year}]({PAPER_NOTES}{conference}{year}/) |"
        for year, conference in editions
        if year >= newest_year - 2
    ]


def snapshot():
    sources = json.loads(CONFIG.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=6) as pool:
        github = [pool.submit(github_row, name) for name in sources["github"]]
        models = [pool.submit(hub_row, "models", name) for name in sources["models"]]
        datasets = [pool.submit(hub_row, "datasets", name) for name in sources["datasets"]]
        notes = pool.submit(notes_rows)

        lines = [
            "# Upstream Updates", "", "*上游更新*",
            "",
            "[Repository Guide](README.md) · [Conference Papers](conference-papers.md) · [Pretrained Weights](models.md) · [Data and Benchmarks](resources.md)<br>"
            "<sub>[返回目录](README.md) · [顶会论文](conference-papers.md) · [预训练权重](models.md) · [数据与基准](resources.md)</sub>",
            "",
            "GitHub Actions syncs these sources at 09:23 Beijing time on the first day of each month. Dates reflect the default branch or Hub revision. Research tracks, venue records, and resource notes follow official papers and project documentation.",
            "",
            "*GitHub Actions 每月 1 日北京时间 09:23 同步以下上游入口。表中日期来自各项目的默认分支或 Hub 修订。研究方向、论文归属和资源说明以正式论文和项目文档为依据。*",
            "",
        ]
        for title, chinese, rows in (
            ("GitHub Repositories", "GitHub 仓库", github),
            ("Pretrained Models", "预训练模型", models), ("Datasets", "数据集", datasets),
        ):
            lines.extend([
                f"## {title}", "", f"*{chinese}*", "",
                "| Source<br><sub>上游</sub> | Revision<br><sub>修订</sub> | Upstream Updated (UTC)<br><sub>上游更新时间（UTC）</sub> | Status<br><sub>状态</sub> |",
                "| --- | --- | --- | --- |",
                *(row.result() for row in rows), "",
            ])
        lines.extend([
            "## PaperNotes Conference Index", "", "*PaperNotes 会议索引*", "",
            "| Year<br><sub>年份</sub> | Venue Index<br><sub>会议目录</sub> |", "| --- | --- |",
            *notes.result(), "",
            "See the [source list](.github/upstreams.json) for tracked resources.", "",
            "*维护源见[跟踪清单](.github/upstreams.json)。*",
        ])
    return "\n".join(lines) + "\n"


def refresh():
    content = snapshot()
    if OUTPUT.exists() and OUTPUT.read_text(encoding="utf-8") == content:
        print(f"{OUTPUT.name} is current.")
        return
    temporary = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=OUTPUT.parent, delete=False,
        ) as handle:
            temporary = Path(handle.name)
            handle.write(content)
        temporary.replace(OUTPUT)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f"Updated {OUTPUT.name}.")


def check_links():
    pages = {
        file.resolve(): file.read_text(encoding="utf-8")
        for file in ROOT.rglob("*.md")
        if not any(part.startswith(".") for part in file.relative_to(ROOT).parts)
    }
    anchors = {}
    for file, content in pages.items():
        ids = set(ANCHOR.findall(content))
        seen = {}
        for title in HEADING.findall(content):
            slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            count = seen.get(slug, 0)
            ids.add(f"{slug}-{count}" if count else slug)
            seen[slug] = count + 1
        anchors[file] = ids

    errors = []
    count = 0
    for file, content in sorted(pages.items()):
        for link in LINK.findall(content):
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            dest = (file.parent / unquote(parsed.path)).resolve() if parsed.path else file
            count += 1
            if not dest.is_relative_to(ROOT) or not dest.is_file():
                errors.append(f"{file.relative_to(ROOT)}: missing file {link}")
            elif parsed.fragment and dest in pages and unquote(parsed.fragment) not in anchors[dest]:
                errors.append(f"{file.relative_to(ROOT)}: missing anchor {link}")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Verified {count} local links across {len(pages)} Markdown files.")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("refresh", "check-links"))
    args = parser.parse_args()
    try:
        {"refresh": refresh, "check-links": check_links}[args.command]()
    except (OSError, RuntimeError, ValueError, LookupError, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
