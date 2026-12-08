"use strict";
(function () {
  const params = new URLSearchParams(location.hash.slice(1));
  const filters = buildFilters($("filters"), ["issuer", "action", "form", "tradition", "archive"], () => show(0), params);
  const fold = s => s.toLowerCase().replace(/đ/g, "d").normalize("NFD").replace(/[̀-ͯ]/g, "");
  const haystack = new Map(DOCS.map(d => [d.id,
    fold(`${d.regest} ${d.en} ${d.hr} ${placeName(d)} ${volumeOf(d.vol)[d.id].text}`)]));
  const years = [...new Set(DOCS.map(d => d.y).filter(Boolean))].sort((a, b) => a - b);
  $("year").insertAdjacentHTML("beforeend", years.map(y => `<option>${y}</option>`).join(""));
  $("year").value = params.get("year") || "";
  // set only by links from the charts
  let place = params.get("place"), edition = params.get("edition");
  let page = 0, found = [];

  function show(to) {
    const q = fold($("q").value.trim()), year = +$("year").value;
    found = DOCS.filter(d => filters.match(d) && (!year || d.y === year)
      && (!place || d.place === place) && (!edition || d.editions.includes(edition))
      && (!q || haystack.get(d.id).includes(q)));
    const pages = Math.max(1, Math.ceil(found.length / 100));
    page = Math.min(Math.max(to, 0), pages - 1);
    $("rows").innerHTML = found.slice(page * 100, page * 100 + 100).map(d =>
      `<tr><td class="num"><a href="${charterLink(d)}">${numberOf(d)}</a></td><td>${esc(dateLabel(d))}</td><td>${esc(placeName(d))}</td>`
      + `<td><a href="${charterLink(d)}">${esc(summary(d))}</a></td><td>${esc(tv(d.issuer))}</td><td>${esc(tv(d.action))}</td></tr>`).join("");
    $("count").textContent = t("count_of", {n: found.length, all: DOCS.length})
      + (place ? " · " + t("in_place", {x: pname(INDEX.places[place])}) : "") + (edition ? " · " + t("in_edition", {x: edition}) : "");
    $("page").textContent = t("page_of", {n: page + 1, all: pages});
  }
  $("q").oninput = () => show(0);
  $("year").onchange = () => show(0);
  $("prev").onclick = () => show(page - 1);
  $("next").onclick = () => show(page + 1);
  $("clear").onclick = () => { location.hash = ""; location.reload(); };
  $("csv").onclick = () => {
    const cell = v => `"${String(v ?? "").replace(/^([=+\-@])/, "'$1").replace(/"/g, '""')}"`;
    const lines = [t("csv_head"), ...found.map(d => [d.id, numberOf(d), d.y, d.m, d.d, placeName(d), tv(d.issuer), tv(d.action),
      tv(d.tradition), tv(d.archive), HR ? d.hr : d.en].map(cell).join(","))];
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["﻿" + lines.join("\r\n")], {type: "text/csv"}));
    a.download = "charters.csv"; a.click(); URL.revokeObjectURL(a.href);
  };
  show(0);
})();
