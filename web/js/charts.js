"use strict";
(function () {
  const filters = buildFilters($("filters"), ["issuer", "action", "tradition", "archive"], render);
  const years = [...new Set(DOCS.map(d => d.y).filter(Boolean))].sort((a, b) => a - b);
  const OTHER = new Set(["unclassified", "unknown"]);
  const label = row => row[2] ?? row[0];

  function ticks(max) {
    const raw = Math.max(max, 1) / 4, mag = 10 ** Math.floor(Math.log10(raw));
    const step = Math.max(1, [1, 2, 5, 10].map(m => m * mag).find(s => s >= raw));
    const out = [];
    for (let v = 0; v < max + step; v += step) out.push(v);
    return out;
  }
  // bar with 4px rounded data end, square at the baseline
  function barPath(x, y, w, h, horizontal) {
    const r = Math.min(4, horizontal ? w : h, (horizontal ? h : w) / 2);
    return horizontal
      ? `M${x} ${y}h${w - r}a${r} ${r} 0 0 1 ${r} ${r}v${h - 2 * r}a${r} ${r} 0 0 1 ${-r} ${r}h${r - w}z`
      : `M${x} ${y + h}v${r - h}a${r} ${r} 0 0 1 ${r} ${-r}h${w - 2 * r}a${r} ${r} 0 0 1 ${r} ${r}v${h - r}z`;
  }
  function hover(node, row, link) {
    node.addEventListener("pointermove", ev => showTip(`<b>${esc(label(row))}</b><br>${count(row[1], "charter")}`, ev));
    node.addEventListener("pointerleave", hideTip);
    if (link) node.addEventListener("click", () => location.href = "explorer.html#" + new URLSearchParams(link(row)));
  }
  function figure(title, rows, wide, note) {
    const f = document.createElement("figure");
    f.className = "panel" + (wide ? " wide" : "");
    f.style.margin = 0;
    f.innerHTML = `<h2>${esc(title)}</h2>` + (note ? `<p class="note" style="margin-top:0">${esc(note)}</p>` : "");
    $("charts").appendChild(f);
    return svg => {
      f.appendChild(svg);
      f.insertAdjacentHTML("beforeend", `<details><summary>${t("table")}</summary><table>`
        + rows.map(r => `<tr><td>${esc(label(r))}</td><td class="num">${r[1]}</td></tr>`).join("") + "</table></details>");
    };
  }
  function columns(title, rows, link, wide, note) {
    const add = figure(title, rows, wide, note);
    const W = Math.max(320, (wide ? $("charts").clientWidth : Math.min($("charts").clientWidth, 560)) - 40);
    const H = 220, left = 32, bottom = 22, top = 16;
    const svg = el("svg", {class: "chart", viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": title});
    const t = ticks(Math.max(...rows.map(r => r[1]))), max = t[t.length - 1];
    const y = v => top + (H - top - bottom) * (1 - v / max), slot = (W - left) / rows.length;
    t.forEach(v => svg.append(el("line", {class: "gridline", x1: left, x2: W, y1: y(v), y2: y(v)}),
      el("text", {x: left - 6, y: y(v) + 4, "text-anchor": "end"}, v)));
    const peak = Math.max(...rows.map(r => r[1]));
    rows.forEach((row, i) => {
      const w = Math.min(28, slot - 2), x = left + i * slot + (slot - w) / 2;
      if (row[1]) svg.appendChild(el("path", {class: "bar", d: barPath(x, y(row[1]), w, y(0) - y(row[1]))}));
      if (row[1] === peak && peak) svg.appendChild(el("text", {x: x + w / 2, y: y(row[1]) - 4, "text-anchor": "middle"}, row[1]));
      if (slot > 30 || i % 2 === 0) svg.appendChild(el("text", {x: x + w / 2, y: H - 6, "text-anchor": "middle"}, label(row)));
      const hit = el("rect", {class: "hit", x: left + i * slot, y: top, width: slot, height: H - top - bottom});
      hover(hit, row, link); svg.appendChild(hit);
    });
    add(svg);
  }
  function bars(title, rows, link, note) {
    const add = figure(title, rows, false, note);
    const W = Math.max(300, Math.min($("charts").clientWidth, 560) - 40), left = 170, line = 24;
    const svg = el("svg", {class: "chart", viewBox: `0 0 ${W} ${rows.length * line + 4}`, role: "img", "aria-label": title});
    const max = Math.max(...rows.map(r => r[1]), 1);
    rows.forEach((row, i) => {
      const y = i * line + 4, w = (W - left - 36) * row[1] / max;
      svg.appendChild(el("text", {x: left - 8, y: y + 13, "text-anchor": "end"}, label(row)));
      if (row[1]) svg.appendChild(el("path", {class: "bar" + (OTHER.has(row[0]) ? " other" : ""), d: barPath(left, y + 1, Math.max(w, 2), 16, true)}));
      svg.appendChild(el("text", {x: left + w + 6, y: y + 13}, row[1]));
      const hit = el("rect", {class: "hit", x: 0, y, width: W, height: line});
      hover(hit, row, link); svg.appendChild(hit);
    });
    add(svg);
  }
  function tally(docs, get, name = tv) {
    const m = new Map();
    docs.forEach(d => [].concat(get(d)).forEach(v => m.set(v, (m.get(v) || 0) + 1)));
    // real categories by size, then the unknowns
    return [...m].sort((a, b) => OTHER.has(a[0]) - OTHER.has(b[0]) || b[1] - a[1]).map(([k, n]) => [k, n, name(k)]);
  }

  function render() {
    const docs = DOCS.filter(filters.match);
    const current = () => Object.fromEntries(Object.entries(filters.state).filter(e => e[1]));
    const link = key => row => ({...current(), [key]: row[0]});
    $("tiles").innerHTML = [
      [docs.length, "tile_all"],
      [docs.filter(d => d.place).length, "tile_mapped"],
      [docs.filter(d => d.tradition === "Original").length, "tile_original"],
      [docs.filter(d => d.doubts.length).length, "tile_doubt"],
    ].map(([n, key]) => `<div class="panel tile"><b>${n}</b><span>${t(key)}</span></div>`).join("");
    $("charts").replaceChildren();
    if (!docs.length) return;
    const undated = docs.filter(d => !d.y).length;
    columns(t("c_year"), years.map(y => [y, docs.filter(d => d.y === y).length]), link("year"), true,
      undated ? t("c_undated", {n: undated}) : "");
    columns(t("c_month"), MONTHS.map((m, i) => [m, docs.filter(d => d.m === i + 1).length]), null, false,
      t("c_no_month", {n: docs.filter(d => !d.m).length}));
    bars(t("c_issuer"), tally(docs, d => d.issuer), link("issuer"), t("c_issuer_note"));
    bars(t("c_action"), tally(docs, d => d.action), link("action"), t("c_action_note"));
    bars(t("c_archive"), tally(docs, d => d.archive), link("archive"), t("c_archive_note"));
    bars(t("c_tradition"), tally(docs, d => d.tradition), link("tradition"));
    bars(t("c_places"), tally(docs, d => d.place || [], id => pname(INDEX.places[id])).slice(0, 12), link("place"));
    bars(t("c_editions"), tally(docs, d => d.editions, k => k), link("edition"), t("c_editions_note"));
  }
  let pending;
  addEventListener("resize", () => { clearTimeout(pending); pending = setTimeout(render, 200); });
  render();
})();
