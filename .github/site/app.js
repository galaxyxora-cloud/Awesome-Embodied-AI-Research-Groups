"use strict";

const byId = (name) => document.getElementById(name);
const query = byId("query");
const fields = { papers: ["year", "venue", "scope"], groups: ["region", "type"] };
const directory = "https://github.com/galaxyxora-cloud/Awesome-Embodied-AI-Research-Groups/blob/main/groups.md";
const groupWorks = new Set();
const pageSize = 18;
let index;
let view, direction, page, matching;
let shareTimer;

const preprints = byId("preprint-search");
if (location.hash === "#preprint-search") preprints.open = true;
byId("preprint-shortcut").addEventListener("click", () => { preprints.open = true; });

function element(tag, content, className) {
  const node = document.createElement(tag);
  if (content) node.textContent = content;
  if (className) node.className = className;
  return node;
}

function setLabel(node, en, zh) {
  node.textContent = en;
  if (zh) {
    const translation = element("span", zh, "translation");
    translation.lang = "zh-CN";
    node.append(translation);
  }
  return node;
}

function addLink(section, label, address) {
  if (!address?.startsWith("https://")) return;
  const anchor = setLabel(element("a"), ...label);
  anchor.href = address;
  section.append(anchor);
}

function tagsFor(row) {
  const tags = element("div", "", "paper-tags");
  for (const tag of row.topics) {
    const { en, zh, short = en } = index.topics[tag];
    tags.append(setLabel(element("span", "", "paper-tag"), short, zh));
  }
  return tags;
}

function makeGroup(row) {
  const item = element("article", "", "paper group");
  const meta = element("div", "", "paper-meta");
  const kind = row.kind === "academic" ? ["Academic", "高校与科研机构"] : ["Industry & open", "企业与开放研究"];
  meta.append(setLabel(element("span", "", "paper-venue"), row.region, row.region_zh),
    setLabel(element("span", "", "paper-origin"), ...kind));
  const title = element("h3");
  addLink(title, [row.title, row.title_zh], directory + "#" + row.id);
  item.append(meta, title, setLabel(element("p"), row.detail, row.detail_zh), tagsFor(row));
  const work = element("div", "", "work-links");
  work.append(setLabel(element("strong"), "Selected work", "代表工作"));
  const projects = element("div");
  for (const link of row.work) addLink(projects, [link.en, link.zh], link.url);
  work.append(projects);
  const sites = element("div", "", "paper-links");
  for (const link of row.sites) addLink(sites, [link.en + " ↗", link.zh], link.url);
  item.append(work, sites);
  return item;
}

function makePaper(row) {
  const item = element("article", "", "paper");
  const meta = element("div", "", "paper-meta");
  const venue = [row.venue, row.year].filter(Boolean).join(" ");
  const venueLabel = element("span", venue, "paper-venue");
  if (!venue) setLabel(venueLabel, "Venue unverified", "会议待核验");
  const origin = {
    curated: ["Curated", "人工精选"], auto: ["Auto-verified", "自动核验"], pending: ["Pending", "待核验"],
  };
  meta.append(venueLabel, setLabel(element("span", "", "paper-origin"), ...origin[row.kind]));

  const title = element("h3");
  addLink(title, [row.title], row.paper);
  if (!title.firstChild) title.textContent = row.title;
  item.append(meta, title);
  if (row.detail) item.append(setLabel(element("p"), row.detail, row.detail_zh));

  item.append(tagsFor(row));
  const links = element("div", "", "paper-links");
  if (row.paper && row.official && row.paper === row.official) {
    addLink(links, ["Paper and proceedings", "论文与会议出处"], row.paper);
  } else {
    addLink(links, ["Original paper", "论文原文"], row.paper);
    addLink(links, ["Official proceedings", "官方会议信息"], row.official);
  }
  const sourceLabel = row.source?.startsWith("https://papernotes.org/")
    ? ["PaperNotes reading notes", "PaperNotes 导读"] : ["Upstream source", "上游来源"];
  addLink(links, sourceLabel, row.source);
  // Only suggest a lookup for exact work labels, never infer authorship from a keyword.
  if (row.kind === "curated" && groupWorks.has(row.title)) {
    const url = new URL(location.pathname, location.origin);
    url.search = new URLSearchParams({ view: "groups", query: row.title });
    const lookup = setLabel(element("a"), "Find groups", "查找团队");
    lookup.href = url;
    links.append(lookup);
  }
  item.append(links);
  return item;
}

