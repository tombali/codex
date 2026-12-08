// All interface text: key: [English, Croatian]. Both are required (build_web.py checks).
// Charter contents (Latin text, date line, source notes, names as printed) are never translated.
"use strict";
const LANG = document.documentElement.lang === "hr" ? "hr" : "en";
const HR = LANG === "hr";

const STR = {
  // header
  subtitle: ["Croatia, Dalmatia and Slavonia", "Hrvatske, Dalmacije i Slavonije"],
  nav_map: ["Map", "Karta"],
  nav_compare: ["Compare", "Usporedba"],
  nav_charts: ["Charts", "Grafikoni"],
  nav_explorer: ["Charters", "Povelje"],
  nav_charter: ["Charter", "Povelja"],
  theme: ["Theme", "Tema"],
  theme_auto: ["Auto", "Auto"],
  theme_light: ["Light", "Svijetla"],
  theme_dark: ["Dark", "Tamna"],
  language: ["Language", "Jezik"],
  // shared
  all: ["all", "sve"],
  all_places: ["all places", "sva mjesta"],
  f_issuer: ["Issuer", "Izdavatelj"],
  f_action: ["Action", "Pravni čin"],
  f_tradition: ["Original or copy", "Izvornik ili prijepis"],
  f_archive: ["Kept at", "Čuva se"],
  undated: ["undated", "bez datuma"],
  no_place: ["no place given", "mjesto nije navedeno"],
  no_summary: ["(no summary)", "(nema regesta)"],
  frame_core: ["Croatia and neighbours", "Hrvatska i susjedstvo"],
  frame_europe: ["Europe", "Europa"],
  places: ["Places", "Mjesta"],
  layer_written: ["where written", "gdje su pisane"],
  layer_property: ["mentioned: property", "spomenuto: posjed"],
  layer_origin: ["mentioned: people's origin", "spomenuto: podrijetlo osoba"],
  layer_mentioned: ["mentioned: both", "spomenuto: oboje"],
  place: ["Place", "Mjesto"],
  charters: ["Charters", "Povelje"],
  table: ["Table", "Tablica"],
  number_short: ["no.", "br."],
  credit_relief: ["relief", "reljef"],
  // map
  map_label: ["Map of the places in the charters", "Karta mjesta iz povelja"],
  relief: ["relief", "reljef"],
  borders: ["modern borders", "današnje granice"],
  names: ["names", "nazivi"],
  zoom_in: ["Zoom in", "Povećaj"],
  zoom_out: ["Zoom out", "Smanji"],
  zoom_reset: ["Reset view", "Početni prikaz"],
  year: ["Year", "Godina"],
  play: ["Play", "Pokreni"],
  pause: ["Pause", "Zaustavi"],
  all_years: ["all years", "sve godine"],
  explain_written: ["Places where the charters were written.", "Mjesta u kojima su povelje pisane."],
  explain_mentioned: ["Places named in the editor's summaries (not yet in the Latin texts).",
    "Mjesta navedena u priređivačevim regestima (latinski tekstovi još nisu obrađeni)."],
  map_note: ["Circle size shows the number of surviving, edited charters. All positions are unreviewed; dashed circles stand for an area.",
    "Veličina kruga pokazuje broj sačuvanih i objavljenih povelja. Nijedan položaj nije provjeren; iscrtkani krugovi označavaju područje."],
  written_here: ["written here in this selection", "pisano ovdje u ovom izboru"],
  naming_here: ["naming this place in this selection", "u ovom izboru spominje ovo mjesto"],
  written_summary: ["{mapped} on the map, {off} without a mapped place.", "Na karti: {mapped}; bez ucrtanog mjesta: {off}."],
  outside: ["{n} have a place outside this view (see Europe).", "Povelja s mjestom izvan ovog prikaza: {n} (vidi Europu)."],
  not_on_map: ["Not on the map ({n})", "Nisu na karti ({n})"],
  naming_title: ["Charters naming a place: {n}", "Povelje koje navode mjesto: {n}"],
  naming_summary: ["Out of {all} in the selection. With a located place: {mapped}; names not identified: {unknown}.",
    "Od {all} u izboru. S ubiciranim mjestom: {mapped}; neprepoznatih naziva: {unknown}."],
  unidentified: ["Names not identified ({n})", "Neprepoznati nazivi ({n})"],
  named: ["named:", "navedeno:"],
  // compare
  compare_by: ["Compare by", "Usporedi po"],
  by_period: ["period", "razdoblju"],
  by_issuer: ["issuer (by rule)", "izdavatelju (po pravilu)"],
  cmp_written: ["Where the surviving, edited charters were written.", "Gdje su pisane sačuvane i objavljene povelje."],
  cmp_mentioned: ["Places named in the editor's summaries. A charter naming two places counts at both.",
    "Mjesta navedena u priređivačevim regestima. Povelja s dva mjesta broji se kod oba."],
  cmp_counts: ["Charters: {all} · on the map: {mapped} · without: {off}", "Povelja: {all} · na karti: {mapped} · bez mjesta: {off}"],
  cmp_outside: ["places outside this view: {n}", "mjesta izvan prikaza: {n}"],
  cmp_note: ["One circle scale across all maps. Positions are unreviewed; dashed circles stand for an area. Natural Earth; AWS Terrain Tiles.",
    "Sve karte imaju isto mjerilo krugova. Položaji nisu provjereni; iscrtkani krugovi označavaju područje. Natural Earth; AWS Terrain Tiles."],
  // charts
  charts_note: ["All figures count surviving charters printed in the edition, not past events. Issuer and action are a machine reading of the charters' summaries and openings; original or copy and archive are guesses by rule from the source note. None is reviewed. Click a bar to list those charters.",
    "Svi podaci broje sačuvane povelje tiskane u izdanju, a ne događaje. Izdavatelj i pravni čin određeni su strojnim čitanjem regesta i početaka isprava; izvornik ili prijepis i arhiv procijenjeni su po pravilu iz bilješke o predaji. Ništa nije provjereno. Pritisnite stupac za popis tih povelja."],
  tile_all: ["charters in this selection", "povelja u ovom izboru"],
  tile_mapped: ["with a place of issue on the map", "s mjestom izdavanja na karti"],
  tile_original: ["noted as originals", "označenih kao izvornik"],
  tile_doubt: ["with an open doubt about the whole charter", "s otvorenom dvojbom o cijeloj povelji"],
  c_year: ["Charters per year", "Povelje po godinama"],
  c_undated: ["Undated charters not shown: {n}.", "Nedatirane povelje koje nisu prikazane: {n}."],
  c_month: ["Charters per month", "Povelje po mjesecima"],
  c_no_month: ["Charters giving no month: {n}.", "Povelje bez navedenog mjeseca: {n}."],
  c_issuer: ["Who issued them", "Tko ih je izdao"],
  c_issuer_note: ["Who the charter speaks for; an act made before a chapter or official counts as theirs. Machine reading, unreviewed.",
    "U čije se ime isprava izdaje; posao sklopljen pred kaptolom ili dužnosnikom pripisan je njima. Strojno čitanje, neprovjereno."],
  c_action: ["What was done", "Što je učinjeno"],
  c_action_note: ["One main act per charter, from a machine reading of the summary; unreviewed.",
    "Jedan glavni čin po povelji, prema strojnom čitanju regesta; neprovjereno."],
  c_archive: ["Where they are kept", "Gdje se čuvaju"],
  c_archive_note: ["By rule from the source note.", "Po pravilu iz bilješke o izvoru."],
  c_tradition: ["Original or copy", "Izvornik ili prijepis"],
  c_places: ["Most frequent places of issue", "Najčešća mjesta izdavanja"],
  c_editions: ["Also printed in earlier editions", "Objavljeno i u ranijim izdanjima"],
  c_editions_note: ["A charter can appear in several.", "Povelja može biti u više njih."],
  // explorer
  search: ["Search", "Traži"],
  search_hint: ["summary, Latin text, place", "regest, latinski tekst, mjesto"],
  clear: ["Clear filters", "Očisti izbor"],
  csv: ["Download CSV", "Preuzmi CSV"],
  col_no: ["No.", "Br."],
  col_date: ["Date", "Datum"],
  col_summary: ["Summary (machine translation)", "Regest"],
  previous: ["Previous", "Prethodna"],
  next: ["Next", "Sljedeća"],
  count_of: ["{n} of {all} charters", "Povelja: {n} od {all}"],
  in_place: ["place: {x}", "mjesto: {x}"],
  in_edition: ["printed in: {x}", "objavljeno u: {x}"],
  page_of: ["page {n} of {all}", "stranica {n} od {all}"],
  csv_head: ["id,number,year,month,day,place,issuer,action,original_or_copy,kept_at,summary_en_machine",
    "id,broj,godina,mjesec,dan,mjesto,izdavatelj,pravni_cin,izvornik_ili_prijepis,cuva_se,regest"],
  // charter
  as_printed: ["As printed:", "Kako je tiskano:"],
  not_recognised: ["(not recognised)", "(nije prepoznato)"],
  open_doubts: ["Open doubts:", "Otvorene dvojbe:"],
  summary_title: ["Summary", "Regest (priređivačev)"],
  machine: ["Machine translation of the editor's Croatian summary, unreviewed.", ""],
  translation_doubt: ["Translation doubt:", "Dvojba u prijevodu:"],
  show_original: ["Croatian original", "Hrvatski izvornik"],
  none_recognised: ["(none recognised)", "(nije prepoznato)"],
  walk_title: ["Boundary walk", "Obilazak međa"],
  walk_latin: ["The boundary in the Latin text", "Međe u latinskom tekstu"],
  tab_charter: ["Charter", "Povelja"],
  literature: ["Literature used", "Korištena literatura"],
  used_for: ["Used for:", "Korišteno za:"],
  tab_places: ["Places", "Mjesta"],
  tab_details: ["Details", "Podaci"],
  walk_note: ["Schematic, not to scale and not a map. Solid line: the text gives the direction. Dashed: direction assumed. Landmark names are machine-made and unreviewed. Point at a step to see its Latin.",
    "Shema, nije u mjerilu i nije karta. Puna crta: smjer navodi tekst. Iscrtkana: smjer je pretpostavljen. Nazivi međa strojno su prevedeni i neprovjereni. Pokazivač na koraku ističe latinski tekst."],
  walk_label: ["Schematic of the boundary walk", "Shema obilaska međa"],
  north: ["N ↑", "S ↑"],
  text_title: ["Text", "Tekst"],
  doubtful_words: ["doubtful words", "dvojbene riječi"],
  less_doubtful: ["less doubtful or machine-corrected", "manje dvojbene ili strojno ispravljene"],
  no_text: ["(no text recognised)", "(tekst nije prepoznat)"],
  ocr_note: ["Text read by OCR and not proofread. Unmarked words can also be wrong.",
    "Tekst je očitan OCR-om i nije lektoriran. Pogrešne mogu biti i neoznačene riječi."],
  sources_title: ["Source and earlier editions", "Izvor i ranija izdanja"],
  footnotes: ["Footnotes", "Bilješke"],
  r_readings: ["no second reading agrees", "nijedno drugo čitanje se ne slaže"],
  r_one: ["one of two readings differs", "jedno od dva čitanja razlikuje se"],
  r_foreign: ["contains Cyrillic or Greek letters", "sadrži ćirilična ili grčka slova"],
  r_rule: ["corrected by rule from “{raw}”, not confirmed", "po pravilu ispravljeno iz „{raw}”, nepotvrđeno"],
  second_reading: ["second reading:", "drugo čitanje:"],
  latin_model: ["Latin model:", "latinski model:"],
  d_no_text: ["no text was recognised", "tekst nije prepoznat"],
  d_no_regest: ["no summary was recognised", "regest nije prepoznat"],
  d_no_source: ["no source note was recognised", "bilješka o izvoru nije prepoznata"],
  d_no_date: ["no date line was recognised", "datumski redak nije prepoznat"],
  d_cyrillic: ["all or part of it is in Cyrillic or Glagolitic, and that reading is unreliable", "cijela ili dijelom na ćirilici ili glagoljici; to je očitanje nepouzdano"],
  d_year: ["the volume's summary list gives the year {n}", "popis regesta u svesku navodi godinu {n}"],
  d_second: ["a second charter may be inside this one", "unutar ove povelje možda je još jedna"],
  date_corrected: ["Date corrected.", "Datum ispravljen."],
  date_doubtful: ["The date is doubtful.", "Datum je dvojben."],
  d_date_doubt: ["the date is doubtful", "datum je dvojben"],
  d_date_differs: ["the date in the text seems to differ from the date given", "datum u tekstu čini se različit od navedenog"],
  images_title: ["Charter images on Hungaricana", "Snimke isprave na portalu Hungaricana"],
  images_note: ["Links to the Hungarian National Archives’ database. The images belong to the archives and are not reproduced here.", "Poveznice na bazu Mađarskoga državnog arhiva. Snimke pripadaju arhivu i ovdje se ne objavljuju."],
  img_charter: ["this charter", "ova isprava"],
  img_source: ["the later document in which the edition found the text", "kasnija isprava iz koje izdanje donosi tekst"],
  img_probable: ["probably this charter, not yet compared (the catalogue date may differ)", "vjerojatno ova isprava, još nije uspoređeno (datum u katalogu može se razlikovati)"],
  img_original: ["original", "izvornik"],
  img_copy: ["copy or transcript", "prijepis"],
  d_cut: ["a page of the scan is cut off at the edge, so letters are missing", "stranica snimke odrezana je na rubu pa nedostaju slova"],
  d_missing: ["charter no. {n} may be inside this one", "povelja br. {n} možda je unutar ove"],
  place_of_issue: ["Place of issue", "Mjesto izdavanja"],
  none_given: ["None given", "Nije navedeno"],
  not_mapped: ["Not mapped.", "Nije ucrtano."],
  locator: ["Locator map", "Lokacijska karta"],
  mini_note: ["Filled: place of issue. Ringed: places named in the summary. Positions unreviewed. Natural Earth; AWS Terrain Tiles.",
    "Puni krug: mjesto izdavanja. Prsten: mjesta navedena u regestu. Položaji nisu provjereni. Natural Earth; AWS Terrain Tiles."],
  cite: ["Cite as", "Citirati kao"],
  citation: ["CDC vol. {v}, no. {n}, p. {p}", "CD, sv. {v}, br. {n}, str. {p}"],
  by_rule: ["(by rule)", "(po pravilu)"],
  by_machine: ["(machine reading, unreviewed)", "(strojno čitanje, neprovjereno)"],
  also_in: ["Also printed in", "Objavljeno i u"],
  mentions: ["Places named in the summary (unreviewed)", "Mjesta navedena u regestu (neprovjereno)"],
  related: ["Related charters", "Povezane isprave"],
  out_confirms: ["Confirms", "Potvrđuje"],
  out_copies: ["Transcribes", "Prepisuje"],
  out_quotes: ["Quotes in full", "Uvrštava u tekst"],
  out_answers: ["Answers the order", "Odgovara na nalog"],
  out_cites: ["The editor refers to", "Priređivač upućuje na"],
  out_same: ["Same text as", "Isti tekst kao"],
  in_confirms: ["Confirmed by", "Potvrđena ispravom"],
  in_copies: ["Transcribed in", "Prepisana u ispravi"],
  in_quotes: ["Quoted in", "Uvrštena u ispravu"],
  in_answers: ["Answered by", "Odgovor na nalog"],
  in_cites: ["Referred to at", "Na nju se upućuje kod"],
  in_same: ["Same text as", "Isti tekst kao"],
  outside: ["a charter not in these volumes", "isprava koja nije u ovim svescima"],
  links_note: ["Collected from the editor's remarks and summaries; not every link between charters is known.",
    "Prikupljeno iz priređivačevih napomena i regesta; nisu poznate sve veze među ispravama."],
  price_title: ["Price", "Cijena"],
  price_note: ["Read from the Latin text by machine, unreviewed. Currencies are not converted.",
    "Strojno očitano iz latinskog teksta, neprovjereno. Valute se ne preračunavaju."],
  pk_sale: ["Sale", "Prodaja"],
  pk_auction: ["Auction", "Dražba"],
  pk_pledge: ["Pledge", "Zalog"],
  o_vineyard: ["vineyard", "vinograd"],
  o_land: ["land", "zemlja"],
  o_house: ["house", "kuća"],
  o_estate: ["estate", "posjed"],
  o_island: ["island", "otok"],
  o_saltpans: ["salt pans", "solane"],
  o_boat: ["boat", "brodica"],
  o_goods: ["goods", "roba"],
  o_serfs: ["serfs", "kmetovi"],
  o_revenue: ["revenue", "prihod"],
  o_other: ["other", "ostalo"],
  c_price_lp: ["Prices in Venetian small pounds", "Cijene u malim mletačkim librama"],
  c_price_mk: ["Prices in marks", "Cijene u markama"],
  c_price_note: ["Each dot is one transaction; the line marks the median. Scale is logarithmic. Sizes differ, so these are not prices per area; currencies are not converted.",
    "Svaka točka jedna je transakcija; crta označava medijan. Ljestvica je logaritamska. Veličine se razlikuju, pa to nisu cijene po površini; valute se ne preračunavaju."],
  c_price_mk_note: ["Marks of different kinds (banal, Zagreb and others) are shown together.",
    "Različite vrste maraka (banske, zagrebačke i druge) prikazane su zajedno."],
  c_sold: ["sale or auction", "prodaja ili dražba"],
  c_pledged: ["pledge", "zalog"],
  c_median: ["median", "medijan"],
  c_count: ["number", "broj"],
  c_range: ["lowest to highest", "od najniže do najviše"],
  role_property: ["property", "posjed"],
  role_origin: ["origin", "podrijetlo"],
  not_identified: ["not identified", "neprepoznato"],
  doubtful: ["doubtful", "dvojbeno"],
  hna: ["Hungarian National Archives", "Mađarski državni arhiv"],
  dl: ["DL {n} (read by OCR)", "DL {n} (očitano OCR-om)"],
  scan: ["Scan at HAZU DiZbi", "Snimka u DiZbi HAZU"],
  scan_page: [": page {n} of the PDF.", ": {n}. stranica PDF-a."],
  rights: ["Public Domain Mark (HAZU DiZbi)", "Oznaka javnog dobra (DiZbi HAZU)"],
};

