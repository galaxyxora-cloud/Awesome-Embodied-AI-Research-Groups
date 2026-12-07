"use strict";

const byId = (name) => document.getElementById(name);
const controls = {
  query: byId("query"), year: byId("year"), venue: byId("venue"), scope: byId("scope"),
};
const pageSize = 18;
let index;
const params = new URLSearchParams(location.search);
let direction = params.get("direction") || "";
let page = Math.max(1, Number.parseInt(params.get("page"), 10) || 1);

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
  if (!address) return;
  const target = new URL(address);
  if (target.protocol !== "https:") return;
  const anchor = setLabel(element("a"), ...label);
  anchor.href = target.href;
  section.append(anchor);
}

function makeCard(row) {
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

  const tags = element("div", "", "paper-tags");
  for (const tag of row.topics) {
    const { en, zh, short = en } = index.topics[tag];
    tags.append(setLabel(element("span", "", "paper-tag"), short, zh));
  }
  item.append(tags);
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
  item.append(links);
  return item;
}

function syncUrl() {
  const state = new URLSearchParams();
  for (const [key, input] of Object.entries(controls)) {
    if (input.value) state.set(key, input.value);
  }
  if (direction) state.set("direction", direction);
  if (page > 1) state.set("page", String(page));
  const search = state.size ? "?" + state : "";
  history.replaceState(null, "", location.pathname + search + location.hash);
}

function render() {
  const query = controls.query.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const scope = controls.scope.value;
  const rows = scope === "pending" ? index.pending.map((row) => ({ ...row, kind: "pending" })) : index.papers;
  const matching = rows.filter((row) => {
    if (scope && row.kind !== scope) return false;
    if (direction && !row.topics.includes(direction)) return false;
    if (controls.year.value && String(row.year) !== controls.year.value) return false;
    if (controls.venue.value && row.venue !== controls.venue.value) return false;
    const tracks = row.topics.flatMap((tag) => [index.topics[tag].en, index.topics[tag].zh]);
    const search = [row.title, row.detail, row.detail_zh, row.venue, row.year, ...tracks].join(" ").toLowerCase();
    return query.every((key) => search.includes(key));
  });
  const pages = Math.max(1, Math.ceil(matching.length / pageSize));
  page = Math.min(page, pages);
  const start = (page - 1) * pageSize;
  byId("papers").replaceChildren(...matching.slice(start, start + pageSize).map(makeCard));
  const range = (start + 1) + "–" + Math.min(start + pageSize, matching.length);
  const summary = matching.length
    ? [matching.length + " results · Showing " + range, matching.length + " 篇 · 显示 " + range]
    : ["No matching papers. Try adjusting your filters.", "没有匹配的论文。可调整搜索词或筛选条件。"];
  setLabel(byId("summary"), ...summary);
  setLabel(byId("results-title"), ...(scope === "pending" ? ["Pending Review", "待核验候选"] : ["Papers", "论文"]));
  byId("pagination").hidden = pages === 1;
  byId("previous").disabled = page === 1;
  byId("next").disabled = page === pages;
  byId("page-count").textContent = page + " / " + pages;
  for (const button of byId("topic-options").children) {
    button.setAttribute("aria-pressed", String(button.dataset.topic === direction));
  }
  byId("reset").disabled = !direction && !Object.values(controls).some((control) => control.value);
  syncUrl();
}

function addOptions(control, options) {
  for (const value of options) {
    const option = element("option", String(value));
    option.value = value;
    control.append(option);
  }
}

function init(data) {
  index = data;
  if (!Object.hasOwn(index.topics, direction)) direction = "";
  byId("verified-count").textContent = index.papers.length;
  byId("auto-count").textContent = index.papers.filter((paper) => paper.kind === "auto").length;
  byId("pending-count").textContent = index.pending.length;
  const combined = [...index.papers, ...index.pending];
  addOptions(controls.year, [...new Set(combined.map((row) => row.year).filter(Boolean))].sort((a, b) => b - a));
  addOptions(controls.venue, [...new Set(combined.map((row) => row.venue).filter(Boolean))].sort());
  const labels = { "": { en: "All Tracks", zh: "全部方向" }, ...index.topics };
  for (const [key, { en, zh, short = en }] of Object.entries(labels)) {
    const button = setLabel(element("button"), short, zh);
    if (short !== en) button.title = en;
    button.type = "button";
    button.dataset.topic = key;
    button.addEventListener("click", () => { direction = key; page = 1; render(); });
    byId("topic-options").append(button);
  }
  for (const [key, input] of Object.entries(controls)) {
    if (params.has(key)) input.value = params.get(key);
    if (input.selectedIndex === -1) input.selectedIndex = 0;
    input.addEventListener(key === "query" ? "input" : "change", () => { page = 1; render(); });
  }
  byId("reset").addEventListener("click", () => {
    for (const control of Object.values(controls)) control.value = "";
    direction = "";
    page = 1;
    render();
  });
  for (const [id, step] of [["previous", -1], ["next", 1]]) {
    byId(id).addEventListener("click", () => {
      page += step;
      render();
      byId("results-title").focus();
    });
  }
  render();
}

fetch("./papers.json").then((response) => {
  if (!response.ok) throw new Error("Unavailable index");
  return response.json();
}).then(init).catch((error) => {
  setLabel(byId("summary"), "The index is unavailable. Use the GitHub link above to browse papers.", "论文索引暂时无法加载，可从顶部 GitHub 链接查阅。");
  console.error(error);
});
