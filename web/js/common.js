"use strict";
const $ = id => document.getElementById(id);
const NS = "http://www.w3.org/2000/svg";
const el = (name, attrs, text) => {
  const e = document.createElementNS(NS, name);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (text != null) e.textContent = text;
  return e;
};
const esc = t => String(t ?? "").replace(/[&<>"']/g,
  c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));

function showTip(html, ev) {
  const tip = $("tip");
  tip.innerHTML = html; tip.style.opacity = 1;
  tip.style.left = Math.max(8, Math.min(ev.clientX + 14, innerWidth - tip.offsetWidth - 8)) + "px";
  tip.style.top = Math.max(ev.clientY - tip.offsetHeight - 12, 8) + "px";
}
const hideTip = () => { $("tip").style.opacity = 0; };

const DOCS = INDEX.documents;
const COUNTED = DOCS.filter(d => !d.dup);   // for maps and charts: a double printing once
function dateLabel(d) {
  if (!d.y) return t("undated");
  if (!HR) return [d.d, d.m ? MONTHS[d.m - 1] : null, d.y].filter(Boolean).join(" ");
  if (!d.m) return `${d.y}.`;
  return d.d ? `${d.d}. ${MONTHS_OF[d.m - 1]} ${d.y}.` : `${MONTHS_HR[d.m - 1]} ${d.y}.`;
}
const pname = p => HR ? p.name_hr : p.name;
// the printed form of an unmapped place is part of the charter entry and stays as it is
const placeName = d => d.place ? pname(INDEX.places[d.place]) : (d.printed || t("no_place"));
const summary = d => (HR ? d.hr : d.en) || d.regest || t("no_summary");
const charterLink = d => `charter.html?id=${encodeURIComponent(d.id)}`;
const volumeOf = id => window["VOLUME_" + id.replace("-", "_")];
// numbers start again in every volume, so they are always shown with it: "VIII/163"
const roman = n => ["X", "IX", "V", "IV", "I"].reduce((out, r, i) => { const v = [10, 9, 5, 4, 1][i]; while (n >= v) { out += r; n -= v; } return out; }, "");
const volumeNo = d => roman(+d.vol.slice(4));
const numberOf = d => `${volumeNo(d)}/${d.n}`;

// ---- places of a charter: where written, or named in its summary ----------
// layer: "written" | "property" | "origin" | "mentioned" (either role)
const mentionsOf = (d, layer) => d.mentions.filter(m => layer === "mentioned" || m[1] === layer);
const placesOf = (d, layer) => layer === "written" ? (d.place ? [d.place] : [])
  : [...new Set(mentionsOf(d, layer).map(m => m[2]).filter(Boolean))];
function byPlace(docs, layer) {
  const groups = new Map();
  docs.forEach(d => placesOf(d, layer).forEach(id => groups.set(id, [...(groups.get(id) || []), d])));
  return [...groups].sort((a, b) => b[1].length - a[1].length);
}

// ---- filters shared by the pages ---------------------------------------
function buildFilters(host, kinds, onChange, initial, docs = DOCS) {
  const state = {};
  kinds.forEach(kind => {
    const counts = new Map();
    docs.forEach(d => counts.set(d[kind], (counts.get(d[kind]) || 0) + 1));
    const label = document.createElement("label");
    label.innerHTML = `${t("f_" + kind)} <select><option value="">${t("all")}</option>`
      + [...counts].sort((a, b) => b[1] - a[1])
        .map(([v, n]) => `<option value="${esc(v)}">${esc(tv(v))} (${n})</option>`).join("") + "</select>";
    const select = label.querySelector("select");
    select.value = state[kind] = (initial && initial.get(kind)) || "";
    select.onchange = () => { state[kind] = select.value; onChange(); };
    host.appendChild(label);
  });
  return {state, match: d => kinds.every(k => !state[k] || d[k] === state[k])};
}

// ---- base map: equirectangular, one projection for every frame -----------
// WORLD and the image extents are repeated in web/fetch_geo.py and fetch_terrain.py.
const WORLD = [-1.5, 39.0, 24.5, 49.5];
const FRAMES = {core: [13.0, 42.0, 21.2, 47.9], europe: WORLD};
const RELIEF = {europe: WORLD, core: [12.0, 41.5, 22.5, 48.0]};
const KX = Math.cos(44.5 * Math.PI / 180), UNIT = 100;  // 100 units per degree of latitude
const px = lon => (lon - WORLD[0]) * KX * UNIT;
const py = lat => (WORLD[3] - lat) * UNIT;
const box = f => ({x: px(f[0]), y: py(f[3]), w: px(f[2]) - px(f[0]), h: py(f[1]) - py(f[3])});

function drawBase(svg) {
  const layer = el("g", {});
  const relief = el("g", {class: "relief"});
  for (const [name, extent] of Object.entries(RELIEF)) {
    const b = box(extent);
    relief.appendChild(el("image", {href: `img/terrain_${name}.png`, x: b.x, y: b.y,
      width: b.w, height: b.h, preserveAspectRatio: "none"}));
  }
  layer.appendChild(relief);
  const path = lines => lines.map(l => "M" + l.map(p => px(p[0]).toFixed(1) + " " + py(p[1]).toFixed(1)).join("L")).join("");
  const borders = el("path", {class: "border", d: path(GEO.borders)});
  layer.append(el("path", {class: "river", d: path(GEO.rivers)}),
               el("path", {class: "coast", d: path(GEO.coast)}), borders);
  svg.appendChild(layer);
  return {relief, borders};
}