function t(key, vars) {
  const s = STR[key] ? STR[key][HR ? 1 : 0] : key;
  return vars ? s.replace(/\{(\w+)\}/g, (_, k) => vars[k]) : s;
}

// counted nouns; Croatian has one / few / other (1 povelja, 2 povelje, 5 povelja)
const NOUNS = {charter: {en: ["charter", "charters"],
  hr: ["povelja", "povelje", "povelja"]},
  gonjaj: {en: ["gonjaj", "gonjaj"], hr: ["gonjaj", "gonjaja", "gonjaja"]},
  // money; English one / other, Croatian one / few / other
  lp: {en: ["Venetian small pound", "Venetian small pounds"], hr: ["mala mletačka libra", "male mletačke libre", "malih mletačkih libara"]},
  mk: {en: ["mark", "marks"], hr: ["marka", "marke", "maraka"]},
  ps: {en: ["pensa", "pensae"], hr: ["pensa", "pense", "pensa"]},
  fl: {en: ["florin", "florins"], hr: ["florin", "florina", "florina"]},
  pp: {en: ["perper", "perpers"], hr: ["perper", "perpera", "perpera"]},
  gr: {en: ["grosso", "grossi"], hr: ["groš", "groša", "groša"]},
  sg: {en: ["shilling of grossi", "shillings of grossi"], hr: ["soldin groša", "soldina groša", "soldina groša"]},
  lg: {en: ["pound of grossi", "pounds of grossi"], hr: ["libra groša", "libre groša", "libara groša"]},
  rm: {en: ["romanatus", "romanati"], hr: ["romanat", "romanata", "romanata"]}};
