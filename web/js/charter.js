"use strict";
(function () {
  const id = new URLSearchParams(location.search).get("id");
  const at = Math.max(0, DOCS.findIndex(d => d.id === id));
  const d = DOCS[at], v = volumeOf(d.vol)[d.id], volume = INDEX.volumes[d.vol];
  document.title = `${t("number_short")} ${numberOf(d)}, ${dateLabel(d)} - Codex diplomaticus`;
  [["prev", DOCS[at - 1]], ["next", DOCS[at + 1]]].forEach(([button, other]) => {
    if (other) $(button).href = charterLink(other); else $(button).hidden = true;
  });

  const REASONS = {readings_disagree: "r_readings", one_reading_disagrees: "r_one", foreign_letters: "r_foreign"};
  // positions in the flags are word numbers within the field; `walked` numbers the words for the boundary walk
  function words(text, field, walked, from = 0, to = Infinity) {
    const flags = v.flags[field] || {};
    return text.trim().split(/\s+/).map((w, i) => {
      if (i < from || i > to) return null;
      const at = walked ? ` data-w="${i}"` : "";
      return flags[i] ? `<span class="w-${flags[i][0]}" tabindex="0" data-f="${field}" data-i="${i}"${at}>${esc(w)}</span>`
        : walked ? `<span${at}>${esc(w)}</span>` : esc(w);
    }).filter(w => w !== null).join(" ");
  }
  const DOUBTS = [
    [/^parser:no_text/, "d_no_text"], [/^parser:no_regest/, "d_no_regest"], [/^parser:no_source_note/, "d_no_source"],
    [/^parser:page_missing/, "d_page_missing"], [/^parser:no_date_line/, "d_no_date"], [/^cyrillic/, "d_cyrillic"], [/^year_differs_from_summarium:(\d+)/, "d_year"],
    [/^date_doubtful/, "d_date_doubt"], [/^date_differs/, "d_date_differs"], [/^possible_second/, "d_second"], [/^scan_page_cut_off/, "d_cut"], [/^number_(\d+)_missing/, "d_missing"], [/^place_doubtful/, "d_place"],
  ];
  const doubt = r => {
    const hit = DOUBTS.find(x => x[0].test(r));
    return hit ? t(hit[1], {n: r.match(hit[0])[1]}) : r;
  };

  const sentence = s => `${esc(s.replace(/\.$/, ""))}.`;                    // recorded notes end with a full stop or without
  const lost = !v.text && d.doubts.includes("parser:page_missing");     // its pages are missing from the scan (XVIII/74-76)
  const unprinted = !v.text && !lost && !d.doubts.includes("parser:no_text");   // checked: the edition has only a summary
  const original = d.regest ? words(d.regest, "regest_hr") : t("none_recognised");
  const text = HR ? d.hr : d.en, query = ((HR ? d.hrDoubt : d.enDoubt) || "").replace(/\.$/, "");
  const summaryHtml = !text ? `<p>${original}</p>`
    : `<p>${esc(text)}</p><p class="note">${t(d.sumNew ? "sum_edition" : lost ? "machine_list" : unprinted ? "machine_regest" : "machine")}${query ? ` ${t("translation_doubt")} ${esc(query)}.` : ""}</p>`
      + `<details><summary>${t("show_original")}</summary><p lang="hr">${original}</p></details>`;
  const p = d.place && INDEX.places[d.place];
  const rule = key => `${t(key)} ${t("by_rule")}`;
  const how = (key, by) => by === "rule" ? rule(key) : by === "machine" ? `${t(key)} ${t("by_machine")}` : t(key);
  const facts = [
    [t("cite"), t("citation", {v: volumeNo(d), n: d.n, p: d.page})],
    [t("place_of_issue"), p ? pname(p) : `${d.printed || t("none_given")}. ${t("not_mapped")}`],
    [how("f_issuer", d.issuerBy), tv(d.issuer)], [how("f_action", d.actionBy), tv(d.action)],
    [how("f_form", d.formBy), tv(d.form)],
    [rule("f_tradition"), tv(d.tradition)], [rule("f_archive"), tv(d.archive)],
    [t("also_in"), d.editions.join(", ") || t("none_recognised")],
  ];
  if (d.dl) facts.push([t("hna"), t("dl", {n: d.dl})]);
  const named = [...new Set(d.mentions.map(m => m[2]).filter(Boolean))];
  const dots = [...new Set([d.place, ...named].filter(Boolean))].map(key => INDEX.places[key]);
  const toggles = `<div class="filters"><label><input type="checkbox" class="hi" checked> <span class="key" style="background:var(--hi)"></span> ${t("doubtful_words")}</label>`
    + `<label><input type="checkbox" class="lo"> <span class="key" style="background:var(--lo)"></span> ${t("less_doubtful")}</label></div>`;

  const literature = v.lit ? `<h2>${t("literature")}</h2><ul class="lit-list">` + v.lit.map(([citation, url, pages, en, hr]) =>
    `<li>${url ? `<a href="${esc(url)}" target="_blank" rel="noopener">${esc(citation)}</a>` : esc(citation)}${pages ? ", " + esc(pages) : ""}.`
    + ` <span class="note">${t("used_for")} ${sentence(HR ? hr : en)}</span></li>`).join("") + "</ul>" : "";
  // every edition used for this charter; those the editor lists are named but not consulted by us
  const cdc = t("citation", {v: volumeNo(d), n: d.n, p: d.page});
  const from = v.newer && `${esc(v.newer[0])}, ${esc(HR ? v.newer[3] : v.newer[2])}`;
  const used = `<h2>${t("editions_title")}</h2><ul class="lit-list">`
    + (v.newer ? `<li>${from}. <span class="note">${t("ed_text")}</span></li><li>${esc(cdc)}. <span class="note">${t("ed_replaced")}</span></li>`
      : `<li>${esc(cdc)}. <span class="note">${t(lost ? "ed_page_missing" : unprinted ? "ed_no_text" : "ed_all")}</span></li>`) + "</ul>";
  const FORMS = {Eredeti: "img_original", "Átírás": "img_copy"};
  const images = v.images ? `<h2>${t("images_title")}</h2><ul class="lit-list">` + v.images.map(([url, dl, date, form, match]) =>
    `<li><a href="${esc(url)}" target="_blank" rel="noopener">${/^D/.test(dl) ? "" : "DL "}${esc(dl)}, ${esc(date)}</a>${FORMS[form] ? ", " + t(FORMS[form]) : ""}`
    + ` <span class="note">${t("img_" + (match === "checked" ? "charter" : match))}</span></li>`).join("")
    + `</ul><p class="note">${t("images_note")}</p>` : "";
  const priced = d.prices.length ? `<h2>${t("price_title")}</h2><ul class="lit-list">` + d.prices.map(([kind, object, amount, unit, area, certainty, en, hr]) =>
    `<li>${t("pk_" + kind)}, ${t("o_" + object)}: <b>${count(amount, unit)}</b>${area ? ", " + count(area, "gonjaj") : ""}`
    + `${certainty === "doubtful" ? ` (${t("doubtful")})` : ""}${en ? ` <span class="note">${sentence(HR ? hr : en)}</span>` : ""}</li>`).join("")
    + `</ul><p class="note">${t("price_note")}</p>` : "";
  const day = s => { const [y, m, dd] = (s || "").split("-").map(Number); return y ? dateLabel({y, m, d: dd}) : ""; };
  const related = d.links.length ? `<h2>${t("related")}</h2><ul class="lit-list">` + d.links.map(([kind, dir, other, cited, byEn, byHr, certainty, en, hr]) => {
    const o = other && DOCS.find(x => x.id === other);
    const what = o ? `<a href="${charterLink(o)}">${t("number_short")} ${numberOf(o)}</a>, ${esc(dateLabel(o))}`
      : `${esc([(HR ? byHr : byEn) || "", day(cited)].filter(Boolean).join(", "))} <span class="note">(${t("outside")})</span>`;
    return `<li>${t(dir + "_" + kind)}: ${what}${certainty === "doubtful" ? ` (${t("doubtful")})` : ""}`
      + `${en ? ` <span class="note">${sentence(HR ? hr : en)}</span>` : ""}</li>`;
  }).join("") + `</ul><p class="note">${t("links_note")}</p>` : "";
  // the whole chain this charter belongs to, oldest first. A charter outside these volumes is a leaf:
  // two citations of "the same" outside charter are not joined, since we cannot tell that they are one.
  function dossier() {
    const members = new Map(), edges = [], queue = [d];
    members.set(d.id, {key: d.id, doc: d, y: d.y, m: d.m, d: d.d});
    for (let i = 0; i < queue.length; i++) {
      queue[i].links.forEach(([kind, dir, other, cited, byEn, byHr, certainty], n) => {
        let key = other;
        if (!other) {
          key = `${queue[i].id}#${n}`;
          const [y, m, dd] = (cited || "").split("-").map(Number);
          members.set(key, {key, by: (HR ? byHr : byEn) || "", y, m, d: dd});
        } else if (!members.has(other)) {
          const o = DOCS.find(x => x.id === other);
          members.set(other, {key: other, doc: o, y: o.y, m: o.m, d: o.d});
          queue.push(o);
        }
        if (dir === "out") edges.push({from: queue[i].id, to: key, kind, sure: certainty !== "doubtful"});
      });
    }
    if (members.size < 3) return "";
    const list = [...members.values()].sort((a, b) => (a.y || 0) - (b.y || 0) || (a.m || 0) - (b.m || 0) || (a.d || 0) - (b.d || 0));
    const row = new Map(list.map((m, i) => [m.key, i])), H = 46, gutter = 90;
    const label = m => m.doc ? `${t("number_short")} ${numberOf(m.doc)}` : m.by || t("outside_short");
    const arcs = edges.map(e => {
      const a = row.get(e.from) * H + H / 2, b = row.get(e.to) * H + H / 2;
      const bend = gutter - Math.min(gutter - 6, 22 + Math.abs(a - b) * .35);
      return `<path class="arc${e.sure ? "" : " doubt"}" marker-end="url(#tip-arrow)" d="M${gutter} ${a}C${bend} ${a} ${bend} ${b} ${gutter - 3} ${b}"/>`;
    }).join("");
    const rows = list.map((m, i) => {
      const says = edges.filter(e => e.from === m.key).map(e => `${t("out_" + e.kind)}: ${label(members.get(e.to))}${e.sure ? "" : " (?)"}`);
      const head = `<b>${esc(label(m))}</b> · ${esc(m.y ? dateLabel(m) : t("undated"))}`;
      return `<li class="${m.key === d.id ? "here" : ""}${m.doc ? "" : " away"}">`
        + (m.doc && m.key !== d.id ? `<a href="${charterLink(m.doc)}">${head}</a>` : `<span>${head}</span>`)
        + `<small>${esc(says.join("; ") || (m.doc ? "" : t("outside")))}</small></li>`;
    }).join("");
    return `<h2>${t("dossier")}</h2><div class="dossier"><svg width="${gutter}" height="${list.length * H}" aria-hidden="true">`
      + `<defs><marker id="tip-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z"/></marker></defs>`
      + `${arcs}</svg><ol>${rows}</ol></div><p class="note">${t("dossier_note")}</p>`;
  }

  const tabs = [["charter", t("tab_charter"), `<h2>${t("summary_title")}</h2>${summaryHtml}${priced}${dossier()}${related}`
    + `<h2>${t("text_title")}</h2>${v.newer ? `<p class="local">${t("text_from")} ${from}.</p>` : ""}${toggles}${unprinted || lost ? `<p>${t(lost ? "text_page_missing" : "no_text_printed")}</p>` : `<p class="latin">${v.text ? words(v.text, "text") : t("no_text")}</p>`
    + `<p class="note">${t(v.newer ? "edition_note" : "ocr_note")}</p>`}`]];
  if (v.walk) tabs.push(["walk", t("walk_title"), `<p class="note">${t("walk_note")}</p>`
    + `<div class="walk"><div class="walk-side"><svg id="walk" role="img" aria-label="${t("walk_label")}"></svg>`
    + `<h2>${t("walk_latin")}</h2><p class="latin">${words(v.text, "text", true, v.walk[0].from, v.walk[v.walk.length - 1].to)}</p></div>`
    + `<ol id="steps"></ol></div>` + literature]);
  if (dots.length || d.mentions.length) tabs.push(["places", t("tab_places"),
    (dots.length ? `<svg id="mini" class="mini" role="img" aria-label="${t("locator")}"></svg><p class="note">${t("mini_note")}</p>` : "")
    + `<dl><dt>${esc(t("place_of_issue"))}</dt><dd>${esc(p ? pname(p) : d.printed || t("none_given"))}</dd>`
    + (d.mentions.length ? `<dt>${esc(t("mentions"))}</dt>` + d.mentions.map(m =>
      `<dd>${esc(`${m[0]} (${t("role_" + m[1])}: ${m[2] ? pname(INDEX.places[m[2]]) : t("not_identified")}${m[3] === "doubtful" ? ", " + t("doubtful") : ""})`)}</dd>`).join("") : "")
    + "</dl>"]);
  tabs.push(["details", t("tab_details"), "<dl>" + facts.map(([k, val]) => `<dt>${esc(k)}</dt><dd>${esc(val)}</dd>`).join("") + "</dl>"
    + used + `<h2>${t("sources_title")}</h2><p>${v.note ? words(v.note, "source_note") : t("none_recognised")}</p>`
    + (v.foot ? `<h2>${t("footnotes")}</h2><p class="note">${esc(v.foot)}</p>` : "") + images + literature
    + `<p class="note"><a href="${esc(volume.url)}" target="_blank" rel="noopener">${t("scan")}</a>${t("scan_page", {n: d.pdf})}<br>${esc(volume.credit[HR ? 1 : 0])}<br>${t(volume.rights.startsWith("In copyright") ? "rights_copyright" : "rights_public")}. &copy; Hrvatska akademija znanosti i umjetnosti, DiZbi.HAZU.</p>`]);

  $("main").innerHTML = `<h2 style="font-size:20px">${t("col_no")} ${numberOf(d)} &middot; ${esc(dateLabel(d))} &middot; ${esc(placeName(d))}</h2>`
    + `<p class="note">${t("as_printed")} ${esc(d.date || t("not_recognised"))}</p>`
    + (v.dateCheck ? `<p class="local">${t("date_" + v.dateCheck[0])} ${sentence(HR ? v.dateCheck[2] : v.dateCheck[1])}</p>` : "")
    + (d.doubts.length ? `<p class="local">${t("open_doubts")} ${d.doubts.map(r => esc(doubt(r))).join("; ")}.</p>` : "")
    + `<div class="tabs" role="tablist">${tabs.map(([k, label]) => `<button role="tab" id="tab-${k}" aria-controls="sec-${k}">${esc(label)}</button>`).join("")}</div>`
    + tabs.map(([k, , html]) => `<section role="tabpanel" id="sec-${k}" aria-labelledby="tab-${k}" hidden>${html}</section>`).join("");

  const main = $("main");
  main.classList.add("show-hi");
  main.querySelector(".hi").onchange = ev => main.classList.toggle("show-hi", ev.target.checked);
  main.querySelector(".lo").onchange = ev => main.classList.toggle("show-lo", ev.target.checked);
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
      const first = main.querySelector(`[data-w="${s.from}"]`), box = first.parentElement.closest(".latin");
      if (on) box.scrollTop = first.offsetTop - box.clientHeight / 3;   // bring the passage into view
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

  function drawMini() {
    const svg = $("mini"), r = svg.getBoundingClientRect();
    // fit all dots, at least about 4 degrees of latitude
    const xs = dots.map(q => px(q.lon)), ys = dots.map(q => py(q.lat));
    const mid = a => (Math.min(...a) + Math.max(...a)) / 2, span = a => Math.max(...a) - Math.min(...a);
    let h = Math.max(400, span(ys) * 1.3, span(xs) * 1.3 * r.height / r.width), w = h * r.width / r.height;
    // stay inside the base map, so no blank strip shows at its edge
    const all = box(WORLD), fit = Math.min(1, all.w / w, all.h / h);
    w *= fit; h *= fit;
    const inside = (c, lo, hi) => Math.min(Math.max(c, lo), hi);
    svg.setAttribute("viewBox", `${inside(mid(xs) - w / 2, all.x, all.x + all.w - w)} ${inside(mid(ys) - h / 2, all.y, all.y + all.h - h)} ${w} ${h}`);
    drawBase(svg).borders.style.display = "none";
    named.map(key => INDEX.places[key]).forEach(q => svg.appendChild(el("circle",
      {class: "mention", cx: px(q.lon), cy: py(q.lat), r: 8 * h / r.height})));
    if (p) svg.appendChild(el("circle", {class: "mark sel", cx: px(p.lon), cy: py(p.lat), r: 5 * h / r.height}));
  }

  // the tab is kept in the address (#walk), so a link can open it
  let mapped = false;
  function show(key) {
    if (!tabs.some(x => x[0] === key)) key = "charter";
    tabs.forEach(([k]) => {
      $("sec-" + k).hidden = k !== key;
      $("tab-" + k).setAttribute("aria-selected", k === key);
    });
    if (key === "places" && dots.length && !mapped) { mapped = true; drawMini(); }  // needs a visible size
    hideTip();
  }
  tabs.forEach(([k]) => { $("tab-" + k).onclick = () => { history.replaceState(null, "", "#" + k); show(k); }; });
  window.addEventListener("hashchange", () => show(location.hash.slice(1)));
  show(location.hash.slice(1));
})();
