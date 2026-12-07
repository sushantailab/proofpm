/**
 * GrowthPod Atlas — Notion-Style 6-Column Kanban Board + List View
 * 148 deduplicated episodes, guest LinkedIn links, 1-click Notion templates & YouTube embeds.
 */

const STAGES = [
  { id: "discovery-users", num: "01", label: "Discovery & Users" },
  { id: "strategy-positioning", num: "02", label: "Strategy & Positioning" },
  { id: "ai-building-evals", num: "03", label: "AI Building & Evals" },
  { id: "growth-plg", num: "04", label: "Growth & PLG" },
  { id: "pricing-monetization", num: "05", label: "Pricing & Monetization" },
  { id: "career-interviews", num: "06", label: "Career & Interviews" },
];

const STAGE_MAP = Object.fromEntries(STAGES.map((s) => [s.id, s]));

const AUDIENCE_SHORT = {
  "new-to-pm": "Core PM",
  "building-with-ai": "AI PM",
  "both": "All PMs",
};

const DEFAULT_PER_COL = 6;

const QUICK_FRAMEWORKS = [
  "All",
  "RICE",
  "JTBD",
  "North Star",
  "OST",
  "Playing to Win",
  "CIRCLES",
  "AI Evals",
  "Growth Loops",
  "PLG",
  "MCP",
  "Pricing",
];

const state = {
  all: [],
  filtered: [],
  audience: "all",
  frameworkTag: "All",
  layout: "kanban", // "kanban" | "list"
  listStage: "all",
  query: "",
  expandedCols: new Set(),
  activeId: null,
};

// DOM refs
const fwFilterStripEl = document.getElementById("fwFilterStrip");
const kanbanSectionEl = document.getElementById("kanbanSection");
const kanbanBoardEl = document.getElementById("kanbanBoard");
const listSectionEl = document.getElementById("listSection");
const listStagePillsEl = document.getElementById("listStagePills");
const listContainerEl = document.getElementById("listContainer");
const resultsMetaEl = document.getElementById("resultsMeta");
const totalBadgeEl = document.getElementById("totalBadge");
const emptyStateEl = document.getElementById("emptyState");
const searchInputEl = document.getElementById("searchInput");
const clearFiltersBtn = document.getElementById("clearFiltersBtn");
const resetBrandEl = document.getElementById("resetBrand");
const themeToggleEl = document.getElementById("themeToggle");

const drawerBackdropEl = document.getElementById("drawerBackdrop");
const detailDrawerEl = document.getElementById("detailDrawer");
const drawerBodyEl = document.getElementById("drawerBody");
const drawerCounterEl = document.getElementById("drawerCounter");
const closeDrawerBtn = document.getElementById("closeDrawerBtn");
const prevCardBtn = document.getElementById("prevCardBtn");
const nextCardBtn = document.getElementById("nextCardBtn");

const boardTabBtn = document.getElementById("boardTabBtn");
const debateTabBtn = document.getElementById("debateTabBtn");
const playbookViewEl = document.getElementById("playbookView");
const debateViewEl = document.getElementById("debateView");
const debateFormEl = document.getElementById("debateForm");
const debateInputEl = document.getElementById("debateInput");
const debateNoMatchEl = document.getElementById("debateNoMatch");
const debateStageEl = document.getElementById("debateStage");
const debateCatFilterEl = document.getElementById("debateCatFilter");
const debateCatalogGridEl = document.getElementById("debateCatalogGrid");

const debateState = {
  all: [],
  activeId: null,
  category: "All",
  userDilemma: "",
  runnerUp: null,
  matchedTerms: [],
  activeView: "board", // "board" | "debate"
};

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function getYouTubeId(url) {
  try {
    return new URL(url).searchParams.get("v") || "";
  } catch {
    return "";
  }
}

function shortTs(hhmmss) {
  const parts = String(hhmmss || "00:00:00").split(":");
  if (parts.length === 3 && parts[0] === "00") return `${parts[1]}:${parts[2]}`;
  return hhmmss;
}

function matchesAudience(fw, audience) {
  if (audience === "all") return true;
  return fw.audience === audience || fw.audience === "both";
}

function matchesQuery(fw, q) {
  if (!q) return true;
  const hay = [
    fw.name,
    fw.tagline,
    fw.guest,
    fw.guest_role,
    fw.when_to_use,
    fw.episode_title,
    ...(fw.framework_tags || []),
    STAGE_MAP[fw.stage]?.label || "",
  ]
    .join(" ")
    .toLowerCase();
  return hay.includes(q);
}

function matchesFrameworkTag(fw, tag) {
  if (!tag || tag === "All") return true;
  return (fw.framework_tags || []).includes(tag);
}

async function copyTextWithFeedback(text, btn, defaultLabel) {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
  }
  btn.textContent = "✓ Copied!";
  btn.classList.add("copied");
  setTimeout(() => {
    btn.textContent = defaultLabel;
    btn.classList.remove("copied");
  }, 1800);
}

// Theme
function initTheme() {
  const saved = localStorage.getItem("growthpod-theme");
  document.documentElement.setAttribute("data-theme", saved === "dark" ? "dark" : "light");
}

function toggleTheme() {
  const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("growthpod-theme", next);
}