const RULES = new Intl.PluralRules(LANG);
function count(n, noun) {
  const form = RULES.select(n), forms = NOUNS[noun][LANG];
  return `${n.toLocaleString(LANG, {maximumFractionDigits: 2})} ${forms[form === "one" ? 0 : form === "few" && forms.length > 2 ? 1 : forms.length - 1]}`;
}

// category values stay English in the data; only the label changes
const VALUES = {
  "Chapter": "Kaptol", "Pope or papal legate": "Papa ili papinski legat", "King or queen": "Kralj ili kraljica",
  "Bishop or archbishop": "Biskup ili nadbiskup", "Ban or magnate": "Ban ili velikaš",
  "Monastery or friars": "Samostan ili redovnici", "Town or commune": "Grad ili općina", "unclassified": "nerazvrstano",
  "Sale or purchase": "Kupoprodaja", "Donation or grant": "Darovanje", "Confirmation or transcript": "Potvrda ili prijepis",
  "Dispute or settlement": "Spor ili nagodba", "Lease or pledge": "Najam ili zalog", "Order or mandate": "Nalog",
  "Family, dowry or will": "Obitelj, miraz ili oporuka", "Exchange or division": "Zamjena ili dioba",
  "Boundaries or possession": "Međe ili posjed", "Appointment or election": "Imenovanje ili izbor",
  "Privilege or permission": "Povlastica ili dopuštenje", "Agreement or oath": "Ugovor ili prisega",
  "Letter, report or note": "Pismo, izvještaj ili bilješka", "Debt or payment": "Dug ili isplata",
  "Council decision": "Odluka vijeća",
  "Private persons": "Privatne osobe", "County or court official": "Županijski ili sudski dužnosnik",
  "Original": "Izvornik", "Copy or transcript": "Prijepis", "unknown": "nepoznato",
  "Vatican or Rome": "Vatikan ili Rim", "Naples (Angevin registers)": "Napulj (anžuvinski registri)",
  "Budapest": "Budimpešta", "Vienna": "Beč", "Venice": "Venecija",
};
const tv = value => (HR && VALUES[value]) || value;

