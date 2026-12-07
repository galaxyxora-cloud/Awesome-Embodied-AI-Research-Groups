"""Import source-listed papers after matching an official conference record."""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlencode, urljoin, urlsplit

from maintain_upstreams import CONFIG, PAPER_NOTES, ROOT, PaperNotesIndex, fetch, repo_id
from maintain_translations import translate_titles


FEED = CONFIG.with_name("paper-feed.json")
REPORT = ROOT / "auto-papers.md"
TRANSLATIONS = CONFIG.with_name("title_translations.json")
PAPER_SITE = "https://galaxyxora-cloud.github.io/Awesome-Embodied-AI-Research-Groups/"
ARXIV_SEARCH = "https://arxiv.org/search/"

TOPICS = {
    "vla": {"en": "Vision-Language-Action (VLA)", "zh": "视觉–语言–动作模型", "short": "VLA"},
    "wam": {"en": "World Action Models (WAM)", "zh": "世界动作模型", "short": "WAM"},
    "uav": {"en": "UAVs", "zh": "无人机"},
    "arms": {"en": "Robot Arms", "zh": "机械臂"},
    "hands": {"en": "Dexterous Hands", "zh": "灵巧手"},
    "data": {"en": "Data and Evaluation", "zh": "数据与评测"},
}
PREPRINT_QUERIES = {
    "vla": ("vision-language-action",),
    "wam": ("world action model", "world action models", "robot world model", "robot world models"),
    "uav": ("aerial navigation", "aerial manipulation", "drone navigation", "UAV navigation"),
    "arms": ("robotic manipulation", "robot arm", "bimanual manipulation"),
    "hands": ("dexterous manipulation", "dexterous hand", "in-hand manipulation"),
}
TOPIC_PATTERNS = {
    "vla": r"\b(?:[a-z0-9]+[-_])?vla\b|vision[\W_]+language[\W_]+action",
    "wam": r"world[\W_]*action|robot[\w -]*world model|embodied world model|video[\W_]+action|video (?:prediction|generation).{0,45}(?:manipulat|visuomotor|robot)",
    "uav": r"\buavs?\b|\bdrones?\b|quadrotor|unmanned aerial|aerial (?:robot|navigation|manipulation|vision|vehicle)",
    "arms": r"robot(?:ic)? (?:arm|manipulation|grasp)|bimanual|dual[- ]arm|tabletop manipulation|visuomotor (?:control|policy)",
    "hands": r"robotic hands?|robot hands?|multifinger|multi[- ]finger|dexterous (?:hand|grasp|manipulation)|cross[- ]hand|hand[- ]centric|in[- ]hand|dexgrasp|dexumi|unidex",
}
RULES = {name: re.compile(pattern, re.I) for name, pattern in TOPIC_PATTERNS.items()}
RELATED_WAM = re.compile(r"world models?.{0,35}(?:policy|control|robot|manipulation)|(?:control|robot|manipulation).{0,35}world models?", re.I)
YEAR = re.compile(r'<a id="y(\d{4})-(\w+)"></a>')
CURATED = re.compile(r'<a id="conf-[^"]+"></a>\[([^\]]+)\]\((https://[^\s)]+)\)')
LINK = re.compile(r'\[([^\]\n]+)\]\((https://[^\s)]+)\)')
MLR = {2024: {"ICML": 235, "CoRL": 270}, 2025: {"ICML": 267, "CoRL": 305}, 2026: {"ICML": 306}}