function updateCounts() {
  const q = state.query.trim().toLowerCase();
  const base = state.all.filter((fw) => matchesQuery(fw, q));
  const countAllEl = document.getElementById("countAll");
  if (countAllEl) countAllEl.textContent = base.length;
}

function renderFrameworkStrip() {
  fwFilterStripEl.innerHTML =
    `<span class="fw-strip-label">Frameworks:</span>` +
    QUICK_FRAMEWORKS.map((tag) => {
      const isActive = state.frameworkTag === tag;
      return `<button type="button" class="fw-chip ${isActive ? "active" : ""}" data-fw-chip="${escapeHtml(tag)}">${escapeHtml(tag)}</button>`;
    }).join("");

  fwFilterStripEl.querySelectorAll(".fw-chip").forEach((btn) => {
    btn.addEventListener("click", () => {
      const clicked = btn.dataset.fwChip;
      state.frameworkTag = state.frameworkTag === clicked && clicked !== "All" ? "All" : clicked;
      render();
    });
  });
}

function renderKanban() {
  const q = state.query.trim().toLowerCase();
  const autoExpand = q.length > 0 || state.frameworkTag !== "All";

  kanbanBoardEl.innerHTML = STAGES.map((st) => {
    const items = state.filtered.filter((fw) => fw.stage === st.id);
    const isExpanded = autoExpand || state.expandedCols.has(st.id);
    const visible = isExpanded ? items : items.slice(0, DEFAULT_PER_COL);
    const remaining = items.length - visible.length;

    return `
      <div class="kanban-col" data-col="${st.id}">
        <div class="kanban-col-header">
          <div class="col-title-wrap">
            <span class="stage-dot dot-${st.id}" aria-hidden="true"></span>
            <span class="col-title">${escapeHtml(st.label)}</span>
          </div>
          <span class="col-count">${items.length}</span>
        </div>

        ${
          visible.length === 0
            ? `<div style="font-size:12px;color:var(--text-muted);padding:10px 4px;">No matches in this stage.</div>`
            : visible
                .map(
                  (fw) => `
          <article class="k-card" tabindex="0" role="button" data-id="${escapeHtml(fw.id)}" aria-label="Open ${escapeHtml(fw.name)} by ${escapeHtml(fw.guest)}">
            <h3 class="k-title">${escapeHtml(fw.name)}</h3>
            <div class="k-guest-row">
              <span class="k-guest">${escapeHtml(fw.guest)}</span>
            </div>
            <div class="k-meta-row">
              <span class="k-fw-tag">#${escapeHtml((fw.framework_tags || [])[0] || "Playbook")}</span>
              <span class="ts-mini">Clip at ${escapeHtml(shortTs(fw.timestamp_hhmmss))}</span>
            </div>
          </article>
        `
                )
                .join("")
        }

        ${
          remaining > 0
            ? `<button type="button" class="show-more-btn" data-expand="${st.id}">+ Show ${remaining} more</button>`
            : !autoExpand && items.length > DEFAULT_PER_COL
            ? `<button type="button" class="show-more-btn" data-collapse="${st.id}">Show fewer</button>`
            : ""
        }
      </div>
    `;
  }).join("");

  kanbanBoardEl.querySelectorAll(".k-card").forEach((card) => {
    const open = () => openDrawerById(card.dataset.id);
    card.addEventListener("click", open);
    card.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        open();
      }
    });
  });

  kanbanBoardEl.querySelectorAll("[data-expand]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.expandedCols.add(btn.dataset.expand);
      renderKanban();
    });
  });

  kanbanBoardEl.querySelectorAll("[data-collapse]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.expandedCols.delete(btn.dataset.collapse);
      renderKanban();
    });
  });
}

function renderList() {
  listStagePillsEl.innerHTML = [
    { id: "all", label: `All Stages (${state.filtered.length})` },
    ...STAGES.map((st) => ({
      id: st.id,
      label: `${st.label} (${state.filtered.filter((f) => f.stage === st.id).length})`,
    })),
  ]
    .map(
      (p) => `
    <button type="button" class="filter-pill ${state.listStage === p.id ? "active" : ""}" data-list-stage="${p.id}">
      ${p.id !== "all" ? `<span class="stage-dot dot-${p.id}" aria-hidden="true"></span>` : ""}
      ${escapeHtml(p.label)}
    </button>
  `
    )
    .join("");

  listStagePillsEl.querySelectorAll(".filter-pill").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.listStage = btn.dataset.listStage;
      renderList();
    });
  });

  const rows =
    state.listStage === "all"
      ? state.filtered
      : state.filtered.filter((f) => f.stage === state.listStage);

  listContainerEl.innerHTML = rows
    .map((fw) => {
      const st = STAGE_MAP[fw.stage];
      return `
      <div class="list-row st-${fw.stage}" tabindex="0" role="button" data-id="${escapeHtml(fw.id)}">
        <div class="list-title">${escapeHtml(fw.name)}</div>
        <div class="list-guest-wrap">
          <span class="list-guest">${escapeHtml(fw.guest)}</span>
          <a class="mini-li" href="${escapeHtml(fw.linkedin_url)}" target="_blank" rel="noopener noreferrer" aria-label="Search ${escapeHtml(fw.guest)} on LinkedIn" title="Search ${escapeHtml(fw.guest)} on LinkedIn" onclick="event.stopPropagation()">in</a>
        </div>
        <div>
          <span class="stage-pill">
            <span class="stage-dot dot-${fw.stage}" aria-hidden="true"></span>
            ${escapeHtml(st.label)}
          </span>
        </div>
        <div><span class="mini-tag">${escapeHtml(AUDIENCE_SHORT[fw.audience] || "All PMs")}</span></div>
        <div style="text-align:right;"><span class="ts-mini">▶ ${escapeHtml(shortTs(fw.timestamp_hhmmss))}</span></div>
      </div>
    `;
    })
    .join("");

  listContainerEl.querySelectorAll(".list-row").forEach((row) => {
    const open = () => openDrawerById(row.dataset.id);
    row.addEventListener("click", open);
    row.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        open();
      }
    });
  });
}

