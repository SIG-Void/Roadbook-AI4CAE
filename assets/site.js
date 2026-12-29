const body = document.body;
const zh = body.dataset.locale === "zh";
const menu = document.querySelector(".menu-toggle");
const rail = document.querySelector(".rail");
const mobile = window.matchMedia("(max-width: 800px)");
const main = document.querySelector("main");
const dialog = document.querySelector("dialog");
const launch = document.querySelector(".search-launch");
const query = document.querySelector("#query");
const statusLine = document.querySelector(".search-status");
const results = document.querySelector(".results");
const resultLimit = 12;
let requestedIndex;
let index = readEmbeddedIndex();
let visibleResults = resultLimit;

function setMenu(open, focus = false) {
  body.classList.toggle("menu-open", open);
  menu.setAttribute("aria-expanded", String(open));
  main.inert = open;
  if (open && focus) {
    const activePage = rail.querySelector("[aria-current=page]");
    const collapsed = activePage.closest("details:not([open])");
    (collapsed ? collapsed.querySelector("summary") : activePage).focus();
  }
  if (!open && focus) menu.focus();
}

menu.addEventListener("click", () => setMenu(!body.classList.contains("menu-open"), true));
document.querySelector(".scrim").addEventListener("click", () => setMenu(false, true));
rail.addEventListener("click", event => {
  if (event.target.closest("a")) setMenu(false);
});
mobile.addEventListener("change", () => setMenu(false));
window.addEventListener("pageshow", () => setMenu(false));

const outline = document.querySelector(".inline-toc");
document.querySelector(".outline-shortcut")?.addEventListener("click", event => {
  event.preventDefault();
  setMenu(false);
  outline.open = true;
  outline.scrollIntoView({block: "start", behavior: "instant"});
  outline.querySelector("summary").focus({preventScroll: true});
});
outline?.addEventListener("click", event => {
  const link = event.target.closest("nav a");
  if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  outline.open = false;
  // Collapsing the list changes the target position. Let native anchor navigation follow.
  const target = document.getElementById(decodeURIComponent(link.hash.slice(1)));
  if (target) {
    target.tabIndex = -1;
    target.focus({preventScroll: true});
  }
});

