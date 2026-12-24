"use strict";
(function () {
  drawBase($("base")).borders.style.display = "none";   // drawn once, reused by every panel
  let frame = "core";
  // equal periods over each run of years held; a short remainder joins the last one.
  // A redated document far from the rest (1413) gets its own panel, not a century of empty ones.
  const runs = [];
  [...new Set(COUNTED.map(d => d.y).filter(Boolean))].sort((a, b) => a - b).forEach(y => {
    const run = runs[runs.length - 1];
    if (run && y - run[1] <= 10) run[1] = y; else runs.push([y, y]);
  });
  const years = runs.flatMap(([first, last]) => {
    const step = last - first > 24 ? 10 : 5, out = [];
    for (let a = first; a <= last; a += step) out.push([a, a + step - 1]);
    if (out.length > 1 && last - out[out.length - 1][0] < step / 2) out.pop();
    out[out.length - 1][1] = last;
    return out;
  });

  function panels(split) {
    if (split === "period") return years.map(([a, b]) => [a === b ? `${a}` : `${a}–${b}`, COUNTED.filter(d => d.y >= a && d.y <= b)]);
    const groups = new Map();
    COUNTED.forEach(d => groups.set(d.issuer, [...(groups.get(d.issuer) || []), d]));
    return [...groups].sort((a, b) => (a[0] === "unclassified") - (b[0] === "unclassified") || b[1].length - a[1].length);
  }

  function render() {
    const layer = $("layer").value;
    const list = panels($("split").value).map(([title, docs]) => ({title, docs, groups: byPlace(docs, layer)}));
    const largest = Math.max(1, ...list.flatMap(p => p.groups.map(g => g[1].length)));
    $("explain").textContent = t(layer === "written" ? "cmp_written" : "cmp_mentioned");
    const host = $("panels");
    host.replaceChildren();
    const drawings = [];
    list.forEach(({title, docs, groups}) => {
      const mapped = docs.filter(d => placesOf(d, layer).length).length;
      const f = FRAMES[frame], b = box(f);
      const outside = groups.filter(([id]) => {
        const p = INDEX.places[id];
        return p.lon < f[0] || p.lon > f[2] || p.lat < f[1] || p.lat > f[3];
      }).length;
      const figure = document.createElement("figure");
      figure.className = "panel";
      figure.style.margin = 0;
      const heading = $("split").value === "issuer" ? tv(title) : title;
      figure.innerHTML = `<h2>${esc(heading)}</h2><p class="note" style="margin:0 0 6px">${t("cmp_counts", {all: docs.length, mapped, off: docs.length - mapped})}`
        + (outside ? " · " + t("cmp_outside", {n: outside}) : "") + "</p>";
      const svg = el("svg", {class: "small-map", viewBox: `${b.x} ${b.y} ${b.w} ${b.h}`, role: "img", "aria-label": heading});
      svg.appendChild(el("use", {href: "#base"}));
      figure.appendChild(svg);
      figure.insertAdjacentHTML("beforeend", `<details><summary>${t("table")}</summary><table>`
        + groups.map(([id, g]) => `<tr><td>${esc(pname(INDEX.places[id]))}</td><td class="num">${g.length}</td></tr>`).join("") + "</table></details>");
      host.appendChild(figure);
      drawings.push({svg, groups, b});
    });
    // sizes are measured only now that every panel is in the grid
    drawings.forEach(({svg, groups, b}) => {
      const u = b.w / (svg.getBoundingClientRect().width || 1), names = [], placed = [];
      groups.forEach(([id, g], i) => {
        const p = INDEX.places[id];
        const c = el("circle", {class: "mark" + (p.precision === "area" ? " area" : ""), cx: px(p.lon), cy: py(p.lat),
          r: (2 + 11 * Math.sqrt(g.length / largest)) * u});
        c.addEventListener("pointermove", ev => showTip(`<b>${esc(pname(p))}</b><br>${count(g.length, "charter")}`, ev));
        c.addEventListener("pointerleave", hideTip);
        svg.appendChild(c);
        // name the largest places, skipping any name that would run into another
        const x = px(p.lon) + 7 * u, y = py(p.lat) - 5 * u, width = pname(p).length * 6 * u;
        if (names.length < 3 && !placed.some(q => x < q.x + q.w && x + width > q.x && Math.abs(y - q.y) < 12 * u)) {
          placed.push({x, y, w: width});
          names.push(el("text", {class: "label", x, y, "font-size": 11 * u, "stroke-width": 3 * u}, pname(p)));
        }
      });
      svg.append(...names);
    });
  }
  $("split").onchange = render;
  $("layer").onchange = render;
  ["core", "europe"].forEach(name => $("f-" + name).onclick = () => {
    frame = name;
    $("f-core").setAttribute("aria-pressed", name === "core");
    $("f-europe").setAttribute("aria-pressed", name === "europe");
    render();
  });
  let pending;
  addEventListener("resize", () => { clearTimeout(pending); pending = setTimeout(render, 200); });
  render();
})();
