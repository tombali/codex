"use strict";
(function () {
  const id = new URLSearchParams(location.search).get("id");
  const at = Math.max(0, DOCS.findIndex(d => d.id === id));
  const d = DOCS[at], v = volumeOf(d.vol)[d.id], volume = INDEX.volumes[d.vol];
  document.title = `${t("number_short")} ${d.n}, ${dateLabel(d)} - Codex diplomaticus`;
  [["prev", DOCS[at - 1]], ["next", DOCS[at + 1]]].forEach(([button, other]) => {
    if (other) $(button).href = charterLink(other); else $(button).hidden = true;
  });

  const REASONS = {readings_disagree: "r_readings", one_reading_disagrees: "r_one", foreign_letters: "r_foreign"};
  // positions in the flags are word numbers within the field
  function words(text, field) {
    const flags = v.flags[field] || {};
    const walked = field === "text" && v.walk;
    return text.trim().split(/\s+/).map((w, i) => {
      const at = walked ? ` data-w="${i}"` : "";
      return flags[i] ? `<span class="w-${flags[i][0]}" tabindex="0" data-f="${field}" data-i="${i}"${at}>${esc(w)}</span>`
        : walked ? `<span${at}>${esc(w)}</span>` : esc(w);
    }).join(" ");
  }
  const DOUBTS = [
    [/^parser:no_text/, "d_no_text"], [/^parser:no_regest/, "d_no_regest"], [/^parser:no_source_note/, "d_no_source"],
    [/^parser:no_date_line/, "d_no_date"], [/^cyrillic/, "d_cyrillic"], [/^year_differs_from_summarium:(\d+)/, "d_year"],
    [/^possible_second/, "d_second"], [/^number_(\d+)_missing/, "d_missing"],
  ];
  const doubt = r => {
    const hit = DOUBTS.find(x => x[0].test(r));
    return hit ? t(hit[1], {n: r.match(hit[0])[1]}) : r;
  };

  const original = d.regest ? words(d.regest, "regest_hr") : t("none_recognised");
  const summaryHtml = HR || !d.en ? `<p>${original}</p>`
    : `<p>${esc(d.en)}</p><p class="note">${t("machine")}${d.enDoubt ? ` ${t("translation_doubt")} ${esc(d.enDoubt)}.` : ""}</p>`
      + `<details><summary>${t("show_original")}</summary><p lang="hr">${original}</p></details>`;
  $("main").innerHTML = `<h2 style="font-size:20px">${t("col_no")} ${d.n} &middot; ${esc(dateLabel(d))} &middot; ${esc(placeName(d))}</h2>`
    + `<p class="note">${t("as_printed")} ${esc(d.date || t("not_recognised"))}</p>`
    + (d.doubts.length ? `<p class="local">${t("open_doubts")} ${d.doubts.map(r => esc(doubt(r))).join("; ")}.</p>` : "")
    + `<h2>${t("summary_title")}</h2>${summaryHtml}`
    + (v.walk ? `<h2>${t("walk_title")}</h2><p class="note" style="margin:0 0 6px">${t("walk_note")}</p><div class="walk"><svg id="walk" role="img" aria-label="${t("walk_label")}"></svg><ol id="steps"></ol></div>` : "")
    + `<h2>${t("text_title")}</h2><div class="filters"><label><input type="checkbox" id="hi" checked> <span class="key" style="background:var(--hi)"></span> ${t("doubtful_words")}</label>`
    + `<label><input type="checkbox" id="lo"> <span class="key" style="background:var(--lo)"></span> ${t("less_doubtful")}</label></div>`
    + `<p class="latin">${v.text ? words(v.text, "text") : t("no_text")}</p>`
    + `<p class="note">${t("ocr_note")}</p>`
    + `<h2>${t("sources_title")}</h2><p>${v.note ? words(v.note, "source_note") : t("none_recognised")}</p>`
    + (v.foot ? `<h2>${t("footnotes")}</h2><p class="note">${esc(v.foot)}</p>` : "");

  const main = $("main");
  main.classList.add("show-hi");
  $("hi").onchange = ev => main.classList.toggle("show-hi", ev.target.checked);
  $("lo").onchange = ev => main.classList.toggle("show-lo", ev.target.checked);
  main.querySelectorAll("[data-f]").forEach(span => {
    const [, raw, general, latin, reason] = v.flags[span.dataset.f][span.dataset.i];
    const tip = ev => showTip(
      esc(reason.startsWith("corrected_by_rule") ? t("r_rule", {raw}) : REASONS[reason] ? t(REASONS[reason]) : reason)
      + (general ? `<br>${t("second_reading")} ${esc(general)}` : "") + (latin ? `<br>${t("latin_model")} ${esc(latin)}` : ""), ev);
    span.addEventListener("pointermove", tip);
    span.addEventListener("focus", () => { const r = span.getBoundingClientRect(); tip({clientX: r.left, clientY: r.top}); });
    span.addEventListener("pointerleave", hideTip);
    span.addEventListener("blur", hideTip);
  });

  if (v.walk) drawWalk(v.walk);
  function drawWalk(steps) {
    const MOVE = {N: [0, -1], E: [1, 0], S: [0, 1], W: [-1, 0], NW: [-.7071, -.7071]}, unit = 70;
    const points = [[0, 0]];
    steps.slice(1, -1).forEach(s => {
      const [x, y] = points[points.length - 1], m = MOVE[s.heading];
      points.push([x + m[0] * s.length * unit, y + m[1] * s.length * unit]);
    });
    const xs = points.map(q => q[0]), ys = points.map(q => q[1]), pad = 45;
    const x0 = Math.min(...xs) - pad, y0 = Math.min(...ys) - pad;
    const width = Math.max(...xs) - x0 + pad, height = Math.max(...ys) - y0 + pad;
    const svg = $("walk");
    svg.setAttribute("viewBox", `${x0} ${y0} ${width} ${height}`);
    steps.forEach((s, i) => {                      // leg i leads to the landmark of step i
      if (!i) return;
      const a = points[i - 1], b = points[i] || points[0];
      svg.appendChild(el("line", {class: "leg" + (s.stated ? "" : " assumed"), x1: a[0], y1: a[1], x2: b[0], y2: b[1], "data-s": i}));
    });
    svg.append(el("text", {class: "north", x: x0 + width - 20, y: y0 + 18, "text-anchor": "middle"}, t("north")));
    const light = (i, on) => {
      const s = steps[i];
      for (let w = s.from; w <= s.to; w++) main.querySelector(`[data-w="${w}"]`).classList.toggle("lit", on);
      document.querySelectorAll(`[data-s="${i}"]`).forEach(n => n.classList.toggle("on", on));
    };
    const bind = (node, i) => {
      ["pointerenter", "focus"].forEach(e => node.addEventListener(e, () => light(i, true)));
      ["pointerleave", "blur"].forEach(e => node.addEventListener(e, () => light(i, false)));
    };
    points.forEach((q, i) => {
      const g = el("g", {class: "stop", "data-s": i, tabindex: 0});
      g.append(el("circle", {cx: q[0], cy: q[1], r: 13}), el("text", {x: q[0], y: q[1] + 4, "text-anchor": "middle"}, i + 1));
      bind(g, i);
      svg.appendChild(g);
    });
    steps.forEach((s, i) => {
      const li = document.createElement("li");
      li.dataset.s = i;
      li.tabIndex = 0;
      const note = HR ? s.note_hr : s.note;
      li.innerHTML = `${esc(HR ? s.hr : s.en)} <i lang="la">(${esc(s.latin)})</i>${note ? `<br><span class="note">${esc(note)}</span>` : ""}`;
      bind(li, i);
      $("steps").appendChild(li);
    });
  }

  const p = d.place && INDEX.places[d.place];
  const rule = key => `${t(key)} ${t("by_rule")}`;
  const facts = [
    [t("cite"), t("citation", {n: d.n, p: d.page})],
    [rule("f_issuer"), tv(d.issuer)], [rule("f_action"), tv(d.action)],
    [rule("f_tradition"), tv(d.tradition)], [rule("f_archive"), tv(d.archive)],
    [t("also_in"), d.editions.join(", ") || t("none_recognised")],
  ];
  if (d.mentions.length) facts.push([t("mentions"), d.mentions.map(m =>
    `${m[0]} (${t("role_" + m[1])}: ${m[2] ? pname(INDEX.places[m[2]]) : t("not_identified")}${m[3] === "doubtful" ? ", " + t("doubtful") : ""})`).join("; ")]);
  if (d.dl) facts.push([t("hna"), t("dl", {n: d.dl})]);
  const named = [...new Set(d.mentions.map(m => m[2]).filter(Boolean))];
  const dots = [...new Set([d.place, ...named].filter(Boolean))].map(key => INDEX.places[key]);
  const mini = dots.length ? `<svg id="mini" class="mini" role="img" aria-label="${t("locator")}"></svg><p class="note">${t("mini_note")}</p>` : "";
  $("aside").innerHTML = (p ? `<h2>${t("place_of_issue")}: ${esc(pname(p))}</h2>`
    : `<h2>${t("place_of_issue")}</h2><p class="note">${esc(d.printed || t("none_given"))}. ${t("not_mapped")}</p>`) + mini
    + "<dl>" + facts.map(([k, val]) => `<dt>${esc(k)}</dt><dd>${esc(val)}</dd>`).join("") + "</dl>"
    + `<p class="note"><a href="${esc(volume.url)}" target="_blank" rel="noopener">${t("scan")}</a>${t("scan_page", {n: d.pdf})}<br>${t("rights")}. &copy; Hrvatska akademija znanosti i umjetnosti, DiZbi.HAZU.</p>`;
  if (dots.length) {
    const svg = $("mini"), r = svg.getBoundingClientRect();
    // fit all dots, at least about 4 degrees of latitude
    const xs = dots.map(q => px(q.lon)), ys = dots.map(q => py(q.lat));
    const mid = a => (Math.min(...a) + Math.max(...a)) / 2, span = a => Math.max(...a) - Math.min(...a);
    const h = Math.max(400, span(ys) * 1.3, span(xs) * 1.3 * r.height / r.width), w = h * r.width / r.height;
    svg.setAttribute("viewBox", `${mid(xs) - w / 2} ${mid(ys) - h / 2} ${w} ${h}`);
    drawBase(svg).borders.style.display = "none";
    named.map(key => INDEX.places[key]).forEach(q => svg.appendChild(el("circle",
      {class: "mention", cx: px(q.lon), cy: py(q.lat), r: 8 * h / r.height})));
    if (p) svg.appendChild(el("circle", {class: "mark sel", cx: px(p.lon), cy: py(p.lat), r: 5 * h / r.height}));
  }
})();
