"""Publish a weekly discovery digest from the arXiv Atom API."""

import argparse
from datetime import datetime, time, timedelta, timezone
import json
from pathlib import Path
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from maintain_papers import (
    PREPRINT_QUERIES, ROOT, TOPICS, field, pair, translation_cache, write_if_changed,
)
from maintain_translations import translate_titles


ARXIV_API = "https://export.arxiv.org/api/query"
ARXIV_ID = re.compile(r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?")
BEIJING = timezone(timedelta(hours=8))
NS = {"atom": "http://www.w3.org/2005/Atom", "search": "http://a9.com/-/spec/opensearch/1.1/"}
REPORT = ROOT / "preprints.md"
LIMIT = 8


def fetch_entries(query):
    params = urlencode({
        "search_query": query,
        "max_results": LIMIT,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    })
    request = Request(f"{ARXIV_API}?{params}", headers={
        "User-Agent": "Embodied-AI-Preprints/1.0 (+https://github.com/galaxyxora-cloud/Awesome-Embodied-AI-Research-Groups)",
    })
    for attempt in range(4):
        try:
            with urlopen(request, timeout=25) as response:
                feed = ET.fromstring(response.read())
            entries = feed.findall("atom:entry", NS)
            total = feed.findtext("search:totalResults", namespaces=NS)
            if total is None or len(entries) != min(int(total), LIMIT):
                raise ValueError("arXiv returned an incomplete result page")
            return entries
        except (URLError, TimeoutError, ET.ParseError) as error:
            if attempt == 3 or isinstance(error, HTTPError) and error.code not in {429, 500, 502, 503, 504}:
                raise
            sleep(3 * (attempt + 1))


def collect():
    end = datetime.combine(datetime.now(BEIJING).date(), time.min, BEIJING)
    start = end - timedelta(days=7)
    date_range = " TO ".join(moment.astimezone(timezone.utc).strftime("%Y%m%d%H%M") for moment in (start, end))
    tracks = {}
    for tag, phrases in PREPRINT_QUERIES.items():
        if tracks:
            sleep(3)
        keywords = " OR ".join(f'{field_name}:"{phrase}"' for phrase in phrases for field_name in ("ti", "abs"))
        entries = fetch_entries(f"({keywords}) AND submittedDate:[{date_range}]")
        papers = {}
        for entry in entries:
            identifier = ARXIV_ID.fullmatch(entry.findtext("atom:id", "", NS))
            title = " ".join(entry.findtext("atom:title", "", NS).split())
            if not identifier or not title:
                raise ValueError("arXiv returned an unexpected record")
            published = datetime.fromisoformat(entry.findtext("atom:published", "", NS))
            if start <= published < end:
                papers[identifier[1]] = {
                    "title": title,
                    "published": published.astimezone(BEIJING).isoformat(),
                    "url": f"https://arxiv.org/abs/{identifier[1]}",
                }
        tracks[tag] = sorted(papers.values(), key=lambda row: row["published"], reverse=True)
        print(f"{tag}: {len(tracks[tag])} recent arXiv records.", flush=True)
    return {"first_day": start.date().isoformat(), "last_day": (end.date() - timedelta(days=1)).isoformat(), "tracks": tracks}


def missing_titles(feed, translations):
    return sorted({row["title"] for rows in feed["tracks"].values() for row in rows if not translations.get(row["title"])})


def render(feed, translations):
    dates = f"{feed['first_day']} – {feed['last_day']}"
    lines = [
        "# Weekly Preprint Digest", "", "*每周预印本速览*", "",
        pair("[Live arXiv Searches](README.md#preprint-search) · [Verified Paper Index](paper-index.md)",
             "[arXiv 实时检索](README.md#preprint-search) · [已核验论文索引](paper-index.md)"), "",
        pair(f"**{dates}** (Beijing time)", f"**{dates}**（北京时间）"), "",
        f"Updated Mondays at 10:23 Beijing time. Each track shows up to {LIMIT} papers first submitted to arXiv during the date range, newest first. Chinese titles may be machine translated.", "",
        f"*每周一北京时间 10:23 更新。每个方向最多展示 {LIMIT} 篇在上述时间范围内首次提交到 arXiv 的论文，按提交时间倒序排列。中文题名可能为机器译文。*", "",
        "This digest is for preprint discovery. Conference status is checked separately by the verified index.", "",
        "*本页用于发现预印本。会议收录情况由正式论文索引单独核验。*", "",
    ]
    for tag, rows in feed["tracks"].items():
        label = TOPICS[tag]
        lines.extend([f"## {label['en']}", "", f"*{label['zh']}*", ""])
        if rows:
            for row in rows:
                title = row["title"]
                source = f"[{field(title)}]({row['url']}) · {row['published'][:10]}"
                lines.append("- " + pair(source, field(translations[title])))
        else:
            lines.append(pair("No matching submissions this week.", "本周没有匹配的投稿。"))
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("collect", "missing-translations", "publish"))
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    if args.command == "collect":
        write_if_changed(args.snapshot, json.dumps(collect(), ensure_ascii=False, indent=2) + "\n")
    else:
        feed = json.loads(args.snapshot.read_text(encoding="utf-8"))
        translations = translation_cache()
        missing = missing_titles(feed, translations)
        if args.command == "missing-translations":
            print(len(missing))
        else:
            if missing:
                translations.update(translate_titles(missing))
            write_if_changed(REPORT, render(feed, translations))