const toc = [...document.querySelectorAll(".contents a")];
const sections = toc.map(link => document.getElementById(decodeURIComponent(link.hash.slice(1))));
let scrollQueued = false;
function markSection() {
  const top = document.querySelector(".mast").offsetHeight + 55;
  let current = 0;
  for (let n = 0; n < sections.length; n++) {
    if (sections[n].getBoundingClientRect().top > top) break;
    current = n;
  }
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 3) current = sections.length - 1;
  toc.forEach((link, i) => {
    if (i === current) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
  scrollQueued = false;
}
if (sections.length) {
  markSection();
  window.addEventListener("scroll", () => {
    if (!scrollQueued) requestAnimationFrame(markSection);
    scrollQueued = true;
  }, {passive: true});
}

const shortcut = /Mac|iPhone|iPad/.test(navigator.platform) ? "⌘ K" : "Ctrl K";
launch.querySelector("kbd").textContent = shortcut;
function readEmbeddedIndex() {
  const block = document.getElementById("search-index");
  if (!block) return;
  try {
    const entries = JSON.parse(block.textContent);
    if (Array.isArray(entries)) return entries;
  } catch {
    // The standalone index also serves older pages and incomplete data blocks.
  }
}

function indexData() {
  if (!requestedIndex) {
    requestedIndex = fetch(body.dataset.root + "search-" + body.dataset.locale + ".json")
      .then(response => {
        if (!response.ok) throw new Error("Search index unavailable");
        return response.json();
      }).catch(error => { requestedIndex = undefined; throw error; });
  }
  return requestedIndex;
}

function field(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}

function normalizeSearch(value) {
  return value.normalize("NFKC").toLocaleLowerCase().replace(/·/g, " ").replace(/(\d)\.(?=\d)/g, "$1·")
    .replace(/[^\p{L}\p{N}·]+/gu, " ").replace(/·/g, ".").trim();
}

function updateResults() {
  results.replaceChildren();
  const term = normalizeSearch(query.value);
  if (!term) {
    statusLine.textContent = zh ? "试试 吸能盒、机翼或 OpenFOAM。" : "Try crash box, wing, or OpenFOAM.";
    return;
  }
  if (!index) {
    statusLine.textContent = zh ? "正在搜索…" : "Searching…";
    return;
  }
  const words = term.split(/\s+/);
  const matches = [];
  for (const item of index) {
    const name = normalizeSearch(item.label);
    const title = normalizeSearch(item.paper_title || "");
    const identifiers = normalizeSearch(item.identifier || "");
    const description = normalizeSearch(item.text);
    const page = normalizeSearch(item.page);
    const fields = [name, title, identifiers, description, page].join(" ");
    const exact = name === term || title === term || identifiers === term;
    const compactName = name.replaceAll(" ", "") === term.replaceAll(" ", "");
    if (!compactName && !words.every(word => fields.includes(word))) continue;
    const score = (exact ? 100 : 0) + (compactName ? 20 : 0) +
      words.reduce((sum, word) => sum + (name.includes(word) ? 8 : 0) +
        (title.includes(word) || identifiers.includes(word) ? 5 : 0) +
        (description.includes(word) ? 2 : 0) + (page === word ? 1 : 0), 0);
    matches.push({item, score});
  }
  matches.sort((a, b) => b.score - a.score);
  statusLine.textContent = matches.length
    ? (zh ? "找到 " + matches.length + " 条结果" : matches.length + (matches.length === 1 ? " result" : " results"))
    : (zh ? "没有找到匹配的条目。可以换一个项目名或关键词。" : "No matches. Try a project name or another search term.");
  for (const {item} of matches.slice(0, visibleResults)) {
    const result = document.createElement("li");
    const link = document.createElement("a");
    link.href = body.dataset.root + item.url;
    link.append(field("small", item.page), field("strong", item.label));
    if (item.paper_title) link.append(field("cite", item.paper_title));
    if (item.text) {
      const content = item.text.toLocaleLowerCase();
      const fullMatch = content.indexOf(query.value.trim().toLocaleLowerCase());
      const first = fullMatch >= 0 ? fullMatch : content.indexOf(words[0]);
      const start = Math.max(0, first - 32);
      const excerpt = (start ? "…" : "") + item.text.slice(start, start + 135) +
        (item.text.length > start + 135 ? "…" : "");
      link.append(field("p", excerpt));
    }
    result.append(link);
    results.append(result);
  }
  if (matches.length > visibleResults) {
    const more = field("button", zh ? "显示更多" : "Show more");
    more.className = "more";
    more.addEventListener("click", () => {
      const firstNew = visibleResults;
      visibleResults += resultLimit;
      updateResults();
      results.querySelectorAll("a")[firstNew]?.focus();
    });
    const row = document.createElement("li");
    row.append(more);
    results.append(row);
  }
}

async function openSearch() {
  if (dialog.open) return;
  setMenu(false);
  dialog.returnValue = "";
  dialog.showModal();
  query.focus();
  query.select();
  updateResults();
  if (index) return;
  try { index = await indexData(); updateResults(); }
  catch { statusLine.textContent = zh ? "搜索暂时不可用。关闭并重新打开可重试。" : "Search is unavailable. Reopen it to retry."; }
}
launch.addEventListener("click", openSearch);
document.querySelector(".escape").addEventListener("click", () => dialog.close());
dialog.addEventListener("close", () => {
  if (dialog.returnValue !== "navigate") launch.focus({preventScroll: true});
});
dialog.addEventListener("click", event => {
  const link = event.target.closest(".results a");
  if (link) {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    dialog.close("navigate");
    if (link.pathname === location.pathname && link.search === location.search && link.hash) {
      const section = document.getElementById(decodeURIComponent(link.hash.slice(1)));
      if (section) requestAnimationFrame(() => {
        if (section.matches("details")) section.open = true;
        section.tabIndex = -1;
        section.focus({preventScroll: true});
        section.scrollIntoView({block: "start", behavior: "instant"});
      });
    }
    return;
  }
  if (event.target !== dialog) return;
  const rect = dialog.getBoundingClientRect();
  if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
});
query.addEventListener("input", () => { visibleResults = resultLimit; updateResults(); });
dialog.addEventListener("keydown", event => {
  if (event.isComposing || event.keyCode === 229) return;
  if (event.key === "Escape") {
    event.preventDefault();
    dialog.close();
    return;
  }
  if (!["ArrowDown", "ArrowUp", "Enter"].includes(event.key)) return;
  const links = [...results.querySelectorAll("a")];
  if (!links.length) return;
  if (event.key === "Enter" && document.activeElement === query) { event.preventDefault(); links[0].click(); }
  if (event.key === "ArrowDown" || event.key === "ArrowUp") {
    event.preventDefault();
    const i = links.indexOf(document.activeElement) + (event.key === "ArrowDown" ? 1 : -1);
    (i < 0 ? query : links[Math.min(i, links.length - 1)]).focus();
  }
});
document.addEventListener("keydown", event => {
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
    event.preventDefault(); openSearch();
  }
  if (event.key === "Escape" && body.classList.contains("menu-open")) setMenu(false, true);
});