const MONTHS = HR ? ["sij", "velj", "ožu", "tra", "svi", "lip", "srp", "kol", "ruj", "lis", "stu", "pro"]
  : ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const MONTHS_OF = ["siječnja", "veljače", "ožujka", "travnja", "svibnja", "lipnja",
  "srpnja", "kolovoza", "rujna", "listopada", "studenoga", "prosinca"];
const MONTHS_HR = ["siječanj", "veljača", "ožujak", "travanj", "svibanj", "lipanj",
  "srpanj", "kolovoz", "rujan", "listopad", "studeni", "prosinac"];

// ---- header controls and static text -------------------------------------
document.querySelectorAll("[data-i18n]").forEach(n => { n.textContent = t(n.dataset.i18n); });
document.querySelectorAll("[data-i18n-aria]").forEach(n => n.setAttribute("aria-label", t(n.dataset.i18nAria)));
document.querySelectorAll("[data-i18n-ph]").forEach(n => { n.placeholder = t(n.dataset.i18nPh); });

(function () {
  const root = document.documentElement;
  const store = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } };
  const themes = document.querySelectorAll("[data-theme-set]");
  const mark = () => themes.forEach(b => b.setAttribute("aria-pressed", b.dataset.themeSet === (root.dataset.theme || "auto")));
  themes.forEach(b => b.onclick = () => {
    if (b.dataset.themeSet === "auto") delete root.dataset.theme; else root.dataset.theme = b.dataset.themeSet;
    store("theme", b.dataset.themeSet);
    mark();
  });
  mark();
  document.querySelectorAll("[data-lang]").forEach(b => {
    b.setAttribute("aria-pressed", b.dataset.lang === LANG);
    b.onclick = () => {
      const url = new URL(location.href);
      url.searchParams.set("lang", b.dataset.lang);
      store("lang", b.dataset.lang);
      location.replace(url);
    };
  });
})();