class Links(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.links = []
        self.href = ""
        self.parts = []
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.href = dict(attrs).get("href") or ""
            self.parts = []

    def handle_data(self, text):
        if self.href:
            self.parts.append(text)

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            label = " ".join("".join(self.parts).split())
            self.links.append((self.href, label))
            self.href = ""


def text(value):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", value)).split())


def title_key(title):
    return "".join(char for char in unescape(title).casefold() if char.isalnum())


def topics(title, *, robotics=False):
    result = [name for name, pattern in RULES.items() if pattern.search(title)]
    if "wam" not in result and (RELATED_WAM.search(title) or (robotics and re.search(r"\bworld models?\b", title, re.I))):
        result.append("wam")
    return result


def data_url(link):
    url = urlsplit(link)
    return url.scheme == "https" and bool(url.hostname) and not url.username and not url.password


def publication_key(url):
    parts = urlsplit(url)
    path = parts.path
    if parts.hostname and parts.hostname.endswith("thecvf.com"):
        path = re.sub(r"/(?:html|papers)/", "/", path)
        path = re.sub(r"\.(?:html|pdf)$", "", path)
    elif parts.hostname == "roboticsproceedings.org" or parts.hostname == "www.roboticsproceedings.org":
        return "rss" + re.sub(r"\.(?:html|pdf)$", "", path)
    elif parts.hostname == "arxiv.org":
        path = re.sub(r"^/(?:pdf|abs)/", "/", path)
        path = re.sub(r"(?:v\d+)?(?:\.pdf)?$", "", path)
    return f"{parts.hostname}{path.rstrip('/')}"


def curated_papers():
    rows = []
    year = group = None
    for line in (ROOT / "conference-papers.md").read_text(encoding="utf-8").splitlines():
        section = YEAR.search(line)
        if section:
            year, group = int(section[1]), section[2]
        item = CURATED.search(line)
        if not item:
            continue
        cells = line.strip("| ").split(" | ")
        title, link = item.groups()
        main_url = link
        if "openaccess.thecvf.com" in link and "/papers/" in link and link.endswith("_paper.pdf"):
            main_url = link.replace("/papers/", "/html/").removesuffix(".pdf") + ".html"
        tags = [group if group != "hand" else "hands"]
        detail, _, positioning = cells[2].partition("<br><sub>")
        tags.extend(tag for tag in topics(title) if tag not in tags)
        for tag, words in (("arms", r"机械臂|双臂|单臂"), ("hands", r"多指|灵巧手"), ("uav", r"无人机|空中导航|空中操作")):
            if tag not in tags and re.search(words, positioning):
                tags.append(tag)
        rows.append({
            "title": title, "year": year, "venue": cells[1], "topics": tags,
            "paper": link, "official": main_url, "detail": detail,
            "detail_zh": positioning.removesuffix("</sub>"), "kind": "curated",
        })
    return rows


def safe_fetch(url):
    try:
        return fetch(url)
    except (OSError, RuntimeError) as error:
        print(f"Source unavailable: {error}", flush=True)
        return ""


def mlr_volumes(years):
    volumes = {year: MLR.get(year, {}).copy() for year in years}
    if all({"CoRL", "ICML"} <= set(entries) for entries in volumes.values()):
        return volumes
    for entry in re.findall(r"<li\b[^>]*>(.*?)</li>", safe_fetch("https://proceedings.mlr.press/"), re.S):
        label = text(entry)
        volume = re.search(r"\bVolume (\d+)\b", label)
        conference = re.search(
            r"\b(ICML|CoRL|International Conference on Machine Learning|Conference on Robot Learning) (20\d{2})\b",
            label,
        )
        if volume and conference and "workshop" not in label.lower():
            year = int(conference[2])
            if year in volumes:
                venue = "ICML" if conference[1] in {"ICML", "International Conference on Machine Learning"} else "CoRL"
                volumes[year].setdefault(venue, int(volume[1]))
    return volumes


def official_sources(editions, years):
    sources = []
    for year, volumes in mlr_volumes(years).items():
        for venue, volume in volumes.items():
            sources.append((venue, year, "mlr", f"https://proceedings.mlr.press/v{volume}/"))
        sources.append(("RSS", year, "rss", f"https://roboticsproceedings.org/rss{year-2004:02d}/"))
    for year, venue in sorted(editions):
        if year not in years:
            continue
        if venue in {"CVPR", "ICCV"}:
            sources.append((venue, year, "cvf", f"https://openaccess.thecvf.com/{venue}{year}?day=all"))
        elif venue == "ICLR":
            sources.append((venue, year, "book", f"https://proceedings.iclr.cc/paper_files/paper/{year}"))
        elif venue == "NeurIPS":
            sources.append((venue, year, "book", f"https://proceedings.neurips.cc/paper_files/paper/{year}"))
            sources.append((venue, year, "event", f"https://neurips.cc/virtual/{year}/papers.html"))
        elif venue == "ECCV":
            sources.append((venue, year, "eccv", f"https://eccv.ecva.net/Conferences/{year}/AcceptedPapers"))
    if 2024 in years:
        sources.append(("ECCV", 2024, "ecva", "https://www.ecva.net/papers.php"))
    return sources


def official_index(source):
    venue, year, kind, address = source
    html = safe_fetch(address)
    papers = []
    if kind == "mlr":
        for block in re.split(r'<div class="paper">', html)[1:]:
            name = re.search(r'<p class="title">(.*?)</p>', block, re.S)
            if not name:
                continue
            links = Links(block).links
            official = next((url for url, label in links if label == "abs"), "")
            original = next((url for url, label in links if label == "Download PDF"), "")
            if urlsplit(official).hostname == "proceedings.mlr.press" and data_url(original):
                papers.append((text(name[1]), official, original))
    elif kind == "ecva":
        blocks = re.split(r'<dt class="ptitle">', html)[1:]
        for block in blocks:
            articles = Links(block).links
            if not articles:
                continue
            href, name = articles[0]
            pdf = next((url for url, label in articles if label.lower() == "pdf"), "")
            if f"eccv_{year}/" in href and pdf:
                papers.append((name, urljoin(address, href), urljoin(address, pdf)))
    else:
        for href, name in Links(html).links:
            if not name:
                continue
            link = urljoin(address, href)
            candidate = urlsplit(link)
            if candidate.hostname != urlsplit(address).hostname:
                continue
            path = candidate.path
            pdf = ""
            if kind == "rss" and re.fullmatch(rf"/rss{year-2004:02d}/p\d+\.html", path):
                pdf = link.removesuffix(".html") + ".pdf"
            elif kind == "cvf" and re.fullmatch(rf"/content/{venue}{year}/html/[^/]+_paper\.html", path):
                pdf = link.replace("/html/", "/papers/").removesuffix(".html") + ".pdf"
            elif kind == "book" and re.fullmatch(rf"/paper_files/paper/{year}/hash/[a-f0-9]+-Abstract-[^/]+\.html", path):
                pdf = link.replace("/hash/", "/file/").replace("-Abstract-", "-Paper-").removesuffix(".html") + ".pdf"
            elif kind in {"event", "eccv"} and re.fullmatch(rf"/virtual/{year}/(?:loc/[^/]+/)?poster/\d+/?", path):
                papers.append((name, link, ""))
            if pdf:
                papers.append((name, link, pdf))
    if html and not papers:
        print(f"No official paper titles parsed: {address}", flush=True)
    print(f"{venue} {year} {kind}: {len(papers)} official records", flush=True)
    return [(title, year, venue, official, pdf) for title, official, pdf in papers]


def notes_candidates(edition, category):
    year, venue = edition
    address = f"{PAPER_NOTES}{venue}{year}/{category}/"
    prefix = urlsplit(address).path
    for href, title in Links(safe_fetch(address)).links:
        link = urljoin(address, href)
        target = urlsplit(link)
        if target.hostname != "papernotes.org" or not re.fullmatch(re.escape(prefix) + r"[^/]+/?", target.path):
            continue
        tags = topics(title, robotics=category == "robotics")
        if tags:
            yield {"title": title, "topics": tags, "source": link, "year": year, "venue": venue}


def github_candidates(spec):
    repo = repo_id(spec["repo"])
    filename = spec["file"]
    if not re.fullmatch(r"(?:[a-zA-Z0-9_.-]+/)*[a-zA-Z0-9_.-]+\.md", filename) or ".." in filename.split("/"):
        raise ValueError(f"Invalid upstream Markdown path: {filename}")
    address = f"https://raw.githubusercontent.com/{repo}/main/{filename}"
    for line in safe_fetch(address).splitlines():
        front = line.split("|", 2)[1].strip() if line.startswith("|") else ""
        quoted = re.findall(r'["“]([^"”]{9,220})["”]', line)
        names = quoted + [name for name, _ in LINK.findall(line)]
        if front and not front.startswith("["):
            names.append(front.replace("**", "").strip(" *"))
            subtitle = re.search(r"\*\*[^*]+\*\*\s*[-–:]\s*\*?(.+)", front)
            if subtitle:
                names.append(subtitle[1].strip(" *"))
        for raw in names:
            name = text(raw)
            tags = topics(name, robotics=True)
            if tags and 10 <= len(name) <= 250:
                yield {
                    "title": name, "topics": tags,
                    "source": f"https://github.com/{repo}/blob/main/{filename}",
                    "year": None, "venue": None,
                }


def event_original(address):
    html = safe_fetch(address)
    for href, label in Links(html).links:
        url = urljoin(address, href)
        parts = urlsplit(url)
        if data_url(url) and (
            (parts.hostname == "arxiv.org" and re.fullmatch(r"/(?:abs|pdf)/\d{4}\.\d{4,5}(?:v\d+)?(?:\.pdf)?", parts.path))
            or (parts.hostname in {"media.neurips.cc", "neurips.cc", "eccv.ecva.net", "www.ecva.net"} and parts.path.endswith(".pdf") and re.search("paper|download|pdf", label, re.I))
        ):
            return url
    return ""


def ordering(row):
    return (-row["year"], row["venue"].casefold(), row["title"].casefold())


def refresh(collect_only=False):
    latest = datetime.now(timezone(timedelta(hours=8))).year
    years = range(latest - 2, latest + 1)
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    index = PaperNotesIndex()
    index.feed(safe_fetch(PAPER_NOTES))
    known = ROOT / "upstream-updates.md"
    if known.exists():
        for venue, year in re.findall(r"https://papernotes\.org/([A-Za-z]+)(20\d{2})/", known.read_text(encoding="utf-8")):
            index.editions.add((int(year), venue))
    supported = {"CVPR", "ICCV", "ECCV", "ICLR", "NeurIPS", "ICML", "CoRL", "RSS"}
    editions = {item for item in index.editions if item[0] in years and item[1] in supported}
    args = [(item, category) for item in sorted(editions) for category in ("robotics", "video_generation")]
    with ThreadPoolExecutor(max_workers=8) as pool:
        official_jobs = [pool.submit(official_index, spec) for spec in official_sources(editions, years)]
        note_jobs = [pool.submit(lambda pair: list(notes_candidates(*pair)), pair) for pair in args]
        github_jobs = [pool.submit(lambda spec: list(github_candidates(spec)), spec) for spec in config["paper_sources"]]
        registry = defaultdict(list)
        for future in official_jobs:
            for record in future.result():
                registry[title_key(record[0])].append(record)
        candidates = [row for future in [*note_jobs, *github_jobs] for row in future.result()]
    if not registry or not candidates:
        raise RuntimeError("No official records or upstream candidates were read; previous paper feed retained.")

    curated = curated_papers()
    curated_ids = {publication_key(row["official"]) for row in curated}
    curated_titles = {title_key(row["title"]) for row in curated}
    old = json.loads(FEED.read_text(encoding="utf-8")) if FEED.exists() else {"papers": [], "pending": []}
    accepted = {}
    pending = {}
    for row in old["papers"]:
        key = title_key(row["title"])
        tags = topics(row["title"], robotics="/robotics/" in row["source"] or row["source"].startswith("https://github.com/"))
        if tags and key not in curated_titles and publication_key(row["official"]) not in curated_ids:
            accepted[key] = {**row, "topics": tags}
    for row in old["pending"]:
        tags = topics(row["title"], robotics="/robotics/" in row["source"] or row["source"].startswith("https://github.com/"))
        if tags:
            pending[title_key(row["title"])] = {**row, "topics": tags}

    # Prefer a dated PaperNotes category and then preserve stable source ordering.
    candidates.sort(key=lambda row: (-(row["year"] or 0), row["source"]))
    remaining = {}
    for candidate in candidates:
        key = title_key(candidate["title"])
        if key in curated_titles or key in accepted:
            pending.pop(key, None)
            continue
        if candidate["venue"]:
            matches = [row for row in registry[key] if row[1:3] == (candidate["year"], candidate["venue"])]
        else:
            matches = registry[key]
        if any(publication_key(row[3]) in curated_ids for row in matches):
            pending.pop(key, None)
            continue
        pending.setdefault(key, candidate)
        if matches and len({row[1:3] for row in matches}) == 1:
            record = max(matches, key=lambda row: bool(row[4]))
            if key not in remaining or (record[4] and not remaining[key][1][4]):
                remaining[key] = (candidate, record)

    with ThreadPoolExecutor(max_workers=8) as pool:
        jobs = {key: pool.submit(event_original, record[3]) for key, (_, record) in remaining.items() if not record[4]}
        for key, (candidate, (title, year, venue, official, pdf)) in remaining.items():
            original = pdf or jobs[key].result()
            if original:
                accepted[key] = {
                    "title": title, "year": year, "venue": venue, "topics": candidate["topics"],
                    "paper": original, "official": official, "kind": "auto", "source": candidate["source"],
                }
                pending.pop(key, None)

    pending_rows = sorted(
        (row for key, row in pending.items() if key not in curated_titles and key not in accepted),
        key=lambda row: (-(row["year"] or 0), row["title"].casefold()),
    )
    payload = {"papers": sorted(accepted.values(), key=ordering), "pending": pending_rows[:40]}
    if not collect_only:
        render_papers(payload)
    write_if_changed(FEED, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(payload['papers'])} automatically verified papers, {len(payload['pending'])} displayed review leads.")


def write_if_changed(path, content):
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8", newline="\n")


def field(value):
    return value.replace("&", "&amp;").replace("<", "&lt;").replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")


def pair(english, chinese):
    return f"{english}<br><sub>{chinese}</sub>"


def preprint_links():
    for tag, phrases in PREPRINT_QUERIES.items():
        label = TOPICS[tag]
        params = urlencode({
            "query": " OR ".join(f'"{phrase}"' for phrase in phrases),
            "searchtype": "all",
            "abstracts": "hide",
            "order": "-announced_date_first",
        })
        yield label.get("short", label["en"]), label["zh"], f"{ARXIV_SEARCH}?{params}"
    yield "Recent Robotics", "机器人学近期论文", "https://arxiv.org/list/cs.RO/recent"
    yield "Search arXiv", "arXiv 关键词检索", ARXIV_SEARCH


def track_labels(tags):
    english = " · ".join(TOPICS[tag]["en"] for tag in tags)
    chinese = " · ".join(TOPICS[tag]["zh"] for tag in tags)
    return pair(english, chinese)


def translation_cache():
    return json.loads(TRANSLATIONS.read_text(encoding="utf-8"))


def missing_titles(feed, translations):
    rows = [*merged_papers(feed), *feed["pending"]]
    return sorted({row["title"] for row in rows if not translations.get(row["title"])})


def require_translations(feed):
    translations = translation_cache()
    missing = missing_titles(feed, translations)
    if missing:
        raise ValueError(f"Missing Chinese paper titles: {', '.join(missing)}")
    return translations


def read_feed():
    return json.loads(FEED.read_text(encoding="utf-8"))


def render_papers(feed):
    translations = require_translations(feed)
    write_if_changed(REPORT, report(feed, translations))
    build_repo_index(feed, translations)


def report(payload, translations):
    lines = [
        "# Automatic Paper Feed", "", "*上游论文自动收录*", "",
        pair("[Repository Guide](README.md) · [Curated Papers](conference-papers.md) · [Upstream Updates](upstream-updates.md)",
             "[返回目录](README.md) · [人工精选论文](conference-papers.md) · [上游更新](upstream-updates.md)"), "",
        "The monthly sync finds candidates in PaperNotes and upstream repositories. It checks the title and venue against official proceedings or conference records and links to the paper. A paper can have more than one research tag.", "",
        "*每月同步从 PaperNotes 和上游仓库发现候选，根据官方论文集或会议页面核对题名和会议，并附上论文原文。每篇论文可以归入多个研究方向。*",
        "",
        "The sync uses [Helsinki-NLP OPUS-MT](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh) to translate new titles. Corrections to the [Chinese title list](.github/title_translations.json) are used in later runs.", "",
        "*自动同步使用 [Helsinki-NLP OPUS-MT](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh) 翻译新增题名。后续运行会沿用[中文题名清单](.github/title_translations.json)中的人工修订。*", "",
        pair("[Verified Papers](#verified-papers) · [Pending Review](#review-leads)",
             "[正式收录](#verified-papers) · [待核验候选](#review-leads)"), "",
        '<a id="verified-papers"></a>', "", "## Verified Papers", "", "*正式收录*", "",
        f"| {pair('Paper', '论文')} | {pair('Research Track', '方向')} | {pair('Venue', '会议')} | {pair('Paper Link', '原文')} | {pair('Discovery Source', '发现来源')} |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in payload["papers"]:
        tags = track_labels(row["topics"])
        title = pair(field(row["title"]), field(translations[row["title"]]))
        paper = pair(f"[Paper]({row['paper']})", f"[论文原文]({row['paper']})")
        source = pair(f"[Upstream]({row['source']})", f"[上游]({row['source']})")
        lines.append(f"| {title} | {tags} | [{row['venue']} {row['year']}]({row['official']}) | {paper} | {source} |")
    lines.extend([
        "", '<a id="review-leads"></a>', "", "## Pending Review", "", "*待核验候选*", "",
        "Up to 40 candidates are shown. The venue hints come from upstream sources. Inclusion requires verifying the title, venue, and paper link.", "",
        "*最多显示 40 条候选。会议线索来自上游来源，正式收录前需要核对题名、会议和论文原文。*", "",
        f"| {pair('Candidate Paper', '候选论文')} | {pair('Research Track', '方向')} | {pair('Venue Hint', '会议线索')} | {pair('Source', '来源')} |",
        "| --- | --- | --- | --- |",
    ])
    for row in payload["pending"]:
        tags = track_labels(row["topics"])
        title = pair(field(row["title"]), field(translations[row["title"]]))
        hint = f"{row['venue']} {row['year']}" if row["venue"] else pair("Upstream list", "上游清单")
        source = pair(f"[Source]({row['source']})", f"[来源]({row['source']})")
        lines.append(f"| {title} | {tags} | {hint} | {source} |")
    return "\n".join(lines) + "\n"


def merged_papers(feed):
    return sorted([*curated_papers(), *feed["papers"]], key=ordering)


def index_entry(row, translated_title):
    title = f"[{field(row['title'])}]({row['paper']})"
    conference = field(f"{row['venue']} {row['year']}")
    if row["paper"] != row["official"]:
        conference = f"[{conference}]({row['official']})"
    sources = [title, conference]
    chinese = field(translated_title)
    if row.get("source", "").startswith(PAPER_NOTES):
        sources.append(f"[PaperNotes reading notes]({row['source']})")
        chinese += f" · [中文导读]({row['source']})"
    return "- " + pair(" · ".join(sources), chinese)


def build_repo_index(feed, translations):
    start = "<!-- BEGIN GENERATED PAPER INDEX -->"
    end = "<!-- END GENERATED PAPER INDEX -->"
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(start) >= readme.index(end):
        raise ValueError("README paper-index markers are missing, repeated, or out of order.")

    rows = merged_papers(feed)
    curated_count = sum(row["kind"] == "curated" for row in rows)
    auto_count = len(rows) - curated_count
    totals = pair(f"**{len(rows)} papers** · {curated_count} curated · {auto_count} verified automatically",
                  f"**{len(rows)} 篇论文** · {curated_count} 篇人工精选 · {auto_count} 篇自动核验")
    preview_order = sorted(rows, key=lambda row: (-row["year"], row["kind"] != "curated", *ordering(row)[1:]))
    groups = {tag: [row for row in preview_order if tag in row["topics"]] for tag in TOPICS}
    overview = [
        '<a id="paper-index"></a>', "",
        "## Paper Index", "", "*论文索引*", "",
        totals, "",
        "Choose a research track to jump to its preview. Select a paper title to open the original.", "",
        "*选择研究方向可跳至该方向的预览列表，点击论文标题可打开原文。*", "",
        f"| {pair('Research Track', '研究方向')} | {pair('Indexed', '已收录')} | {pair('Recent Paper', '近期论文')} |",
        "| --- | ---: | --- |",
    ]
    for tag, label in TOPICS.items():
        group = groups[tag]
        example = "—"
        if group:
            sample = next((row for row in group if row["year"] == group[0]["year"] and row["topics"] == [tag]), group[0])
            example = pair(f"[{field(sample['title'])}]({sample['paper']})", field(translations[sample["title"]]))
        track = pair(f"[{label['en']}](#index-{tag})", label["zh"])
        overview.append(f"| {track} | {len(group)} | {example} |")
    overview.extend([
        "", pair("**[Full Repository Index](paper-index.md)** · [By Conference and Year](conference-papers.md) · [Pending Review](auto-papers.md#review-leads)",
                 "[仓库内完整索引](paper-index.md) · [按会议与年份](conference-papers.md) · [待核验候选](auto-papers.md#review-leads)"), "",
    ])
    searches = list(preprint_links())
    overview.extend([
        "### Preprint Search", "", "*预印本检索*", "",
        pair("**[Weekly Preprint Digest](preprints.md)** · Updated Mondays at 10:23 Beijing time",
             "[每周预印本速览](preprints.md) · 每周一北京时间 10:23 更新"), "",
        "Open a live arXiv search below to browse beyond the digest. Preprint discovery is separate from the verified paper index.", "",
        "*下方链接可浏览速览之外的 arXiv 实时结果。预印本检索与已核验论文索引分开。*", "",
        pair(" · ".join(f"[{en}]({url})" for en, _, url in searches),
             " · ".join(f"[{zh}]({url})" for _, zh, url in searches)), "",
    ])
    full = [
        "# Embodied AI Paper Index", "", "*具身智能论文索引*", "",
        pair("[Repository Home](README.md#paper-index) · [By Conference and Year](conference-papers.md) · [Pending Review](auto-papers.md#review-leads) · "
             f"[Search and Filter]({PAPER_SITE}) · [Preprint Search](README.md#preprint-search)",
             "[仓库首页](README.md#paper-index) · [按会议与年份](conference-papers.md) · [待核验候选](auto-papers.md#review-leads) · "
             f"[搜索和筛选]({PAPER_SITE}) · [预印本检索](README.md#preprint-search)"), "",
        totals, "",
        "Select a title to open the original paper. Papers spanning several tracks can appear in multiple sections.", "",
        "*点击标题可打开论文原文，跨方向论文可以出现在多个列表中。*", "",
        pair(*(" · ".join(f"[{label[lang]}](#papers-{tag})" for tag, label in TOPICS.items()) for lang in ("en", "zh"))), "",
    ]
    for tag, label in TOPICS.items():
        group = groups[tag]
        preview = group[:6]
        english, chinese = label["en"], label["zh"]
        see_all = f"paper-index.md#papers-{tag}"
        overview.extend([
            f'<a id="index-{tag}"></a>', "",
            "<details>",
            f"<summary>{pair(f'<strong>{english}</strong> · {len(preview)} recent papers', f'{chinese} · 近期 {len(preview)} 篇')}</summary>", "",
            *(index_entry(row, translations[row["title"]]) for row in preview), "",
            pair(f"[See all {len(group)} papers →]({see_all})", f"[查看本方向全部 {len(group)} 篇论文]({see_all})"), "",
            "</details>", "",
        ])
        full.extend([
            f'<a id="papers-{tag}"></a>', "",
            f"## {english} · {len(group)} papers", "", f"*{chinese} · {len(group)} 篇*", "",
            *(index_entry(row, translations[row["title"]]) for row in group), "",
        ])
    beginning, rest = readme.split(start, 1)
    _, ending = rest.split(end, 1)
    updated_readme = beginning + start + "\n\n" + "\n".join(overview) + "\n" + end + ending
    write_if_changed(ROOT / "paper-index.md", "\n".join(full))
    write_if_changed(readme_path, updated_readme)


def build_site(destination, feed):
    translations = require_translations(feed)
    destination.mkdir(parents=True, exist_ok=True)
    source = CONFIG.with_name("site")
    for name in ("styles.css", "app.js"):
        shutil.copyfile(source / name, destination / name)
    index = (source / "index.html").read_text(encoding="utf-8")
    searches = "\n".join(
        f'          <a href="{escape(url)}">{escape(en)}<span class="translation" lang="zh-CN">{escape(zh)}</span></a>'
        for en, zh, url in preprint_links()
    )
    write_if_changed(destination / "index.html", index.replace("          <!-- PREPRINT SEARCH LINKS -->", searches))
    data = {
        "topics": TOPICS,
        "papers": [{**row, "title_zh": translations[row["title"]]} for row in merged_papers(feed)],
        "pending": [{**row, "title_zh": translations[row["title"]]} for row in feed["pending"]],
    }
    (destination / "papers.json").write_text(json.dumps(data, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("refresh", "build-site", "build-repo-index", "render-papers", "missing-title-translations", "translate-titles"))
    parser.add_argument("--collect-only", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    options = parser.parse_args()
    if options.command == "refresh":
        refresh(collect_only=options.collect_only)
    else:
        feed = read_feed()
        if options.command == "build-repo-index":
            build_repo_index(feed, require_translations(feed))
        elif options.command == "render-papers":
            render_papers(feed)
        elif options.command == "build-site":
            build_site(options.output, feed)
        else:
            translations = translation_cache()
            missing = missing_titles(feed, translations)
            if options.command == "missing-title-translations":
                print(len(missing))
            elif missing:
                translations.update(translate_titles(missing))
                write_if_changed(TRANSLATIONS, json.dumps(translations, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