const localeBar = document.querySelector(".locales");
const alternate = localeBar.querySelector("a:not([aria-current])");
const alternatePage = new URL(alternate.href);
alternatePage.search = location.search;
const translatedAnchors = JSON.parse(document.querySelector("#site-language")?.dataset.fragments || localeBar.dataset.fragments || "{}");
function updateAlternateLink() {
  let anchor = "";
  try { anchor = decodeURIComponent(location.hash.slice(1)); }
  catch { /* Unknown fragments still lead to the translated page. */ }
  const translated = Object.hasOwn(translatedAnchors, anchor) ? translatedAnchors[anchor] : "";
  alternatePage.hash = translated || "";
  alternate.href = alternatePage.href;
}
// Old unprefixed links can contain a Chinese chapter name.
if (!zh && location.hash) {
  let sharedAnchor;
  try { sharedAnchor = decodeURIComponent(location.hash.slice(1)); } catch { /* Invalid URL fragment. */ }
  if (sharedAnchor && !document.getElementById(sharedAnchor)) {
    const section = Object.keys(translatedAnchors).find(id => translatedAnchors[id] === sharedAnchor);
    const target = section && document.getElementById(section);
    if (target) {
      const next = new URL(location.href);
      next.hash = section;
      history.replaceState(history.state, "", next.href);
      target.scrollIntoView({block: "start"});
    }
  }
}
// Shared links, search results and language switches restore the matching view.
function restoreView() {
  updateAlternateLink();
  let id;
  try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
  let target = document.getElementById(id);
  if (!target && id) {
    target = [...main.querySelectorAll("[data-former-ids]")].find(el => el.dataset.formerIds.split(" ").includes(id));
    if (target) {
      rememberView(target.id);
      target.scrollIntoView({block: "start", behavior: "instant"});
    }
  }
  const container = target?.closest("details");
  if (container) container.open = true;
  if (target?.matches(".field input")) target.checked = true;
}
function rememberView(id) {
  const next = new URL(location.href);
  next.hash = id;
  history.replaceState(history.state, "", next);
  updateAlternateLink();
}
restoreView();
window.addEventListener("hashchange", restoreView);
document.querySelectorAll("article details[id]:not(.inline-toc)").forEach(detail => {
  detail.addEventListener("toggle", () => {
    if (detail.open && !detail.contains(document.getElementById(location.hash.slice(1)))) rememberView(detail.id);
    else if (!detail.open && location.hash === "#" + detail.id) rememberView("");
  });
});
document.querySelectorAll(".field input").forEach(input => {
  input.addEventListener("change", () => rememberView(input.id));
});

