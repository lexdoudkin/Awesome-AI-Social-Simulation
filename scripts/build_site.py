#!/usr/bin/env python3
"""Build a clean, interactive static HTML survey site for zheng977.github.io/social-simulation/."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

REPO = Path("/Users/977777ya/.gemini/antigravity/scratch/Awesome-AI-Social-Simulation")
SITE_DIR = Path("/Users/977777ya/.gemini/antigravity/scratch/zheng977.github.io/social-simulation")


def load_yaml(path: Path):
    out = subprocess.check_output(
        ["ruby", "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.safe_load(STDIN.read))"],
        input=path.read_text(encoding="utf-8"),
        text=True,
    )
    return json.loads(out)


HTML_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Awesome AI Social Simulation — Curated Literature Hub</title>
  <meta name="description" content="A curated, multi-label literature hub of 189 papers, open models, datasets, platforms, and benchmarks on AI social simulation.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #fcfbf8;
      --surface: #ffffff;
      --surface-soft: #f6f4ef;
      --border: #e7e4dc;
      --border-strong: #d5d0c4;
      --text: #1c1917;
      --text-muted: #57534e;
      --text-subtle: #78716c;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --radius: 12px;
      --shadow-sm: 0 1px 2px rgba(28, 25, 23, 0.04);
      --shadow-md: 0 6px 20px rgba(28, 25, 23, 0.06);
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
    }

    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }

    .topbar {
      border-bottom: 1px solid var(--border);
      background: rgba(252, 251, 248, 0.92);
      backdrop-filter: blur(8px);
      position: sticky;
      top: 0;
      z-index: 40;
    }

    .topbar-inner {
      max-width: 1120px;
      margin: 0 auto;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .brand-links {
      display: flex;
      align-items: center;
      gap: 14px;
      font-size: 13.5px;
      color: var(--text-muted);
    }

    .brand-links a {
      color: var(--text-muted);
      font-weight: 500;
    }
    .brand-links a:hover { color: var(--text); text-decoration: none; }

    .repo-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid var(--border-strong);
      background: var(--surface);
      color: var(--text);
      font-size: 13px;
      font-weight: 500;
      transition: border-color 0.15s, box-shadow 0.15s;
    }
    .repo-btn:hover {
      border-color: var(--text-muted);
      box-shadow: var(--shadow-sm);
      text-decoration: none;
    }

    .container {
      max-width: 1120px;
      margin: 0 auto;
      padding: 0 20px 72px;
    }

    .hero {
      padding: 36px 0 22px;
    }

    .hero h1 {
      margin: 0 0 10px;
      font-family: "Newsreader", Georgia, serif;
      font-size: clamp(28px, 4vw, 40px);
      font-weight: 600;
      letter-spacing: -0.02em;
      line-height: 1.15;
    }

    .hero p {
      margin: 0;
      max-width: 760px;
      color: var(--text-muted);
      font-size: 15.5px;
    }

    .tabs-wrap {
      margin-top: 22px;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }

    .tab-btn {
      appearance: none;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text-muted);
      padding: 7px 13px;
      border-radius: 999px;
      font-size: 13.5px;
      font-weight: 500;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }

    .tab-btn:hover {
      border-color: var(--border-strong);
      color: var(--text);
    }

    .tab-btn.active {
      background: var(--text);
      border-color: var(--text);
      color: #ffffff;
    }

    .tab-count {
      font-size: 11.5px;
      opacity: 0.78;
      font-variant-numeric: tabular-nums;
    }

    .controls {
      margin: 18px 0 20px;
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }

    .search-box {
      flex: 1 1 280px;
      position: relative;
    }

    .search-box input {
      width: 100%;
      padding: 9px 14px 9px 36px;
      border: 1px solid var(--border-strong);
      border-radius: 10px;
      background: var(--surface);
      font-size: 14px;
      color: var(--text);
      outline: none;
      transition: border-color 0.15s, box-shadow 0.15s;
    }

    .search-box input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.1);
    }

    .search-icon {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-subtle);
      font-size: 14px;
      pointer-events: none;
    }

    .filter-group {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      align-items: center;
    }

    .chip-btn {
      appearance: none;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text-muted);
      padding: 6px 11px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.12s;
    }

    .chip-btn:hover { border-color: var(--border-strong); color: var(--text); }
    .chip-btn.active {
      background: var(--accent-soft);
      border-color: #93c5fd;
      color: var(--accent);
    }

    /* Overview Grid */
    .overview-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
      gap: 18px;
      margin-top: 20px;
    }

    .ov-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      cursor: pointer;
      transition: transform 0.15s, box-shadow 0.15s, border-color 0.15s;
    }

    .ov-card:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
      border-color: var(--border-strong);
    }

    .ov-img-wrap {
      background: #fdfbf7;
      border-bottom: 1px solid var(--border);
      aspect-ratio: 16 / 9;
      overflow: hidden;
    }

    .ov-img-wrap img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }

    .ov-body {
      padding: 15px 16px 16px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      flex: 1;
    }

    .ov-head {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px;
    }

    .ov-title {
      font-size: 16px;
      font-weight: 600;
      color: var(--text);
    }

    .ov-badge {
      font-size: 12px;
      font-weight: 600;
      color: var(--accent);
      background: var(--accent-soft);
      padding: 2px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .ov-desc {
      margin: 0;
      font-size: 13.5px;
      color: var(--text-muted);
    }

    .ov-subs {
      margin-top: auto;
      padding-top: 6px;
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }

    .ov-sub-tag {
      font-size: 11.5px;
      color: var(--text-muted);
      background: var(--surface-soft);
      border: 1px solid var(--border);
      padding: 2px 8px;
      border-radius: 6px;
    }

    /* Category Banner */
    .cat-header {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
      margin-bottom: 18px;
      box-shadow: var(--shadow-sm);
    }

    .cat-header-top {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: baseline;
      gap: 8px;
      margin-bottom: 6px;
    }

    .cat-header h2 {
      margin: 0;
      font-size: 21px;
      font-weight: 600;
    }

    .cat-header .cat-desc {
      margin: 0 0 14px;
      color: var(--text-muted);
      font-size: 14.5px;
    }

    .cat-figure {
      margin: 0 0 16px;
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow: hidden;
      background: #fdfbf7;
      cursor: zoom-in;
    }

    .cat-figure img {
      width: 100%;
      height: auto;
      display: block;
    }

    .challenges-box {
      background: var(--surface-soft);
      border-radius: 10px;
      padding: 12px 16px;
      font-size: 13.5px;
    }

    .challenges-box strong {
      display: block;
      margin-bottom: 6px;
      font-size: 12.5px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--text-subtle);
    }

    .challenges-box ul {
      margin: 0;
      padding-left: 18px;
      color: var(--text-muted);
    }

    .challenges-box li { margin-bottom: 4px; }
    .challenges-box li:last-child { margin-bottom: 0; }

    .sub-pills {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 0 0 16px;
    }

    .results-meta {
      font-size: 13px;
      color: var(--text-subtle);
      margin-bottom: 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }

    /* Paper Cards */
    .paper-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .paper-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 18px;
      transition: border-color 0.12s, box-shadow 0.12s;
    }

    .paper-card:hover {
      border-color: var(--border-strong);
      box-shadow: var(--shadow-sm);
    }

    .paper-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      flex-wrap: wrap;
    }

    .paper-title-wrap {
      flex: 1 1 420px;
    }

    .paper-meta-line {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 7px;
      margin-bottom: 5px;
      font-size: 12px;
    }

    .venue-pill {
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 6px;
      background: #eef2ff;
      color: #3730a3;
    }

    .venue-pill.nature { background: #f3e8ff; color: #6b21a8; }
    .venue-pill.arxiv { background: #fef2f2; color: #991b1b; }
    .venue-pill.conf { background: #ecfdf5; color: #065f46; }

    .date-tag {
      color: var(--text-subtle);
      font-variant-numeric: tabular-nums;
      font-weight: 500;
    }

    .aff-tag {
      color: var(--text-muted);
      font-weight: 500;
    }

    .paper-title {
      font-size: 16px;
      font-weight: 600;
      color: var(--text);
      line-height: 1.35;
    }

    .paper-title:hover { color: var(--accent); }

    .paper-resources {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      flex-shrink: 0;
    }

    .res-link {
      font-size: 12px;
      font-weight: 500;
      padding: 4px 9px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: var(--surface-soft);
      color: var(--text);
      transition: all 0.12s;
    }

    .res-link:hover {
      border-color: var(--accent);
      color: var(--accent);
      background: var(--accent-soft);
      text-decoration: none;
    }

    .contrib-list {
      margin: 10px 0 0;
      padding-left: 18px;
      font-size: 13.8px;
      color: #292524;
    }

    .contrib-list li {
      margin-bottom: 4px;
    }
    .contrib-list li:last-child { margin-bottom: 0; }

    .paper-footer {
      margin-top: 11px;
      padding-top: 9px;
      border-top: 1px dashed var(--border);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .cat-pills {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .cat-pill {
      font-size: 11.5px;
      font-weight: 600;
      padding: 2px 9px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface-soft);
      color: var(--text-muted);
      cursor: pointer;
    }
    .cat-pill:hover {
      border-color: var(--accent);
      color: var(--accent);
      background: var(--accent-soft);
    }

    .scale-note {
      font-size: 12px;
      color: var(--text-subtle);
    }

    .empty-state {
      text-align: center;
      padding: 48px 20px;
      color: var(--text-muted);
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
    }

    /* Lightbox */
    .lightbox {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.82);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 24px;
      z-index: 100;
      cursor: zoom-out;
    }
    .lightbox.open { display: flex; }
    .lightbox img {
      max-width: min(1240px, 95vw);
      max-height: 92vh;
      border-radius: 12px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
      background: #fdfbf7;
    }

    footer {
      margin-top: 48px;
      padding-top: 20px;
      border-top: 1px solid var(--border);
      font-size: 13px;
      color: var(--text-subtle);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }

    @media (max-width: 640px) {
      .hero { padding: 24px 0 16px; }
      .paper-card { padding: 14px; }
      .overview-grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand-links">
        <strong style="color: var(--text);">AI Social Simulation</strong>
      </div>
      <a class="repo-btn" href="https://github.com/zheng977/Awesome-AI-Social-Simulation" target="_blank" rel="noopener">
        GitHub Repository ↗
      </a>
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <h1>Awesome AI Social Simulation</h1>
      <p>
        A curated, multi-label literature hub of <strong id="total-works">189</strong> papers, open behavioral models,
        datasets, simulation engines, and evaluation benchmarks — grounded in original papers and organized into 7 research dimensions.
      </p>

      <nav class="tabs-wrap" id="category-tabs" aria-label="Categories"></nav>
    </section>

    <section id="controls-bar" class="controls" style="display:none;">
      <div class="search-box">
        <span class="search-icon">⌕</span>
        <input id="search-input" type="search" placeholder="Search title, institution, venue, method, or contribution...">
      </div>
      <div class="filter-group" id="year-filters"></div>
      <div class="filter-group" id="res-filters">
        <button class="chip-btn" data-res="code">Has Code</button>
        <button class="chip-btn" data-res="model">Has Model</button>
        <button class="chip-btn" data-res="data">Has Data</button>
      </div>
    </section>

    <section id="main-content"></section>

    <footer>
      <span>Data synced from <a href="https://github.com/zheng977/Awesome-AI-Social-Simulation" target="_blank" rel="noopener">Awesome-AI-Social-Simulation</a></span>
      <span id="footer-stats"></span>
    </footer>
  </main>

  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true">
    <img id="lightbox-img" src="" alt="Expanded taxonomy figure">
  </div>

  <script>
    const DATA = /*__SITE_DATA__*/ {};

    const state = {
      tab: "overview", // "overview" | "all" | category.id
      sub: "all",
      query: "",
      year: "all",
      res: { code: false, model: false, data: false },
    };

    const catById = Object.fromEntries(DATA.categories.map(c => [c.id, c]));
    const subTitleByPath = {};
    DATA.categories.forEach(c => {
      c.subcategories.forEach(s => {
        subTitleByPath[`${c.id}/${s.id}`] = s.title;
      });
    });

    const years = Array.from(new Set(DATA.papers.map(p => p.year))).sort((a, b) => b - a);

    function esc(str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }

    function formatInlineMd(text) {
      return esc(text).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    }

    function venueClass(venue) {
      const v = (venue || "").toLowerCase();
      if (v.includes("nature") || v.includes("science")) return "nature";
      if (v.includes("arxiv")) return "arxiv";
      return "conf";
    }

    function papersInCat(catId) {
      return DATA.papers.filter(p => p.categories.some(c => c.startsWith(catId + "/")));
    }

    function papersInSub(catId, subId) {
      const key = `${catId}/${subId}`;
      return DATA.papers.filter(p => p.categories.includes(key));
    }

    function setTab(tabId, subId = "all") {
      state.tab = tabId;
      state.sub = subId;
      window.location.hash = subId !== "all" ? `${tabId}/${subId}` : tabId;
      render();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    function parseHash() {
      const h = window.location.hash.replace(/^#/, "").trim();
      if (!h) return;
      const [t, s] = h.split("/");
      if (t === "overview" || t === "all" || catById[t]) {
        state.tab = t;
        state.sub = s || "all";
      }
    }

    function renderTabs() {
      const el = document.getElementById("category-tabs");
      const tabs = [
        { id: "overview", label: "Overview", count: null },
        ...DATA.categories.map(c => ({ id: c.id, label: c.label, count: papersInCat(c.id).length })),
        { id: "all", label: "All Papers", count: DATA.papers.length },
      ];
      el.innerHTML = tabs.map(t => `
        <button class="tab-btn ${state.tab === t.id ? "active" : ""}" data-tab="${t.id}">
          <span>${esc(t.label)}</span>
          ${t.count !== null ? `<span class="tab-count">${t.count}</span>` : ""}
        </button>
      `).join("");
      el.querySelectorAll(".tab-btn").forEach(btn => {
        btn.addEventListener("click", () => setTab(btn.dataset.tab, "all"));
      });
    }

    function renderYearFilters() {
      const el = document.getElementById("year-filters");
      const opts = ["all", ...years];
      el.innerHTML = opts.map(y => `
        <button class="chip-btn ${String(state.year) === String(y) ? "active" : ""}" data-year="${y}">
          ${y === "all" ? "All Years" : y}
        </button>
      `).join("");
      el.querySelectorAll(".chip-btn").forEach(btn => {
        btn.addEventListener("click", () => {
          state.year = btn.dataset.year;
          renderContent();
          renderYearFilters();
        });
      });
    }

    function filterPapers(list) {
      const q = state.query.trim().toLowerCase();
      return list.filter(p => {
        if (state.year !== "all" && String(p.year) !== String(state.year)) return false;
        if (state.res.code && !p.code) return false;
        if (state.res.model && !p.model) return false;
        if (state.res.data && !p.data) return false;
        if (!q) return true;
        const hay = [
          p.title,
          p.affiliation,
          p.venue,
          p.date,
          ...(p.contributions || []),
          p.takeaway || "",
          ...(p.categories || []),
        ].join(" ").toLowerCase();
        return hay.includes(q);
      });
    }

    function renderPaperCard(p) {
      const primaryUrl = p.paper || p.code || p.project || "#";
      const resLinks = [
        p.paper ? `<a class="res-link" href="${esc(p.paper)}" target="_blank" rel="noopener">Paper</a>` : "",
        p.code ? `<a class="res-link" href="${esc(p.code)}" target="_blank" rel="noopener">Code</a>` : "",
        p.model ? `<a class="res-link" href="${esc(p.model)}" target="_blank" rel="noopener">Model</a>` : "",
        p.data ? `<a class="res-link" href="${esc(p.data)}" target="_blank" rel="noopener">Data</a>` : "",
        p.project ? `<a class="res-link" href="${esc(p.project)}" target="_blank" rel="noopener">Project</a>` : "",
      ].filter(Boolean).join("");

      const uniqueBigs = [];
      (p.categories || []).forEach(c => {
        const bid = c.split("/")[0];
        if (!uniqueBigs.includes(bid) && catById[bid]) uniqueBigs.push(bid);
      });

      const catPills = uniqueBigs.map(bid =>
        `<button class="cat-pill" data-jump-cat="${bid}">${esc(catById[bid].label)}</button>`
      ).join("");

      const pts = (p.contributions && p.contributions.length)
        ? p.contributions.map(pt => `<li>${formatInlineMd(pt)}</li>`).join("")
        : `<li>${esc(p.takeaway || "")}</li>`;

      const scaleNote = (p.scale && p.environment)
        ? `<span class="scale-note">${esc(p.scale)} · ${esc(p.environment)}</span>`
        : "";

      return `
        <article class="paper-card">
          <div class="paper-top">
            <div class="paper-title-wrap">
              <div class="paper-meta-line">
                <span class="venue-pill ${venueClass(p.venue)}">${esc(p.venue)}</span>
                <span class="date-tag">${esc(p.date)}</span>
                ${p.affiliation ? `<span class="aff-tag">· ${esc(p.affiliation)}</span>` : ""}
              </div>
              <a class="paper-title" href="${esc(primaryUrl)}" target="_blank" rel="noopener">${esc(p.title)}</a>
            </div>
            <div class="paper-resources">${resLinks}</div>
          </div>
          <ol class="contrib-list">${pts}</ol>
          <div class="paper-footer">
            <div class="cat-pills">${catPills}</div>
            ${scaleNote}
          </div>
        </article>
      `;
    }

    function openLightbox(src, alt) {
      const lb = document.getElementById("lightbox");
      const img = document.getElementById("lightbox-img");
      img.src = src;
      img.alt = alt || "";
      lb.classList.add("open");
    }

    function renderOverview() {
      const el = document.getElementById("main-content");
      const cards = DATA.categories.map((cat, idx) => {
        const count = papersInCat(cat.id).length;
        const subs = cat.subcategories.map(s =>
          `<span class="ov-sub-tag">${esc(s.title)} (${papersInSub(cat.id, s.id).length})</span>`
        ).join("");
        return `
          <div class="ov-card" data-open-cat="${cat.id}">
            <div class="ov-img-wrap">
              <img src="assets/taxonomy_${cat.id}.jpg" alt="${esc(cat.label)} taxonomy figure" loading="lazy">
            </div>
            <div class="ov-body">
              <div class="ov-head">
                <span class="ov-title">${idx + 1}. ${esc(cat.label)}: ${esc(cat.title)}</span>
                <span class="ov-badge">${count}</span>
              </div>
              <p class="ov-desc">${esc(cat.description)}</p>
              <div class="ov-subs">${subs}</div>
            </div>
          </div>
        `;
      }).join("");

      el.innerHTML = `<div class="overview-grid">${cards}</div>`;
      el.querySelectorAll(".ov-card").forEach(card => {
        card.addEventListener("click", () => setTab(card.dataset.openCat, "all"));
      });
    }

    function renderPaperView() {
      const el = document.getElementById("main-content");
      let headerHtml = "";
      let subPillsHtml = "";
      let baseList = DATA.papers;

      if (state.tab !== "all") {
        const cat = catById[state.tab];
        baseList = state.sub === "all" ? papersInCat(cat.id) : papersInSub(cat.id, state.sub);
        const challenges = (cat.challenges || []).map(ch => `<li>${esc(ch)}</li>`).join("");
        headerHtml = `
          <section class="cat-header">
            <div class="cat-header-top">
              <h2>${esc(cat.label)}: ${esc(cat.title)}</h2>
              <span class="ov-badge">${papersInCat(cat.id).length} works</span>
            </div>
            <p class="cat-desc">${esc(cat.description)}</p>
            <div class="cat-figure" data-zoom="assets/taxonomy_${cat.id}.jpg" data-alt="${esc(cat.label)} Taxonomy">
              <img src="assets/taxonomy_${cat.id}.jpg" alt="${esc(cat.label)} Taxonomy">
            </div>
            <div class="challenges-box">
              <strong>Key Open Challenges</strong>
              <ul>${challenges}</ul>
            </div>
          </section>
        `;

        const subButtons = [
          `<button class="chip-btn ${state.sub === "all" ? "active" : ""}" data-sub="all">All (${papersInCat(cat.id).length})</button>`,
          ...cat.subcategories.map(s => {
            const cnt = papersInSub(cat.id, s.id).length;
            return `<button class="chip-btn ${state.sub === s.id ? "active" : ""}" data-sub="${s.id}">${esc(s.title)} (${cnt})</button>`;
          }),
        ].join("");
        subPillsHtml = `<div class="sub-pills">${subButtons}</div>`;
      }

      const filtered = filterPapers(baseList);
      const listHtml = filtered.length
        ? `<div class="paper-list">${filtered.map(renderPaperCard).join("")}</div>`
        : `<div class="empty-state">No papers match the current filters. Try clearing the search box or year filter.</div>`;

      el.innerHTML = `
        ${headerHtml}
        ${subPillsHtml}
        <div class="results-meta">
          <span>Showing <strong>${filtered.length}</strong> of ${baseList.length} papers</span>
          <span>Sorted by publication date (newest first)</span>
        </div>
        ${listHtml}
      `;

      el.querySelectorAll("[data-sub]").forEach(btn => {
        btn.addEventListener("click", () => {
          state.sub = btn.dataset.sub;
          window.location.hash = state.sub !== "all" ? `${state.tab}/${state.sub}` : state.tab;
          renderPaperView();
        });
      });

      el.querySelectorAll("[data-jump-cat]").forEach(btn => {
        btn.addEventListener("click", () => setTab(btn.dataset.jumpCat, "all"));
      });

      const fig = el.querySelector("[data-zoom]");
      if (fig) {
        fig.addEventListener("click", () => openLightbox(fig.dataset.zoom, fig.dataset.alt));
      }
    }

    function renderContent() {
      const controls = document.getElementById("controls-bar");
      if (state.tab === "overview") {
        controls.style.display = "none";
        renderOverview();
      } else {
        controls.style.display = "flex";
        renderPaperView();
      }
    }

    function render() {
      renderTabs();
      renderYearFilters();
      renderContent();
    }

    // Init
    document.getElementById("total-works").textContent = DATA.papers.length;
    document.getElementById("footer-stats").textContent = `${DATA.papers.length} unique papers · ${DATA.categories.length} categories`;

    document.getElementById("search-input").addEventListener("input", e => {
      state.query = e.target.value;
      renderContent();
    });

    document.querySelectorAll("#res-filters .chip-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.res;
        state.res[key] = !state.res[key];
        btn.classList.toggle("active", state.res[key]);
        renderContent();
      });
    });

    document.getElementById("lightbox").addEventListener("click", () => {
      document.getElementById("lightbox").classList.remove("open");
    });

    window.addEventListener("hashchange", () => {
      parseHash();
      render();
    });

    parseHash();
    render();
  </script>
</body>
</html>
"""


def main():
    taxonomy = load_yaml(REPO / "data/taxonomy.yaml")
    papers = load_yaml(REPO / "data/papers.yaml")
    papers.sort(key=lambda x: (x["date"], x["title"].lower()), reverse=True)

    SITE_DIR.mkdir(parents=True, exist_ok=True)
    site_assets = SITE_DIR / "assets"
    site_assets.mkdir(parents=True, exist_ok=True)

    # Copy all 7 cartoon figures
    for fig in (REPO / "assets").glob("taxonomy_*.jpg"):
        shutil.copy2(fig, site_assets / fig.name)

    payload = {
        "categories": taxonomy["categories"],
        "papers": papers,
    }
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("/*__SITE_DATA__*/ {}", safe_json, 1)
    out_html = SITE_DIR / "index.html"
    out_html.write_text(html, encoding="utf-8")
    print(f"Built {out_html} ({out_html.stat().st_size // 1024} KB) with {len(papers)} papers and 7 figures.")


if __name__ == "__main__":
    main()