function render() {
  updateCounts();
  renderFrameworkStrip();
  const q = state.query.trim().toLowerCase();
  state.filtered = state.all.filter(
    (fw) =>
      matchesAudience(fw, state.audience) &&
      matchesFrameworkTag(fw, state.frameworkTag) &&
      matchesQuery(fw, q)
  );

  const audLabel =
    state.audience === "all"
      ? ""
      : ` · ${state.audience === "new-to-pm" ? "New to PM" : "AI PM"}`;
  const fwLabel = state.frameworkTag === "All" ? "" : ` · #${state.frameworkTag}`;
  resultsMetaEl.textContent = `Showing ${state.filtered.length} playbook${state.filtered.length === 1 ? "" : "s"} across 6 PM lifecycle stages${audLabel}${fwLabel}`;

  if (state.filtered.length === 0) {
    kanbanSectionEl.hidden = true;
    listSectionEl.hidden = true;
    emptyStateEl.hidden = false;
    return;
  }

  emptyStateEl.hidden = true;
  if (state.layout === "kanban") {
    kanbanSectionEl.hidden = false;
    listSectionEl.hidden = true;
    renderKanban();
  } else {
    kanbanSectionEl.hidden = true;
    listSectionEl.hidden = false;
    renderList();
  }
}

// Slide-Over Drawer (with Guest LinkedIn Profile Link right on top!)
function openDrawerById(id) {
  const idx = state.filtered.findIndex((f) => f.id === id);
  if (idx === -1) return;
  openDrawerAtIndex(idx);
}