// Cumulative [designs selected, vehicle targets retained] for each tied group.
// Regenerate with rims.py --curve using the table linked in the article.
const rimSelection = document.getElementById("rim-selection");
if (rimSelection) {
  const curve = [[1,0],[2,1],[3,2],[4,3],[5,3],[8,6],[9,7],[10,8],[11,9],[12,10],[13,10],[16,13],[19,14],[26,17],[28,17],[34,17],[40,19],[50,23],[56,27],[64,30],[71,32],[84,36],[97,39],[104,40],[113,41],[132,43],[148,48],[164,52],[174,56],[196,59],[215,63],[234,68],[251,71],[276,74],[295,78],[319,80],[343,81],[362,82],[376,83],[397,85],[424,90],[435,91],[451,91],[467,91],[480,91],[497,91],[510,91],[527,92],[538,92],[550,92],[568,92],[577,92],[585,92],[589,92],[597,92],[612,92],[618,92],[632,92],[642,92],[658,92],[670,92],[678,92],[687,92],[698,92],[701,92],[711,92],[724,92],[736,92],[746,92],[758,92],[763,92],[768,92],[772,92],[778,92],[782,92],[797,92],[809,92],[821,92],[825,92],[828,92],[838,92],[844,92],[850,92],[859,92],[862,92],[865,92],[868,92],[873,92],[877,92],[885,92],[887,92],[890,92],[893,92],[894,92],[895,92],[896,92],[897,92],[899,92],[901,92],[902,92],[903,92],[904,92]];
  const slider = rimSelection.querySelector("input");
  const bar = rimSelection.querySelector(".rim-bar");
  const targetCount = curve[curve.length - 1][1];
  function drawSelection() {
    const rank = Number(slider.value);
    const [selected, hits] = curve.find(([count]) => count >= rank);
    rimSelection.querySelector("output").value = zh ? `第 ${rank} 名` : `#${rank}`;
    bar.style.setProperty("--share", (100 * hits / targetCount) + "%");
    rimSelection.querySelector(".rim-counts").textContent = zh
      ? `入选 ${selected} 款，覆盖整车名单中的 ${hits} 款，漏掉 ${targetCount - hits} 款。`
      : `${selected} selected. ${hits} of ${targetCount} targets retained. ${targetCount - hits} missed.`;
  }
  slider.addEventListener("input", drawSelection);
  drawSelection();
  rimSelection.hidden = false;
}

const comparison = document.querySelector(".dataset-compare");
if (comparison) {
  const choices = [...comparison.querySelectorAll("select")];
  const pairs = [...comparison.querySelectorAll("button")];
  const table = comparison.querySelector(".pair-results");
  const profiles = new Map([...document.querySelectorAll(".dataset-profile")].map(profile =>
    [profile.dataset.name, profile]));
  function compare(changed) {
    const [a, b] = choices.map(control => control.value);
    const selected = [profiles.get(a), profiles.get(b)];
    choices.forEach((control, n) => {
      for (const option of control.options) option.disabled = option.value === choices[1 - n].value;
    });
    pairs.forEach(button => button.setAttribute("aria-pressed",
      String(button.dataset.left === a && button.dataset.right === b)));
    const facts = selected.map(profile => [...profile.querySelectorAll("dd")]);
    const grid = document.createElement("dl");
    selected[0].querySelectorAll("dt").forEach((term, i) => {
      grid.append(term.cloneNode(true), facts[0][i].cloneNode(true), facts[1][i].cloneNode(true));
    });
    const links = selected.map(profile => {
      const link = document.createElement("a");
      link.href = "#" + encodeURIComponent(profile.closest("li").id);
      link.textContent = profile.dataset.name + " ↓";
      const cell = document.createElement("dd");
      cell.append(link);
      return cell;
    });
    const title = document.createElement("dt");
    title.textContent = zh ? "数据集详情" : "Dataset details";
    grid.append(title, ...links);
    table.replaceChildren(grid);
    const codes = selected.map(profile => profile.dataset.code).join("-");
    alternatePage.searchParams.set("sets", codes);
    if (changed) {
      const url = new URL(location.href);
      url.searchParams.set("sets", codes);
      if (url.protocol !== "file:") history.replaceState(history.state, "", url);
      rememberView("compare");
    } else updateAlternateLink();
  }
  choices.forEach(control => control.addEventListener("change", compare));
  pairs.forEach(button => button.addEventListener("click", () => {
    choices[0].value = button.dataset.left;
    choices[1].value = button.dataset.right;
    compare(true);
  }));
  const saved = new URL(location.href).searchParams.get("sets")?.split("-");
  if (saved?.length === 2 && saved[0] !== saved[1]) {
    const options = choices.map((control, i) => [...control.options].find(o => o.dataset.code === saved[i]));
    if (options.every(Boolean)) options.forEach(option => option.selected = true);
  }
  compare(false);
  comparison.hidden = false;
}

const contact = document.querySelector('.wechat-contact');
if (contact) {
  const copy = contact.querySelector('button');
  const id = contact.querySelector('span');
  const label = copy.textContent;
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(id.textContent);
      copy.textContent = zh ? '已复制' : 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(id);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copy.textContent = zh ? '请手动复制' : 'Copy manually';
    }
    setTimeout(() => { copy.textContent = label; }, 2500);
  });
}