// Index fields separately so punctuation variants match without joining unrelated names.
function normalize(value) {
  return String(value).normalize("NFKD").toLowerCase().replace(/π/g, "pi").replace(/[^\p{L}\p{N}]/gu, "");
}

function searchable(row) {
  const labels = [row.title, row.title_zh, row.detail, row.detail_zh, row.year, row.venue];
  for (const tag of row.topics) labels.push(...Object.values(index.topics[tag]));
  if (row.work) {
    labels.push(row.id, row.region, row.region_zh, ...row.aliases);
    for (const region of row.regions) labels.push(...index.regions[region]);
    for (const link of [...row.work, ...row.sites]) labels.push(link.en, link.zh);
  }
  return labels.filter(Boolean).map(normalize).join("\n");
}

function searchState(target, withPage = true) {
  const state = new URLSearchParams();
  if (target === "groups") state.set("view", "groups");
  if (query.value) state.set("query", query.value);
  if (direction) state.set("direction", direction);
  if (target === view) {
    for (const name of fields[view]) {
      if (byId(name).value) state.set(name, byId(name).value);
    }
    if (withPage && page > 1) state.set("page", String(page));
  }
  return location.pathname + (state.size ? "?" + state : "");
}

function restore() {
  const params = new URLSearchParams(location.search);
  view = params.get("view") === "groups" ? "groups" : "papers";
  direction = Object.hasOwn(index.topics, params.get("direction")) ? params.get("direction") : "";
  page = Math.max(1, Number.parseInt(params.get("page"), 10) || 1);
  query.value = params.get("query") || "";
  for (const name of fields[view]) {
    const input = byId(name);
    input.value = params.get(name) || "";
    if (input.selectedIndex === -1) input.selectedIndex = 0;
  }
  const groups = view === "groups";
  byId("group-filters").hidden = !groups;
  byId("group-note").hidden = !groups;
  byId("paper-filters").hidden = groups;
  const title = groups ? ["Research Groups", "研究团队"] : ["Papers", "论文"];
  setLabel(byId("current-view"), ...title);
  setLabel(byId("search-label"), ...(groups ? ["Search Groups", "搜索团队"] : ["Search Papers", "搜索论文"]));
  query.placeholder = groups ? "Lab, name, project" : "Title, track, venue";
  document.title = "Embodied AI " + title.join(" · ");
  for (const name of Object.keys(fields)) {
    const link = byId("show-" + name);
    if (name === view) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  if (location.hash === "#preprint-search") preprints.open = true;
  render();
}

function activeFilters() {
  const applied = byId("applied");
  applied.replaceChildren();
  function chip(label, clear) {
    const button = element("button", label + " ×");
    button.type = "button";
    button.setAttribute("aria-label", "Remove filter / 移除条件 " + label);
    button.addEventListener("click", () => {
      clear();
      filterChanged();
      byId("toggle-filters").focus();
    });
    applied.append(button);
  }
  if (direction) {
    const track = index.topics[direction];
    chip((track.short || track.en) + " / " + track.zh, () => { direction = ""; });
  }
  for (const name of fields[view]) {
    const input = byId(name);
    if (input.value) chip(input.selectedOptions[0].text, () => { input.value = ""; });
  }
  byId("reset").disabled = !query.value && !applied.childElementCount;
}

function render() {
  const groups = view === "groups";
  const terms = query.value.split(/\s+/).map(normalize).filter(Boolean);
  const scope = byId("scope").value;
  const pending = !groups && scope === "pending";
  const rows = pending ? index.pending : index[view];
  const matchesQuery = (row) => terms.every((term) => row.search.includes(term));
  const matchesTrack = (row) => !direction || row.topics.includes(direction);
  const filtered = rows.filter((row) => {
    if (groups) {
      if (byId("type").value && row.kind !== byId("type").value) return false;
      if (byId("region").value && !row.regions.includes(byId("region").value)) return false;
    } else {
      if (scope && row.kind !== scope) return false;
      if (byId("year").value && String(row.year) !== byId("year").value) return false;
      if (byId("venue").value && row.venue !== byId("venue").value) return false;
    }
    return matchesQuery(row);
  });
  matching = filtered.filter(matchesTrack);
  const pages = Math.max(1, Math.ceil(matching.length / pageSize));
  page = Math.min(page, pages);
  const start = (page - 1) * pageSize;
  const cards = matching.slice(start, start + pageSize).map(groups ? makeGroup : makePaper);
  if (!cards.length) {
    const empty = element("div", "", "empty");
    empty.append(setLabel(element("p"), "Try another keyword or remove a filter.", "换个关键词，或移除一项筛选条件。"));
    const reset = setLabel(element("button"), "Clear filters", "清除筛选");
    reset.type = "button";
    reset.addEventListener("click", resetFilters);
    empty.append(reset);
    const other = groups ? "papers" : "groups";
    if (terms.length && index[other].some((row) => matchesQuery(row) && matchesTrack(row))) {
      const alternative = setLabel(element("a"), ...(groups
        ? ["See matching papers", "查看匹配的论文"] : ["See matching groups", "查看匹配的团队"]));
      alternative.href = searchState(other);
      empty.append(alternative);
    }
    cards.push(empty);
  }
  byId("papers").replaceChildren(...cards);
  const count = matching.length;
  const range = (start + 1) + "–" + Math.min(start + pageSize, count);
  const label = groups ? ["groups", " 个团队"] : pending ? ["pending", " 篇待核验"] : ["papers", " 篇论文"];
  setLabel(byId("summary"),
    count + " " + (count === 1 ? label[0].replace(/s$/, "") : label[0]) + (pages > 1 ? " · " + range : ""),
    count + label[1] + (pages > 1 ? " · 显示 " + range : ""));
  byId("pagination").hidden = pages === 1;
  byId("previous").disabled = page === 1;
  byId("next").disabled = page === pages;
  byId("page-count").textContent = page + " / " + pages;
  for (const button of byId("topic-options").children) {
    const tag = button.dataset.topic;
    button.setAttribute("aria-pressed", String(tag === direction));
    button.querySelector(".facet-count").textContent = tag
      ? filtered.filter((row) => row.topics.includes(tag)).length : filtered.length;
  }
  activeFilters();
  byId("export").disabled = !count;
  byId("share").disabled = false;
  resetShare();
  for (const name of Object.keys(fields)) byId("show-" + name).href = searchState(name);
  const url = searchState(view) + location.hash;
  if (url !== location.pathname + location.search + location.hash) history.replaceState(null, "", url);
}

function filterChanged() {
  page = 1;
  render();
}

function resetFilters() {
  query.value = direction = "";
  for (const name of fields[view]) byId(name).value = "";
  filterChanged();
  query.focus();
}

function resetShare() {
  clearTimeout(shareTimer);
  byId("share-url").hidden = true;
  setLabel(byId("share-label"), "Copy link", "复制链接");
}

async function share() {
  resetShare();
  const address = location.href;
  try {
    await navigator.clipboard.writeText(address);
    if (address !== location.href) return;
    setLabel(byId("share-label"), "Copied", "已复制");
    shareTimer = setTimeout(resetShare, 2000);
  } catch {
    if (address !== location.href) return;
    const field = byId("share-url");
    field.hidden = false;
    field.value = address;
    field.focus();
    field.select();
  }
}

// Export every match, including rows on the other result pages.
function exportResults() {
  const groups = view === "groups";
  const name = groups ? "Research groups / 研究团队" :
    byId("scope").value === "pending" ? "Pending review / 待核验" : "Papers / 论文";
  const source = location.origin + searchState(view, false);
  const lines = ["# Embodied AI · " + name, "", "[Search / 检索链接](" + source + ")", ""];
  const escape = (s) => s.replace(/[\\[\]*_<>]/g, "\\$&");
  const link = (label, url) => "[" + escape(label) + "](<" + url + ">)";
  for (const row of matching) {
    if (groups) {
      const title = [row.title, row.title_zh].filter(Boolean).join(" / ");
      lines.push("## " + link(title, directory + "#" + row.id), "",
        [row.region, row.region_zh].join(" / "), "",
        escape(row.detail) + "  ", escape(row.detail_zh), "");
      for (const [key, label] of [["work", "Selected work / 代表工作"], ["sites", "Sources / 来源"]]) {
        const entries = row[key].map((item) => link([item.en, item.zh].filter(Boolean).join(" / "), item.url));
        lines.push("- **" + label + "** " + entries.join(" · "));
      }
    } else {
      lines.push("## " + (row.paper ? link(row.title, row.paper) : escape(row.title)), "",
        [row.venue, row.year, row.kind].filter(Boolean).join(" · "), "");
      if (row.detail) lines.push(escape(row.detail), escape(row.detail_zh || ""), "");
      if (row.official && row.official !== row.paper) lines.push("- " + link("Proceedings / 会议出处", row.official));
      if (row.source) lines.push("- " + link("Source / 来源", row.source));
    }
    lines.push("");
  }
  const file = new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" });
  const download = element("a");
  download.href = URL.createObjectURL(file);
  download.download = "embodied-ai-" + view + ".md";
  download.click();
  setTimeout(() => URL.revokeObjectURL(download.href), 1000);
}

function init(data) {
  index = data;
  for (const row of index.pending) row.kind = "pending";
  const combined = [...index.papers, ...index.pending];
  for (const row of [...combined, ...index.groups]) row.search = searchable(row);
  for (const group of index.groups) {
    for (const item of group.work) groupWorks.add(item.en.replace(/ \(collaboration\)$/, ""));
  }
  byId("verified-count").textContent = index.papers.length;
  byId("group-count").textContent = index.groups.length;
  for (const name of ["year", "venue"]) {
    const values = [...new Set(combined.map((row) => row[name]).filter(Boolean))];
    values.sort(name === "year" ? (a, b) => b - a : undefined);
    for (const value of values) byId(name).add(new Option(String(value), value));
  }
  for (const option of byId("scope").options) {
    const count = option.value ? combined.filter((row) => row.kind === option.value).length : index.papers.length;
    option.text += " (" + count + ")";
  }
  for (const [key, labels] of Object.entries(index.regions)) {
    byId("region").add(new Option(labels.join(" / "), key));
  }
  const labels = { "": { en: "All Tracks", zh: "全部方向" }, ...index.topics };
  for (const [key, { en, zh, short = en }] of Object.entries(labels)) {
    const button = element("button");
    button.append(setLabel(element("span"), short, zh), element("span", "", "facet-count"));
    if (short !== en) button.title = en;
    button.type = "button";
    button.dataset.topic = key;
    button.addEventListener("click", () => { direction = key; filterChanged(); });
    byId("topic-options").append(button);
  }
  query.addEventListener("input", filterChanged);
  for (const [name, options] of Object.entries(fields)) {
    for (const id of options) byId(id).addEventListener("change", filterChanged);
    const link = byId("show-" + name);
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
      event.preventDefault();
      if (view === name) return;
      history.pushState(null, "", link.href);
      restore();
    });
  }
  window.addEventListener("popstate", restore);
  byId("reset").addEventListener("click", resetFilters);
  byId("share").addEventListener("click", share);
  byId("export").addEventListener("click", exportResults);
  const toggle = byId("toggle-filters");
  toggle.addEventListener("click", () => {
    const expanded = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(expanded));
    byId("filters").classList.toggle("expanded", expanded);
  });
  for (const [id, step] of [["previous", -1], ["next", 1]]) {
    byId(id).addEventListener("click", () => {
      page += step;
      render();
      byId("results-title").focus();
    });
  }
  restore();
}

fetch(document.getElementById("index-data").href).then((response) => {
  if (!response.ok) throw new Error("Unavailable index");
  return response.json();
}).then(init).catch((error) => {
  const summary = byId("summary");
  setLabel(summary, "Index unavailable. Browse on GitHub.", "索引暂时无法加载，可在 GitHub 查阅。");
  addLink(summary, ["Research groups / 研究团队"], directory);
  addLink(summary, ["Papers / 论文"], new URL("paper-index.md", directory).href);
  console.error(error);
});