function openDrawerAtIndex(index) {
  if (index < 0 || index >= state.filtered.length) return;
  const fw = state.filtered[index];
  state.activeId = fw.id;
  const st = STAGE_MAP[fw.stage];
  const ytId = getYouTubeId(fw.youtube_url);
  const ytDeepLink = `${fw.youtube_url}&t=${fw.youtube_start_seconds}s`;
  const embedSrc = ytId
    ? `https://www.youtube.com/embed/${ytId}?start=${fw.youtube_start_seconds}&rel=0`
    : "";

  drawerCounterEl.textContent = `${index + 1} / ${state.filtered.length}`;
  prevCardBtn.disabled = index === 0;
  nextCardBtn.disabled = index === state.filtered.length - 1;

  drawerBodyEl.innerHTML = `
    <div class="st-${fw.stage}">
      <div class="drawer-top-meta">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <span class="stage-pill">
            <span class="stage-dot dot-${fw.stage}" aria-hidden="true"></span>
            ${escapeHtml(st.label)}
          </span>
          <span class="mini-tag">${escapeHtml(AUDIENCE_SHORT[fw.audience] || "All PMs")}</span>
        </div>
        <a class="linkedin-btn" href="${escapeHtml(fw.linkedin_url)}" target="_blank" rel="noopener noreferrer" title="Search ${escapeHtml(fw.guest)} on LinkedIn">
          <span class="li-badge" aria-hidden="true">in</span>
          Search on LinkedIn ↗
        </a>
      </div>
      <h2 id="drawerTitle" class="drawer-title">${escapeHtml(fw.name)}</h2>
      <div class="drawer-guest-line">
        <strong>${escapeHtml(fw.guest)}</strong> · ${escapeHtml(fw.guest_role)} · ${escapeHtml(fw.episode_date)}
      </div>
      <div class="drawer-tags-row">
        ${(fw.framework_tags || [])
          .map((t) => `<span class="k-fw-tag">#${escapeHtml(t)}</span>`)
          .join("")}
      </div>
      <!-- Consistent Dual Copy Bar (Zero Scrolling) -->
      <div class="drawer-copy-bar">
        <button class="drawer-copy-btn primary" id="topCopyPromptBtn" type="button">⚡ Copy Build Prompt</button>
        <button class="drawer-copy-btn secondary" id="topCopyNotionBtn" type="button">📋 Copy Notion Checklist</button>
      </div>
      <div class="copy-hint" id="drawerCopyHint" hidden>Copied! Paste it into your AI tool or Notion and add your own product context.</div>
    </div>

    <div class="callout-box">
      <strong>When to use this:</strong> ${escapeHtml(fw.when_to_use)}
    </div>

    <div>
      <h3 class="drawer-section-title">${fw.steps_source === "general" ? "General Stage Checklist" : "4 Action Steps (Episode Summary)"}</h3>
      <ol class="steps-list">
        ${fw.steps
          .map(
            (step, i) => `
          <li>
            <span class="step-num">${i + 1}</span>
            <span>${escapeHtml(step)}</span>
          </li>`
          )
          .join("")}
      </ol>
      <p class="steps-note">${
        fw.steps_source === "general"
          ? "General checklist for this PM stage (not extracted from this specific episode). Check the transcript quote and video clip below for speaker-specific advice."
          : "Summary steps synthesized from the episode; quote below is text-matched to the published transcript."
      }</p>
    </div>

    <div class="template-card">
      <div class="template-header">
        <span class="template-label">${fw.steps_source === "general" ? "General Notion Checklist" : "Notion Checklist"}</span>
        <button class="copy-btn" id="copyTemplateBtn" type="button">Copy Notion Checklist</button>
      </div>
      <pre class="template-pre" id="templatePre">${escapeHtml(fw.copy_template)}</pre>
    </div>

    <div>
      <h3 class="drawer-section-title">Verbatim Transcript Quote</h3>
      <blockquote class="quote-block">
        <p class="quote-text">“${escapeHtml(fw.verbatim_quote)}”</p>
        <div class="quote-meta">
          <span>— <strong>${escapeHtml(fw.quote_speaker)}</strong> at <code>${escapeHtml(fw.timestamp_hhmmss)}</code></span>
          <span class="${fw.speaker_verified === false ? "unverified-badge" : "verified-badge"}">
            ${fw.speaker_verified === false ? "⚠ Speaker not verified · Text matched to transcript" : "✓ Text matched to published transcript"}
          </span>
        </div>
      </blockquote>
    </div>

    <div>
      <h3 class="drawer-section-title">Watch This Exact Moment</h3>
      ${
        embedSrc
          ? `<div class="video-wrap"><div class="video-ratio"><iframe src="${embedSrc}" title="${escapeHtml(fw.name)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div></div>`
          : ""
      }
      <div class="video-footer">
        <span class="video-note">Starts 15s before transcript timestamp; audio timestamps may be offset from YouTube by a few minutes.</span>
        <div class="link-row">
          <a class="btn-secondary" href="${escapeHtml(ytDeepLink)}" target="_blank" rel="noopener noreferrer">Open on YouTube ↗</a>
          <a class="btn-secondary" href="${escapeHtml(fw.substack_url)}" target="_blank" rel="noopener noreferrer">Substack Post ↗</a>
        </div>
      </div>
    </div>
  `;

  const drawerCopyHint = document.getElementById("drawerCopyHint");
  const showDrawerHint = () => {
    if (!drawerCopyHint) return;
    drawerCopyHint.hidden = false;
    setTimeout(() => { drawerCopyHint.hidden = true; }, 3500);
  };

  const topPromptBtn = document.getElementById("topCopyPromptBtn");
  topPromptBtn.addEventListener("click", () => {
    copyTextWithFeedback(fw.ai_prompt, topPromptBtn, "⚡ Copy Build Prompt");
    showDrawerHint();
  });

  const topNotionBtn = document.getElementById("topCopyNotionBtn");
  topNotionBtn.addEventListener("click", () => {
    copyTextWithFeedback(fw.copy_template, topNotionBtn, "📋 Copy Notion Checklist");
    showDrawerHint();
  });

  const copyBtn = document.getElementById("copyTemplateBtn");
  copyBtn.addEventListener("click", () =>
    copyTextWithFeedback(fw.copy_template, copyBtn, "Copy Notion Checklist")
  );

  drawerBackdropEl.hidden = false;
  detailDrawerEl.hidden = false;
  detailDrawerEl.classList.add("is-open");
  document.body.style.overflow = "hidden";
  drawerBodyEl.scrollTop = 0;
}

function closeDrawer() {
  drawerBackdropEl.hidden = true;
  detailDrawerEl.hidden = true;
  detailDrawerEl.classList.remove("is-open");
  drawerBodyEl.innerHTML = "";
  document.body.style.overflow = "";
  state.activeId = null;
}

function wireEvents() {
  themeToggleEl.addEventListener("click", toggleTheme);

  document.querySelectorAll("#audienceToggle .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#audienceToggle .seg-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.audience = btn.dataset.audience;
      render();
    });
  });

  document.querySelectorAll("#viewModeToggle .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#viewModeToggle .seg-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.layout = btn.dataset.layout;
      render();
    });
  });

  searchInputEl.addEventListener("input", (e) => {
    state.query = e.target.value;
    render();
  });

  const resetAll = (e) => {
    if (e) e.preventDefault();
    state.audience = "all";
    state.frameworkTag = "All";
    state.listStage = "all";
    state.query = "";
    state.expandedCols.clear();
    searchInputEl.value = "";
    document.querySelectorAll("#audienceToggle .seg-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.audience === "all");
    });
    render();
  };

  clearFiltersBtn.addEventListener("click", resetAll);
  resetBrandEl.addEventListener("click", resetAll);

  const tryFlagshipBtn = document.getElementById("tryFlagshipBtn");
  if (tryFlagshipBtn) {
    tryFlagshipBtn.addEventListener("click", () => {
      const board = document.getElementById("boardWorkspace");
      if (board) board.scrollIntoView({ behavior: "smooth" });
      openDrawerById("opportunity-solution-tree");
    });
  }

  // v2.0: Instant Problem Diagnoser & Custom Vibe-Code Prompt Engine
  const diagnoserForm = document.getElementById("diagnoserForm");
  const diagnoserInput = document.getElementById("diagnoserInput");
  const diagResultEl = document.getElementById("diagResult");

  function runDiagnosis(problemText) {
    const q = String(problemText || "").trim();
    if (!q || !window.ProofPMDiagnoser) return;
    diagnoserInput.value = q;
    const res = window.ProofPMDiagnoser.diagnoseProblem(q, state.all);
    if (!res) return;

    diagResultEl.hidden = false;

    // Honest "No strong match" state for nonsense / unrelated inputs
    if (res.noMatch) {
      diagResultEl.innerHTML = `
        <div class="diag-header">
          <div>
            <div class="diag-eyebrow">NO STRONG MATCH FOUND</div>
            <p class="diag-problem-echo">We couldn't find a strong playbook match for “${escapeHtml(res.query)}”.</p>
          </div>
          <button type="button" class="drawer-icon-btn" id="closeDiagBtn" title="Clear" aria-label="Clear search">✕</button>
        </div>
        <div class="no-match-body">
          <p class="no-match-hint">Try naming the <strong>user</strong>, the <strong>step where they get stuck</strong>, and <strong>what you expected</strong>—or try one of these PM topics:</p>
          <div class="no-match-chips">
            ${res.suggestedTopics
              .map(
                (t) => `<button type="button" class="ex-chip" data-suggest="${escapeHtml(t.query)}">${escapeHtml(t.label)}</button>`
              )
              .join("")}
          </div>
        </div>
      `;
      document.getElementById("closeDiagBtn").addEventListener("click", () => {
        diagResultEl.hidden = true;
        diagResultEl.innerHTML = "";
      });
      diagResultEl.querySelectorAll("[data-suggest]").forEach((btn) => {
        btn.addEventListener("click", () => runDiagnosis(btn.dataset.suggest));
      });
      return;
    }

    const st = STAGE_MAP[res.detectedStage] || STAGES[0];
    // Show matched playbooks FIRST (leading with "Why it fits"), then Copy Prompt buttons BELOW!
    diagResultEl.innerHTML = `
      <div class="diag-header">
        <div>
          <div class="diag-eyebrow">
            <span class="stage-dot dot-${st.id}" aria-hidden="true"></span>
            ${escapeHtml(res.bottleneckLabel)}
          </div>
          <p class="diag-problem-echo">Playbooks for: “${escapeHtml(res.query)}”</p>
        </div>
        <button type="button" class="drawer-icon-btn" id="closeDiagBtn" title="Clear diagnosis" aria-label="Clear diagnosis">✕</button>
      </div>

      <div class="diag-matches-grid">
        ${res.matches
          .map((fw, idx) => {
            const ytDeepLink = `${fw.youtube_url}&t=${fw.youtube_start_seconds}s`;
            return `
          <div class="diag-match-card">
            <div>
              <div class="diag-match-rank">MATCH #${idx + 1} · ${escapeHtml((fw.framework_tags || [])[0] || "Playbook")}</div>
              <h3 class="diag-match-title">${escapeHtml(fw.name)}</h3>
              <div class="diag-match-guest">${escapeHtml(fw.guest)}</div>
              <p class="diag-match-fit"><strong>Why it fits:</strong> ${escapeHtml(fw.when_to_use)}</p>
            </div>
            <div class="diag-match-actions">
              <button type="button" class="diag-open-btn" data-diag-open="${escapeHtml(fw.id)}">See the 4 steps →</button>
              <a class="ts-mini" href="${escapeHtml(ytDeepLink)}" target="_blank" rel="noopener noreferrer" title="Watch source clip at ${escapeHtml(fw.timestamp_hhmmss)}">Clip at ${escapeHtml(shortTs(fw.timestamp_hhmmss))}</a>
            </div>
          </div>`;
          })
          .join("")}
      </div>

      <div class="diag-prompt-bar">
        <button type="button" class="drawer-copy-btn primary" id="copyBuildPromptBtn">⚡ Copy Build Prompt</button>
        <button type="button" class="drawer-copy-btn secondary" id="copyStratPromptBtn">Copy Strategy Prompt</button>
        <button type="button" class="btn-secondary" id="togglePromptPreviewBtn">Preview Prompt ▾</button>
      </div>
      <div class="copy-hint" id="diagCopyHint" hidden>Copied! Paste it into Claude, Cursor, or ChatGPT and add your own product context.</div>

      <pre class="diag-prompt-preview" id="diagPromptPreview" hidden>${escapeHtml(res.buildPrompt)}</pre>
    `;

    document.getElementById("closeDiagBtn").addEventListener("click", () => {
      diagResultEl.hidden = true;
      diagResultEl.innerHTML = "";
    });

    const diagCopyHint = document.getElementById("diagCopyHint");
    const showDiagHint = () => {
      if (!diagCopyHint) return;
      diagCopyHint.hidden = false;
      setTimeout(() => { diagCopyHint.hidden = true; }, 3500);
    };

    const buildBtn = document.getElementById("copyBuildPromptBtn");
    buildBtn.addEventListener("click", () => {
      copyTextWithFeedback(res.buildPrompt, buildBtn, "⚡ Copy Build Prompt");
      showDiagHint();
    });

    const stratBtn = document.getElementById("copyStratPromptBtn");
    stratBtn.addEventListener("click", () => {
      copyTextWithFeedback(res.strategyPrompt, stratBtn, "Copy Strategy Prompt");
      showDiagHint();
    });

    const previewBtn = document.getElementById("togglePromptPreviewBtn");
    const previewPre = document.getElementById("diagPromptPreview");
    previewBtn.addEventListener("click", () => {
      previewPre.hidden = !previewPre.hidden;
      previewBtn.textContent = previewPre.hidden ? "Preview Prompt ▾" : "Hide Prompt ▴";
    });

    diagResultEl.querySelectorAll("[data-diag-open]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const fwId = btn.dataset.diagOpen;
        const idx = state.filtered.findIndex((f) => f.id === fwId);
        if (idx === -1) resetAll();
        openDrawerById(fwId);
      });
    });
  }

  if (diagnoserForm) {
    diagnoserForm.addEventListener("submit", (e) => {
      e.preventDefault();
      runDiagnosis(diagnoserInput.value);
    });
    document.querySelectorAll(".ex-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        runDiagnosis(chip.dataset.problem);
      });
    });
  }

  closeDrawerBtn.addEventListener("click", closeDrawer);
  drawerBackdropEl.addEventListener("click", closeDrawer);

  prevCardBtn.addEventListener("click", () => {
    const idx = state.filtered.findIndex((f) => f.id === state.activeId);
    if (idx > 0) openDrawerAtIndex(idx - 1);
  });
  nextCardBtn.addEventListener("click", () => {
    const idx = state.filtered.findIndex((f) => f.id === state.activeId);
    if (idx !== -1 && idx < state.filtered.length - 1) openDrawerAtIndex(idx + 1);
  });

  function switchView(view) {
    const isDebate = view === "debate";
    debateState.activeView = isDebate ? "debate" : "board";
    if (!detailDrawerEl.hidden) closeDrawer();

    playbookViewEl.hidden = isDebate;
    debateViewEl.hidden = !isDebate;

    boardTabBtn.classList.toggle("active", !isDebate);
    boardTabBtn.setAttribute("aria-pressed", String(!isDebate));
    debateTabBtn.classList.toggle("active", isDebate);
    debateTabBtn.setAttribute("aria-pressed", String(isDebate));

    if (isDebate) {
      if (window.location.hash !== "#debate") {
        history.replaceState(null, "", "#debate");
      }
      renderDebateArena();
    } else if (window.location.hash === "#debate") {
      history.replaceState(null, "", window.location.pathname + window.location.search);
    }
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function renderSideCard(side, sideKey, debateId) {
    const letter = sideKey === "side_a" ? "SIDE A" : "SIDE B";
    const pickTitle = sideKey === "side_a" ? "Pick Side A if…" : "Pick Side B if…";
    const clipId = `clip-${debateId}-${sideKey}`;
    const ytEmbedUrl = `https://www.youtube.com/embed/${encodeURIComponent(side.youtube_id)}?start=${side.start_seconds}&rel=0`;
    const ytWatchUrl = `https://www.youtube.com/watch?v=${encodeURIComponent(side.youtube_id)}&t=${side.start_seconds}s`;

    return `
      <article class="debate-side-card debate-${sideKey}">
        <div class="debate-side-top">
          <span class="debate-side-pill">${letter}</span>
          <span class="debate-clip-ts">Clip at ${escapeHtml(shortTs(side.timestamp))}</span>
        </div>
        <h3 class="debate-stance-title">${escapeHtml(side.label)}</h3>
        <blockquote class="debate-quote">“${escapeHtml(side.quote)}”</blockquote>
        <div class="debate-speaker-meta">
          <div class="debate-guest-name">— ${escapeHtml(side.guest)}</div>
          <div class="debate-ep-title">${escapeHtml(side.episode_title)}</div>
        </div>
        <div class="debate-source-row">
          <button
            type="button"
            class="debate-clip-btn"
            data-toggle-clip="${clipId}"
            data-embed-src="${ytEmbedUrl}"
            aria-expanded="false"
            aria-controls="${clipId}"
          >
            ▶ Watch Clip (${escapeHtml(shortTs(side.timestamp))})
          </button>
          <a href="${ytWatchUrl}" target="_blank" rel="noopener noreferrer" class="debate-source-link">YouTube ↗</a>
          ${
            side.substack_url
              ? `<a href="${escapeHtml(side.substack_url)}" target="_blank" rel="noopener noreferrer" class="debate-source-link">Substack ↗</a>`
              : ""
          }
        </div>
        <div class="debate-video-wrap" id="${clipId}" hidden>
          <div class="debate-video-frame"></div>
          <p class="debate-video-note">Starts 15s before transcript timestamp; audio timestamps may be offset from YouTube by a few minutes.</p>
        </div>
        <div class="debate-wins-box">
          <div class="debate-wins-label">✓ ${pickTitle}</div>
          <ul class="debate-wins-list">
            ${(side.when_it_wins || []).map((w) => `<li>${escapeHtml(w)}</li>`).join("")}
          </ul>
        </div>
      </article>
    `;
  }

  function renderDebateStage() {
    if (!debateStageEl || !debateState.all.length) return;
    const active =
      debateState.all.find((d) => d.id === debateState.activeId) || debateState.all[0];
    if (!active) return;
    debateState.activeId = active.id;

    const promptText = window.ProofPMDebates
      ? window.ProofPMDebates.buildDevilsAdvocatePrompt(active, debateState.userDilemma)
      : "";

    const dilemmaBanner = debateState.userDilemma
      ? `<div class="debate-dilemma-echo">Stress-testing: <strong>“${escapeHtml(debateState.userDilemma)}”</strong></div>`
      : `<p class="debate-stage-summary">${escapeHtml(active.summary)}</p>`;

    const runnerUpHtml = debateState.runnerUp
      ? `
        <div class="debate-runner-up">
          <span>Also relevant:</span>
          <button type="button" class="debate-runner-btn" data-select-debate="${escapeHtml(debateState.runnerUp.id)}">
            ${escapeHtml(debateState.runnerUp.title)} →
          </button>
        </div>
      `
      : "";

    debateStageEl.innerHTML = `
      <div class="debate-stage-header">
        <div>
          <div class="debate-cat-kicker">
            <span class="verified-dot" aria-hidden="true"></span>
            ${escapeHtml(active.category.toUpperCase())} · TEXT MATCHED TO PUBLISHED TRANSCRIPTS
          </div>
          <h2 class="debate-stage-title">${escapeHtml(active.title)}</h2>
          ${dilemmaBanner}
        </div>
      </div>

      <div class="debate-vs-grid">
        ${renderSideCard(active.side_a, "side_a", active.id)}
        <div class="debate-vs-divider" aria-hidden="true"><span>VS</span></div>
        ${renderSideCard(active.side_b, "side_b", active.id)}
      </div>

      <div class="debate-action-bar">
        <button type="button" class="diag-btn-primary" id="copyDebatePromptBtn">
          ⚡ Copy Devil's Advocate Prompt
        </button>
        <button type="button" class="diag-btn-ghost" id="toggleDebatePromptBtn">
          Preview Prompt ▾
        </button>
      </div>
      <div class="diag-copy-hint" id="debateCopyHint" hidden>
        ✓ Copied! Paste into Claude or ChatGPT to stress-test your decision from both sides.
      </div>
      <pre class="diag-prompt-preview" id="debatePromptPreview" hidden>${escapeHtml(promptText)}</pre>
      ${runnerUpHtml}
    `;

    // Wire inline YouTube clip toggles (lazy-load iframe only on click for fast page speed)
    debateStageEl.querySelectorAll("[data-toggle-clip]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const wrap = document.getElementById(btn.dataset.toggleClip);
        if (!wrap) return;
        const willOpen = wrap.hidden;
        wrap.hidden = !willOpen;
        btn.setAttribute("aria-expanded", String(willOpen));
        const frameHost = wrap.querySelector(".debate-video-frame");
        if (willOpen && frameHost && !frameHost.innerHTML) {
          frameHost.innerHTML = `<iframe src="${btn.dataset.embedSrc}" title="Source podcast clip" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>`;
        } else if (!willOpen && frameHost) {
          frameHost.innerHTML = "";
        }
      });
    });

    // Wire Devil's Advocate Copy + Preview buttons
    const copyBtn = document.getElementById("copyDebatePromptBtn");
    const copyHint = document.getElementById("debateCopyHint");
    if (copyBtn) {
      copyBtn.addEventListener("click", () => {
        copyTextWithFeedback(promptText, copyBtn, "⚡ Copy Devil's Advocate Prompt");
        if (copyHint) {
          copyHint.hidden = false;
          setTimeout(() => { copyHint.hidden = true; }, 3800);
        }
      });
    }

    const toggleBtn = document.getElementById("toggleDebatePromptBtn");
    const previewPre = document.getElementById("debatePromptPreview");
    if (toggleBtn && previewPre) {
      toggleBtn.addEventListener("click", () => {
        previewPre.hidden = !previewPre.hidden;
        toggleBtn.textContent = previewPre.hidden ? "Preview Prompt ▾" : "Hide Prompt ▴";
      });
    }

    debateStageEl.querySelectorAll("[data-select-debate]").forEach((btn) => {
      btn.addEventListener("click", () => {
        selectCuratedDebate(btn.dataset.selectDebate, true);
      });
    });
  }

  function renderDebateCatalog() {
    if (!debateCatalogGridEl || !debateState.all.length) return;
    const list =
      debateState.category === "All"
        ? debateState.all
        : debateState.all.filter((d) => d.category === debateState.category);

    debateCatalogGridEl.innerHTML = list
      .map((d) => {
        const isActive = d.id === debateState.activeId;
        return `
          <button
            type="button"
            class="debate-cat-card${isActive ? " is-active" : ""}"
            data-catalog-debate="${escapeHtml(d.id)}"
          >
            <div class="debate-cat-card-top">
              <span class="debate-cat-badge">${escapeHtml(d.category)}</span>
              ${isActive ? `<span class="debate-active-pill">Viewing</span>` : `<span class="debate-open-arrow">View clash →</span>`}
            </div>
            <h3 class="debate-cat-card-title">${escapeHtml(d.title)}</h3>
            <p class="debate-cat-card-summary">${escapeHtml(d.summary)}</p>
            <div class="debate-cat-guests">
              <span><strong>${escapeHtml(d.side_a.guest)}</strong></span>
              <span class="debate-cat-vs">vs</span>
              <span><strong>${escapeHtml(d.side_b.guest)}</strong></span>
            </div>
          </button>
        `;
      })
      .join("");

    debateCatalogGridEl.querySelectorAll("[data-catalog-debate]").forEach((card) => {
      card.addEventListener("click", () => {
        selectCuratedDebate(card.dataset.catalogDebate, true);
      });
    });
  }

  function renderDebateArena() {
    renderDebateStage();
    renderDebateCatalog();
  }

  function selectCuratedDebate(debateId, scrollToStage) {
    debateState.activeId = debateId;
    debateState.userDilemma = "";
    debateState.runnerUp = null;
    if (debateNoMatchEl) debateNoMatchEl.hidden = true;
    renderDebateArena();
    if (scrollToStage && debateStageEl) {
      debateStageEl.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function runDebateMatch(rawText) {
    const q = String(rawText || "").trim();
    if (!q || !window.ProofPMDebates || !debateState.all.length) return;
    debateInputEl.value = q;
    const res = window.ProofPMDebates.matchDebate(q, debateState.all);

    if (!res.matched) {
      debateNoMatchEl.hidden = false;
      debateNoMatchEl.innerHTML = `
        <div class="diag-header">
          <div>
            <div class="diag-eyebrow">NO STRONG DEBATE MATCH</div>
            <p class="diag-problem-echo">No verified Growth Podcast clash matched “${escapeHtml(res.query)}”.</p>
          </div>
          <button type="button" class="drawer-icon-btn" id="closeDebateNoMatchBtn" title="Dismiss" aria-label="Dismiss message">✕</button>
        </div>
        <div class="no-match-body">
          <p class="no-match-hint">Debate Arena covers 8 verified PM trade-offs (PRDs, AI pricing, craft vs. MVP, discovery vs. A/B testing, PLG vs. sales, customer requests, PM coding, and frameworks). Try one of these:</p>
          <div class="no-match-chips">
            ${res.suggestions
              .map(
                (s) => `<button type="button" class="ex-chip" data-suggest-debate="${escapeHtml(s.id)}">${escapeHtml(s.short_title)}</button>`
              )
              .join("")}
          </div>
        </div>
      `;
      const closeBtn = document.getElementById("closeDebateNoMatchBtn");
      if (closeBtn) closeBtn.addEventListener("click", () => { debateNoMatchEl.hidden = true; });
      debateNoMatchEl.querySelectorAll("[data-suggest-debate]").forEach((btn) => {
        btn.addEventListener("click", () => {
          debateInputEl.value = "";
          selectCuratedDebate(btn.dataset.suggestDebate, true);
        });
      });
      return;
    }

    debateNoMatchEl.hidden = true;
    debateState.activeId = res.debate.id;
    debateState.userDilemma = q;
    debateState.runnerUp = res.runnerUp;
    renderDebateArena();
    if (debateStageEl) {
      debateStageEl.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  boardTabBtn.addEventListener("click", () => switchView("board"));
  debateTabBtn.addEventListener("click", () => switchView("debate"));
  resetBrandEl.addEventListener("click", () => {
    if (debateState.activeView === "debate") switchView("board");
  });

  if (debateFormEl) {
    debateFormEl.addEventListener("submit", (e) => {
      e.preventDefault();
      runDebateMatch(debateInputEl.value);
    });
    document.querySelectorAll(".debate-ex-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        runDebateMatch(chip.dataset.dilemma);
      });
    });
  }

  if (debateCatFilterEl) {
    debateCatFilterEl.addEventListener("click", (e) => {
      const btn = e.target.closest(".seg-btn");
      if (!btn) return;
      debateState.category = btn.dataset.dcat;
      debateCatFilterEl.querySelectorAll(".seg-btn").forEach((b) => {
        b.classList.toggle("active", b === btn);
      });
      renderDebateCatalog();
    });
  }

  document.addEventListener("keydown", (e) => {
    if (
      e.key === "/" &&
      debateState.activeView === "board" &&
      document.activeElement !== searchInputEl &&
      document.activeElement !== diagnoserInput &&
      detailDrawerEl.hidden
    ) {
      e.preventDefault();
      searchInputEl.focus();
    } else if (e.key === "Escape") {
      if (!detailDrawerEl.hidden) closeDrawer();
    } else if (!detailDrawerEl.hidden) {
      const idx = state.filtered.findIndex((f) => f.id === state.activeId);
      if (e.key === "ArrowLeft" && idx > 0) openDrawerAtIndex(idx - 1);
      if (e.key === "ArrowRight" && idx !== -1 && idx < state.filtered.length - 1) openDrawerAtIndex(idx + 1);
    }
  });

  // Expose switchView for hash routing on init
  window.__proofpmSwitchView = switchView;
}

async function init() {
  initTheme();
  wireEvents();
  if (Array.isArray(window.GROWTHPOD_FRAMEWORKS)) {
    state.all = window.GROWTHPOD_FRAMEWORKS;
  } else {
    const res = await fetch("data/frameworks.json");
    state.all = await res.json();
  }
  if (Array.isArray(window.PROOFPM_DEBATES)) {
    debateState.all = window.PROOFPM_DEBATES;
  } else {
    try {
      const dRes = await fetch("data/debates.json");
      debateState.all = await dRes.json();
    } catch {
      debateState.all = [];
    }
  }
  if (debateState.all.length) {
    debateState.activeId = debateState.all[0].id;
  }
  render();
  if (window.location.hash === "#debate" && typeof window.__proofpmSwitchView === "function") {
    window.__proofpmSwitchView("debate");
  }
}

init();
