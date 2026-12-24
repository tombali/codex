"use strict";
(function () {
  const filters = buildFilters($("filters"), ["issuer", "action", "form", "tradition", "archive"], render, null, COUNTED);
  const years = [...new Set(COUNTED.map(d => d.y).filter(Boolean))].sort((a, b) => a - b);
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
    const y = v => top + (H - top - bottom) * (1 - v / max), slot = (W - left) / rows.length, every = Math.ceil(34 / slot);   // room for a label
    t.forEach(v => svg.append(el("line", {class: "gridline", x1: left, x2: W, y1: y(v), y2: y(v)}),
      el("text", {x: left - 6, y: y(v) + 4, "text-anchor": "end"}, v)));
    const peak = Math.max(...rows.map(r => r[1]));
    rows.forEach((row, i) => {
      const w = Math.min(28, slot - 2), x = left + i * slot + (slot - w) / 2;
      if (row[1]) svg.appendChild(el("path", {class: "bar", d: barPath(x, y(row[1]), w, y(0) - y(row[1]))}));
      if (row[1] === peak && peak) svg.appendChild(el("text", {x: x + w / 2, y: y(row[1]) - 4, "text-anchor": "middle"}, row[1]));
      if (i % every === 0) svg.appendChild(el("text", {x: x + w / 2, y: H - 6, "text-anchor": "middle"}, label(row)));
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
  // one dot per transaction on a log scale; filled = sold, ring = pledged
  const OBJECTS = ["vineyard", "land", "house", "estate", "island", "saltpans", "boat", "goods", "serfs", "revenue", "other"];
  function prices(docs, unit, note) {
    const all = docs.flatMap(d => d.prices.filter(p => p[3] === unit).map(p => ({d, kind: p[0], object: p[1], amount: p[2]})));
    if (!all.length) return;
    const num = n => n.toLocaleString(HR ? "hr" : "en", {maximumFractionDigits: 1});
    const median = list => { const s = list.map(x => x.amount).sort((a, b) => a - b), m = s.length >> 1;
      return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
    const rows = OBJECTS.map(o => [o, all.filter(x => x.object === o)]).filter(r => r[1].length);
    const f = document.createElement("figure");
    f.className = "panel wide"; f.style.margin = 0;
    f.innerHTML = `<h2>${t("c_price_" + unit)}</h2><p class="note" style="margin-top:0">${note}</p>`
      + `<p class="note"><span class="dotkey"></span> ${t("c_sold")} &nbsp; <span class="dotkey ring"></span> ${t("c_pledged")}</p>`;
    $("charts").appendChild(f);
    const W = Math.max(320, $("charts").clientWidth - 40), left = 110, right = 70, line = 34;
    const H = rows.length * line + 24;
    const svg = el("svg", {class: "chart", viewBox: `0 -16 ${W} ${H + 16}`, role: "img", "aria-label": t("c_price_" + unit)});
    const lo = Math.log10(Math.min(1, ...all.map(x => x.amount))), hi = Math.log10(Math.max(...all.map(x => x.amount)) * 1.15);
    const x = v => left + (W - left - right) * (Math.log10(v) - lo) / (hi - lo);
    [1, 3, 10, 30, 100, 300, 1000, 3000].filter(v => Math.log10(v) <= hi).forEach(v => svg.append(
      el("line", {class: "gridline", x1: x(v), x2: x(v), y1: 0, y2: H - 18}),
      el("text", {x: x(v), y: H - 4, "text-anchor": "middle"}, num(v))));
    svg.appendChild(el("text", {x: W - right + 8, y: -4}, t("c_median")));
    rows.forEach(([object, list], i) => {
      const y = i * line + line / 2;
      svg.appendChild(el("text", {x: left - 10, y: y + 4, "text-anchor": "end"}, `${t("o_" + object)} (${list.length})`));
      svg.appendChild(el("line", {class: "median", x1: x(median(list)), x2: x(median(list)), y1: y - 13, y2: y + 13}));
      svg.appendChild(el("text", {x: W - right + 8, y: y + 4}, num(median(list))));
      const used = [];                       // push dots apart vertically when they would overlap
      [...list].sort((a, b) => a.amount - b.amount).forEach(item => {
        const cx = x(item.amount);
        const dy = [0, -7, 7, -12, 12].find(o => !used.some(u => u[1] === o && Math.abs(u[0] - cx) < 8)) ?? 0;
        used.push([cx, dy]);
        const dot = el("circle", {class: "dot" + (item.kind === "pledge" ? " ring" : ""), cx, cy: y + dy, r: 4, tabindex: 0});
        const tip = ev => showTip(`<b>${t("number_short")} ${numberOf(item.d)}</b>, ${esc(dateLabel(item.d))}<br>`
          + `${t("pk_" + item.kind)}, ${t("o_" + item.object)}: ${count(item.amount, unit)}`, ev);
        dot.addEventListener("pointermove", tip);
        dot.addEventListener("focus", () => { const r = dot.getBoundingClientRect(); tip({clientX: r.left, clientY: r.top}); });
        ["pointerleave", "blur"].forEach(e => dot.addEventListener(e, hideTip));
        const open = () => location.href = charterLink(item.d);
        dot.addEventListener("click", open);
        dot.addEventListener("keydown", ev => { if (ev.key === "Enter") open(); });
        svg.appendChild(dot);
      });
    });
    f.appendChild(svg);
    f.insertAdjacentHTML("beforeend", `<details><summary>${t("table")}</summary><table><tr><td></td><td class="num">${t("c_count")}</td>`
      + `<td class="num">${t("c_median")}</td><td class="num">${t("c_range")}</td></tr>`
      + rows.map(([o, list]) => `<tr><td>${t("o_" + o)}</td><td class="num">${list.length}</td><td class="num">${num(median(list))}</td>`
        + `<td class="num">${num(Math.min(...list.map(v => v.amount)))}–${num(Math.max(...list.map(v => v.amount)))}</td></tr>`).join("") + "</table></details>");
  }
  // the long run of years the volumes cover; a document redated far outside it is listed, not plotted
  const main = years.reduce((runs, y) => {
    const run = runs[runs.length - 1];
    if (run && y - run[run.length - 1] <= 10) run.push(y); else runs.push([y]);
    return runs;
  }, []).sort((a, b) => b.length - a.length)[0];
  const span = Array.from({length: main[main.length - 1] - main[0] + 1}, (_, i) => main[0] + i);

  function panel(title, note) {
    const f = document.createElement("figure");
    f.className = "panel wide"; f.style.margin = 0;
    f.innerHTML = `<h2>${esc(title)}</h2><p class="note" style="margin-top:0">${esc(note)}</p>`;
    $("charts").appendChild(f);
    return f;
  }

  // one dot per link: the later charter's year against the year of the older charter it uses
  const REUSE = ["confirms", "copies", "quotes"];   // "cites" is the editor's own cross-reference
  function reach(docs) {
    const all = docs.flatMap(d => d.links.filter(l => l[1] === "out" && REUSE.includes(l[0])).map(l => {
      const o = l[2] && DOCS.find(x => x.id === l[2]);
      return {d, o, kind: l[0], sure: l[6] !== "doubtful", by: HR ? l[5] : l[4], old: o ? o.y : parseInt(l[3], 10)};
    }));
    const plotted = all.filter(x => x.old && span.includes(x.d.y));
    if (!plotted.length) return;
    const f = panel(t("c_reach"), t("c_reach_note", {n: plotted.length, off: all.length - plotted.length}));
    f.insertAdjacentHTML("beforeend", `<p class="note"><span class="dotkey"></span> ${t("c_reach_sure")} &nbsp; <span class="dotkey ring"></span> ${t("doubtful")}</p>`);
    const W = Math.max(320, $("charts").clientWidth - 40), H = 340, left = 40, bottom = 36;
    const svg = el("svg", {class: "chart", viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": t("c_reach")});
    const first = Math.floor(Math.min(...plotted.map(v => v.old)) / 50) * 50, last = span[span.length - 1];
    const x = v => left + (W - left - 8) * (v - span[0] + .5) / span.length;
    const y = v => 8 + (H - 8 - bottom) * (1 - (v - first) / (last - first));
    for (let v = first; v <= last; v += 50) svg.append(el("line", {class: "gridline", x1: left, x2: W, y1: y(v), y2: y(v)}),
      el("text", {x: left - 6, y: y(v) + 4, "text-anchor": "end"}, v));
    span.filter(v => v % 5 === 0).forEach(v => svg.appendChild(el("text", {x: x(v), y: H - 20, "text-anchor": "middle"}, v)));
    svg.appendChild(el("text", {x: (left + W) / 2, y: H - 3, "text-anchor": "middle"}, t("c_reach_x")));
    svg.appendChild(el("line", {class: "same-year", x1: x(span[0]), y1: y(span[0]), x2: x(last), y2: y(last)}));
    const used = new Map(), step = Math.min(7, (W - left) / span.length / 3);
    plotted.forEach(item => {
      const key = item.d.y + " " + item.old, n = used.get(key) || 0;   // dots on the same spot sit side by side
      used.set(key, n + 1);
      const dot = el("circle", {class: "dot" + (item.sure ? "" : " ring"), cy: y(item.old), r: 4, tabindex: 0,
        cx: x(item.d.y) + (n % 2 ? 1 : -1) * Math.ceil(n / 2) * step});
      const tip = ev => showTip(`<b>${t("number_short")} ${numberOf(item.d)}</b>, ${esc(dateLabel(item.d))}<br>${t("out_" + item.kind)}: `
        + (item.o ? `${t("number_short")} ${numberOf(item.o)}, ${esc(dateLabel(item.o))}` : esc([item.by, item.old].filter(Boolean).join(", "))), ev);
      dot.addEventListener("pointermove", tip);
      dot.addEventListener("focus", () => { const r = dot.getBoundingClientRect(); tip({clientX: r.left, clientY: r.top}); });
      ["pointerleave", "blur"].forEach(e => dot.addEventListener(e, hideTip));
      const open = () => location.href = charterLink(item.d);
      dot.addEventListener("click", open);
      dot.addEventListener("keydown", ev => { if (ev.key === "Enter") open(); });
      svg.appendChild(dot);
    });
    f.appendChild(svg);
    const ages = [[0, 0], [1, 9], [10, 49], [50, 99], [100, Infinity]].map(([a, b]) =>
      [b === 0 ? t("c_age_same") : b === Infinity ? t("c_age_over", {n: a}) : t("c_age_range", {a, b}),
        plotted.filter(v => v.d.y - v.old >= a && v.d.y - v.old <= b).length]);
    f.insertAdjacentHTML("beforeend", `<details><summary>${t("table")}</summary><table><tr><th>${t("c_age")}</th><th class="num">${t("c_count")}</th></tr>`
      + ages.map(([name, n]) => `<tr><td>${name}</td><td class="num">${n}</td></tr>`).join("") + "</table></details>");
  }

  // shaded table of two categories; a cell opens the charter list with both filters
  function grid(title, note, docs, rowKey, colKey, current) {
    const get = {issuer: d => d.issuer, action: d => d.action, year: d => d.y};
    const order = key => key === "year" ? span : tally(docs, get[key]).map(r => r[0]);
    const rows = order(rowKey), cols = order(colKey), name = (key, v) => key === "year" ? v : tv(v);
    const cells = new Map();
    docs.forEach(d => { const k = get[rowKey](d) + "|" + get[colKey](d); cells.set(k, (cells.get(k) || 0) + 1); });
    const inside = colKey === "year" ? docs.filter(d => span.includes(d.y)) : docs;
    const off = docs.length - inside.length;
    const f = panel(title, note + (off ? " " + t("c_grid_off", {n: off}) : ""));
    const peak = Math.max(1, ...rows.flatMap(r => cols.map(c => cells.get(r + "|" + c) || 0)));
    const total = (key, v) => inside.filter(d => get[key](d) === v).length;
    const link = (r, c) => "explorer.html#" + new URLSearchParams({...current(), [rowKey]: r, [colKey]: c});
    f.insertAdjacentHTML("beforeend", `<div class="scroll"><table class="heat"><tr><td></td>`
      + cols.map(c => `<th><span>${esc(name(colKey, c))}</span></th>`).join("") + `<th><span>${t("c_total")}</span></th></tr>`
      + rows.map(r => `<tr><th>${esc(name(rowKey, r))}</th>` + cols.map(c => {
        const n = cells.get(r + "|" + c);
        return n ? `<td style="--v:${Math.round(8 + 52 * Math.sqrt(n / peak))}%"><a href="${link(r, c)}" title="${esc(name(rowKey, r))} · ${esc(name(colKey, c))}: ${n}">${n}</a></td>` : "<td></td>";
      }).join("") + `<td class="sum">${total(rowKey, r)}</td></tr>`).join("")
      + `<tr><th>${t("c_total")}</th>` + cols.map(c => `<td class="sum">${total(colKey, c)}</td>`).join("")
      + `<td class="sum">${inside.length}</td></tr></table></div>`);
  }

  function tally(docs, get, name = tv) {
    const m = new Map();
    docs.forEach(d => [].concat(get(d)).forEach(v => m.set(v, (m.get(v) || 0) + 1)));
    // real categories by size, then the unknowns
    return [...m].sort((a, b) => OTHER.has(a[0]) - OTHER.has(b[0]) || b[1] - a[1]).map(([k, n]) => [k, n, name(k)]);
  }

  function render() {
    const docs = COUNTED.filter(filters.match);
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
    bars(t("c_form"), tally(docs, d => d.form), link("form"), t("c_form_note"));
    bars(t("c_tradition"), tally(docs, d => d.tradition), link("tradition"));
    bars(t("c_places"), tally(docs, d => d.place || [], id => pname(INDEX.places[id])).slice(0, 12), link("place"));
    bars(t("c_editions"), tally(docs, d => d.editions, k => k), link("edition"), t("c_editions_note"));
    const used = panel(t("c_used"), t("c_used_note"));
    used.insertAdjacentHTML("beforeend", `<ul class="lit-list">${INDEX.editionsUsed.map(([title, n]) =>
      `<li>${esc(title)}: <b>${count(n, "charter")}</b></li>`).join("")}</ul>`);
    prices(docs, "lp", t("c_price_note"));
    prices(docs, "mk", `${t("c_price_note")} ${t("c_price_mk_note")}`);
    reach(docs);
    grid(t("c_who"), t("c_grid_note"), docs, "issuer", "action", current);
    grid(t("c_who_year"), t("c_grid_note"), docs, "issuer", "year", current);
    grid(t("c_what_year"), t("c_grid_note"), docs, "action", "year", current);
  }
  let pending;
  addEventListener("resize", () => { clearTimeout(pending); pending = setTimeout(render, 200); });
  render();
})();
