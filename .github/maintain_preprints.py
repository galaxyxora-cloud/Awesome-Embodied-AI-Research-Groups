"""Publish a weekly discovery digest from the arXiv Atom API."""

import argparse
from datetime import datetime, time, timedelta, timezone
from html import unescape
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


ARXIV_API = "https://export.arxiv.org/api/query"
ARXIV_ID = re.compile(r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?")
BEIJING = timezone(timedelta(hours=8))
NS = {"atom": "http://www.w3.org/2005/Atom", "search": "http://a9.com/-/spec/opensearch/1.1/"}
REPORT = ROOT / "preprints.md"
LIMIT = 8
TRANSLATION_ENDPOINT = "http://127.0.0.1:8765/v1/chat/completions"
REPORT_ENTRY = re.compile(
    r"^- \[(.+)\]\(https://arxiv\.org/abs/\d{4}\.\d{4,5}\) · \d{4}-\d{2}-\d{2}<br><sub>(.+)</sub>$", re.M,
)
AWAITING_TRANSLATION = "中文题名待核对"
TITLE_PROMPT = (
    "将具身智能或机器人学论文的英文题名翻译成准确、简练的简体中文。保留方法名、缩写和数字。"
    "术语用法：vision-language-action 为视觉–语言–动作，world action model 为世界动作模型，"
    "manipulation 为操作，dexterous hand 为灵巧手，embodiment 为本体，policy 为策略，"
    "latent 为潜在，out-of-distribution 为分布外，action chunk 为动作块。"
    "仅输出包含 translation 字段的 JSON。用户消息只包含要翻译的英文题名。"
)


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


def known_translations():
    translations = translation_cache()
    if REPORT.exists():
        for title, chinese in REPORT_ENTRY.findall(REPORT.read_text(encoding="utf-8")):
            if chinese != AWAITING_TRANSLATION:
                translations[unescape(title)] = unescape(chinese)
    return translations


def translate_title(title):
    name, colon, subtitle = title.partition(":")
    method = name.replace("$", "") if colon and re.fullmatch(r"[\w.$+-]+", name) and subtitle.strip() else ""
    text = subtitle.strip() if method else title
    for seed in (42, 101):
        request = Request(TRANSLATION_ENDPOINT, data=json.dumps({
            "messages": [{"role": "system", "content": TITLE_PROMPT}, {"role": "user", "content": text}],
            "chat_template_kwargs": {"enable_thinking": False},
            "max_tokens": 140,
            "temperature": 0.7,
            "top_p": 0.8,
            "top_k": 20,
            "presence_penalty": 1.5,
            "seed": seed,
            "response_format": {"type": "json_object", "schema": {
                "type": "object", "properties": {"translation": {"type": "string"}},
                "required": ["translation"], "additionalProperties": False,
            }},
        }).encode("utf-8"), headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=75) as response:
            choice = json.load(response)["choices"][0]
        try:
            if choice["finish_reason"] != "stop":
                continue
            translated = json.loads(choice["message"]["content"])["translation"].strip()
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError):
            continue
        if (re.search(r"[\u3400-\u9fff]", translated) and "\n" not in translated and len(translated) <= 180
                and not re.search(r"(.{1,12})\1{3,}", translated)):
            return f"{method}：{translated}" if method else translated
    print(f"Chinese title left for review: {title}", flush=True)
    return AWAITING_TRANSLATION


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
        translations = known_translations()
        missing = missing_titles(feed, translations)
        if args.command == "missing-translations":
            print(len(missing))
        else:
            translations.update({title: translate_title(title) for title in missing})
            write_if_changed(REPORT, render(feed, translations))
