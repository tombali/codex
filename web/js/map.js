// Pan/zoom, scale and year slider follow populus-early-modern-croatia/web/js/map.js
"use strict";
(function () {
  const svg = $("map");
  const base = drawBase(svg);                     // drawn once
  const markLayer = el("g", {});
  svg.append(markLayer);

  const years = [...new Set(DOCS.map(d => d.y).filter(Boolean))].sort((a, b) => a - b);
  const filters = buildFilters($("filters"), ["issuer", "action"], render);
  let year = null, layer = "written", selected = null, frame = "core", home, view, timer = null;

  // ---- view box -----------------------------------------------------------
  function fit(f) {
    const b = box(FRAMES[f]), r = svg.getBoundingClientRect();
    const aspect = (r.height || 1) / (r.width || 1);
    let {w, h} = b;
    if (h / w < aspect) h = w * aspect; else w = h / aspect;
    // never show anything beyond the area the base map covers
    const all = box(WORLD), s = Math.min(1, all.w / w, all.h / h);
    w *= s; h *= s;
    const inside = (v, lo, hi) => Math.min(Math.max(v, lo), hi);
    return {x: inside(b.x + b.w / 2 - w / 2, all.x, all.x + all.w - w),
            y: inside(b.y + b.h / 2 - h / 2, all.y, all.y + all.h - h), w, h};
  }
  function apply() {
    svg.setAttribute("viewBox", `${view.x} ${view.y} ${view.w} ${view.h}`);
    drawMarks(); drawScale();
  }
  function drawScale() {
    const kmPerPixel = unit() * 111.32 / UNIT, raw = 90 * kmPerPixel, mag = 10 ** Math.floor(Math.log10(raw));
    const km = [5, 2, 1].map(m => m * mag).find(v => v <= raw);
    $("scale").style.width = km / kmPerPixel + "px";
    $("scale").textContent = km + " km";
  }
  function setFrame(f) {
    frame = f; home = fit(f); view = {...home};
    $("f-core").setAttribute("aria-pressed", f === "core");
    $("f-europe").setAttribute("aria-pressed", f === "europe");
    apply(); side();
  }
  const unit = () => view.w / (svg.getBoundingClientRect().width || 1);   // map units per screen pixel
  function zoom(factor, cx = .5, cy = .5) {
    const w = Math.min(Math.max(view.w / factor, home.w / 40), home.w);
    const h = w * view.h / view.w;
    view = {x: view.x + cx * (view.w - w), y: view.y + cy * (view.h - h), w, h};
    apply();
  }
  svg.addEventListener("wheel", ev => {
    ev.preventDefault();
    const r = svg.getBoundingClientRect();
    zoom(ev.deltaY < 0 ? 1.18 : 1 / 1.18, (ev.clientX - r.left) / r.width, (ev.clientY - r.top) / r.height);
  }, {passive: false});
  let drag = null;
  svg.addEventListener("pointerdown", ev => {
    if (ev.button !== 0 || ev.target.classList.contains("mark")) return;
    drag = {x: ev.clientX, y: ev.clientY, view: {...view}};
    svg.setPointerCapture(ev.pointerId);
  });
  svg.addEventListener("pointermove", ev => {
    if (!drag) return;
    view.x = drag.view.x - (ev.clientX - drag.x) * unit();
    view.y = drag.view.y - (ev.clientY - drag.y) * unit();
    svg.setAttribute("viewBox", `${view.x} ${view.y} ${view.w} ${view.h}`);
  });
  svg.addEventListener("pointerup", () => { if (drag) { drag = null; apply(); } });
  $("z-in").onclick = () => zoom(1.4);
  $("z-out").onclick = () => zoom(1 / 1.4);
  $("z-reset").onclick = () => setFrame(frame);
  $("f-core").onclick = () => setFrame("core");
  $("f-europe").onclick = () => setFrame("europe");
  addEventListener("resize", () => setFrame(frame));

  // ---- markers --------------------------------------------------------------
  const shown = () => DOCS.filter(d => filters.match(d) && (year === null || d.y === year));
  // fixed scale across years, so circles can be compared while playing
  let largest;
  const radius = n => 3 + 17 * Math.sqrt(n / largest);
  function setLayer(value) {
    layer = value; selected = null;
    largest = Math.max(1, ...byPlace(DOCS, layer).map(g => g[1].length));
    $("explain").textContent = t(layer === "written" ? "explain_written" : "explain_mentioned");
  }

  function drawMarks() {
    markLayer.replaceChildren();
    const u = unit(), labels = $("t-labels").checked, placed = [], names = [];
    byPlace(shown(), layer).forEach(([id, docs]) => {
      const p = INDEX.places[id], x = px(p.lon), y = py(p.lat), r = radius(docs.length) * u;
      const c = el("circle", {class: "mark" + (id === selected ? " sel" : "") + (p.precision === "area" ? " area" : ""), cx: x, cy: y, r,
        tabindex: 0, role: "button", "aria-label": `${pname(p)}: ${count(docs.length, "charter")}`});
      c.addEventListener("pointermove", ev => showTip(`<b>${esc(pname(p))}</b><br>${count(docs.length, "charter")}`, ev));
      c.addEventListener("pointerleave", hideTip);
      const pick = () => { selected = id; drawMarks(); side(); };
      c.addEventListener("click", pick);
      c.addEventListener("keydown", ev => { if (ev.key === "Enter") pick(); });
      markLayer.appendChild(c);
      // label the larger places first; skip a name that would overlap another
      const size = 12 * u, left = x + r + 2 * u, width = pname(p).length * size * .55;
      const hit = placed.some(q => left < q.x + q.w && left + width > q.x && Math.abs(y - q.y) < size);
      if (labels && !hit) {
        placed.push({x: left, y, w: width});
        names.push(el("text", {class: "label", x: left, y: y + size * .35,
          "font-size": size, "stroke-width": 3 * u}, pname(p)));
      }
    });
    markLayer.append(...names);                   // names above every circle
  }
  // ---- side panel -------------------------------------------------------------
  function list(docs) {
    return `<ul class="charters">` + docs.map(d => {
      const named = layer === "written" ? "" : mentionsOf(d, layer).map(m => m[0] + (m[3] === "doubtful" ? " (?)" : "")).join(", ");
      return `<li><a href="${charterLink(d)}"><b>${esc(dateLabel(d))}</b> &middot; ${t("number_short")} ${numberOf(d)}</a><br>${esc(summary(d))}`
        + (named ? `<br><span class="note">${t("named")} ${esc(named)}</span>` : "") + "</li>";
    }).join("") + "</ul>";
  }
  function side() {
    const docs = shown(), host = $("side"), groups = byPlace(docs, layer);
    if (selected) {
      const p = INDEX.places[selected], here = (groups.find(g => g[0] === selected) || [null, []])[1];
      host.innerHTML = `<button id="back">&larr; ${t("all_places")}</button><h2 style="margin-top:10px">${esc(pname(p))}</h2>`
        + `<p class="note">${count(here.length, "charter")} ${t(layer === "written" ? "written_here" : "naming_here")}.</p>` + list(here);
      $("back").onclick = () => { selected = null; drawMarks(); side(); };
      return;
    }
    const f = FRAMES[frame];
    const outside = new Set(groups.filter(([id]) => {
      const p = INDEX.places[id];
      return p.lon < f[0] || p.lon > f[2] || p.lat < f[1] || p.lat > f[3];
    }).flatMap(g => g[1])).size;
    const away = outside ? " " + t("outside", {n: outside}) : "";
    let head, rest;
    if (layer === "written") {
      const off = docs.filter(d => !d.place);
      head = `<h2>${count(docs.length, "charter")}</h2><p class="note">${t("written_summary", {mapped: docs.length - off.length, off: off.length})}${away}</p>`;
      rest = `<details><summary>${t("not_on_map", {n: off.length})}</summary>${list(off)}</details>`;
    } else {
      const naming = docs.filter(d => mentionsOf(d, layer).length);
      const mapped = naming.filter(d => placesOf(d, layer).length).length;
      const unknown = naming.flatMap(d => mentionsOf(d, layer).filter(m => !m[2]).map(m => [m[0], d]));
      head = `<h2>${t("naming_title", {n: naming.length})}</h2><p class="note">${t("naming_summary", {all: docs.length, mapped, unknown: unknown.length})}${away}</p>`;
      rest = `<details><summary>${t("unidentified", {n: unknown.length})}</summary><ul class="charters">`
        + unknown.map(([name, d]) => `<li><a href="${charterLink(d)}">${t("number_short")} ${numberOf(d)}</a>: ${esc(name)}</li>`).join("") + "</ul></details>";
    }
    host.innerHTML = head + `<table><tr><th>${t("place")}</th><th class="num">${t("charters")}</th></tr>`
      + groups.map(([id, g]) => `<tr><td><a href="#" data-id="${id}">${esc(pname(INDEX.places[id]))}</a></td><td class="num">${g.length}</td></tr>`).join("")
      + "</table>" + rest;
    host.querySelectorAll("a[data-id]").forEach(a => a.onclick = ev => {
      ev.preventDefault(); selected = a.dataset.id; drawMarks(); side();
    });
  }
  function render() { drawMarks(); side(); }

  // ---- year slider: position 0 = all years -------------------------------------
  const slider = $("year");
  slider.min = 0; slider.max = years.length; slider.value = 0;
  function setYear(i) {
    slider.value = i; year = i ? years[i - 1] : null;
    $("year-out").textContent = year ?? t("all_years");
    render();
  }
  slider.oninput = () => setYear(+slider.value);
  function stop() { clearInterval(timer); timer = null; $("play").textContent = t("play"); }
  $("play").onclick = () => {
    if (timer) return stop();
    $("play").textContent = t("pause");
    let i = +slider.value % years.length;
    setYear(++i);
    timer = setInterval(() => { if (i >= years.length) return stop(); setYear(++i); }, 900);
  };

  $("t-relief").onchange = ev => base.relief.style.display = ev.target.checked ? "" : "none";
  $("t-borders").onchange = ev => base.borders.style.display = ev.target.checked ? "" : "none";
  base.borders.style.display = "none";
  $("t-labels").onchange = drawMarks;

  $("layer").onchange = ev => { setLayer(ev.target.value); render(); };
  $("year-out").textContent = t("all_years");
  setLayer($("layer").value);
  setFrame("core");
})();
