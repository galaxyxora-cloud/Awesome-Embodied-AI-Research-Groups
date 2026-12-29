"""Build the searchable directory from the bilingual tables in groups.md."""

from html import unescape
import re
from urllib.parse import urljoin, urlsplit

from maintain_upstreams import ROOT


REPOSITORY = "https://github.com/galaxyxora-cloud/Awesome-Embodied-AI-Research-Groups/blob/main/"
REGIONS = {
    "asia-pacific": ("China and Asia-Pacific", "中国及亚太"),
    "north-america": ("North America", "北美"),
    "europe": ("Europe", "欧洲"),
    "global": ("International / Multiple regions", "国际或跨地区"),
}
# Only the industry table lists countries. A team can belong to more than one region.
COUNTRIES = {
    "China": "asia-pacific", "United States": "north-america",
    "United Kingdom": "europe", "Norway": "europe",
    "International open-source team": "global", "Multiple regions": "global",
}
ANCHOR = re.compile(r'<a id="([a-z0-9-]+)"></a>')
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
WORK_TRACKS = {
    "papers/vla.md": "vla", "papers/wam.md": "wam", "embodiments/uavs.md": "uav",
    "embodiments/arms.md": "arms", "embodiments/hands.md": "hands", "resources.md": "data",
}
# Supplement the representative work links with the team's explicitly listed focus.
FOCUS = {
    "vla": r"\bVLA\b",
    "wam": r"\bWAM\b|world models?|video[\s–-]action modeling",
    "uav": r"\bUAVs?\b",
    "arms": r"\brobot[\s-]arms?\b|\bbimanual\b",
    "hands": r"\bdexterous\b|multi[\s-]finger|in[\s-]hand manipulation",
    "data": r"\b(?:data|datasets?|evaluation|benchmarks?)\b",
}


def bilingual(cell):
    en, _, zh = cell.partition("<br><sub>")
    return unescape(en.strip()), unescape(zh.removesuffix("</sub>").strip())


def links(cell, number):
    en, zh = bilingual(cell)
    translations = {url: label for label, url in LINK.findall(zh)}
    result = []
    for label, url in LINK.findall(en):
        translation = translations.pop(url, "")
        parsed = urlsplit(url)
        if not parsed.scheme and not parsed.netloc and parsed.path in WORK_TRACKS:
            url = urljoin(REPOSITORY, url)
        elif parsed.scheme != "https" or not parsed.netloc:
            raise ValueError(f"groups.md:{number}: expected an HTTPS or repository resource link, got {url!r}")
        result.append({"en": label, "zh": translation if translation != label else "", "url": url})
    if not result:
        raise ValueError(f"groups.md:{number}: missing representative work or official link")
    if translations:
        raise ValueError(f"groups.md:{number}: unmatched translated links {list(translations)}")
    return result


def group_topics(detail, work):
    paths = {item["url"].removeprefix(REPOSITORY).partition("#")[0] for item in work}
    linked = {WORK_TRACKS[path] for path in paths if path in WORK_TRACKS}
    return [tag for tag, pattern in FOCUS.items() if tag in linked or re.search(pattern, detail, re.I)]


def read_groups(content=None):
    if content is None:
        content = (ROOT / "groups.md").read_text(encoding="utf-8")
    aliases = {}
    groups = {}
    heading = ""
    for number, line in enumerate(content.splitlines(), 1):
        if line.startswith("##"):
            heading = line.lstrip("# ").strip()
        if not line.startswith("|") or line.startswith(("| ---", "| Team<br>")):
            continue
        if heading == "Browse by Research Track":
            for label, url in LINK.findall(line):
                if url.startswith("#"):
                    aliases.setdefault(url[1:], []).append(label)
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        industry = heading == "Industry and Open Research"
        anchor = ANCHOR.match(cells[0])
        if not anchor or len(cells) != (5 if industry else 4):
            raise ValueError(f"groups.md:{number}: check the team anchor and column count")
        key = anchor[1]
        if key in groups:
            raise ValueError(f"groups.md:{number}: duplicate group id {key}")
        title, title_zh = bilingual(cells[0][anchor.end():])
        if industry:
            region, region_zh = bilingual(cells[1])
            try:
                regions = list(dict.fromkeys(COUNTRIES[country] for country in region.split(" / ")))
            except KeyError as error:
                raise ValueError(f"groups.md:{number}: add {error} to COUNTRIES in maintain_groups.py") from error
        else:
            regions = [code for code, names in REGIONS.items() if names[0] == heading]
            if not regions:
                raise ValueError(f"groups.md:{number}: unknown region {heading}")
            region, region_zh = REGIONS[regions[0]]
        detail, detail_zh = bilingual(cells[-3])
        work = links(cells[-2], number)
        topics = group_topics(detail, work)
        if not title or not detail or not topics:
            raise ValueError(f"groups.md:{number}: missing team name, focus or research track")
        groups[key] = {
            "id": key, "title": title, "title_zh": title_zh, "aliases": aliases.get(key, []),
            "kind": "industry" if industry else "academic", "region": region, "region_zh": region_zh,
            "regions": regions, "detail": detail, "detail_zh": detail_zh,
            "topics": topics, "work": work, "sites": links(cells[-1], number),
        }
    if not groups:
        raise ValueError("No groups found in groups.md")
    unknown = aliases.keys() - groups.keys()
    if unknown:
        raise ValueError(f"groups.md: unknown shortcut targets {sorted(unknown)}")
    return list(groups.values())
