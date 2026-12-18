import yaml, os, re
def T(de, en): return {"de": de, "en": en}
class D(dict): pass
def _rep(dumper, data): return dumper.represent_dict(data)
yaml.add_representer(D, _rep)
def _str(dumper, s):
    if "\n" in s: return dumper.represent_scalar("tag:yaml.org,2002:str", s, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", s, style='"' if re.search(r'[:#,\[\]{}&*!|>\'"%@`]|^\s|\s$|^[-?]', s) or s in ("", "yes", "no", "true", "false") else None)
yaml.add_representer(str, _str)
def dump(o): return yaml.dump(o, allow_unicode=True, sort_keys=False, width=100000, default_flow_style=False)

def text(de, en): return {"type": "text", "text": T(de.strip("\n") + "\n", en.strip("\n") + "\n")}
def sec(id, de, en, *blocks): return {"type": "section", "id": id, "title": T(de, en), "blocks": list(blocks)}
def sub(id, de, en, *blocks): return sec(id, de, en, *blocks)
def defn(de_t, en_t, de, en): return {"type": "definition", "term": T(de_t, en_t), "explanation": T(de, en)}
def opt(de, en, ok, ide, ien): return {"text": T(de, en), "correct": ok, "info": T(ide, ien)}
def sc(id, qde, qen, opts, ede, een, material=None, hint=None):
    d = {"id": id, "type": "single-choice", "text": T(qde, qen)}
    if material: d["material"] = material
    d["options"] = opts; d["explanation"] = T(ede, een)
    if hint: d["hint"] = hint
    return d
def mc(id, qde, qen, opts, ede, een, material=None):
    d = sc(id, qde, qen, opts, ede, een, material); d["type"] = "multiple-choice"; return d
def tf(id, qde, qen, ans, ede, een, material=None):
    d = {"id": id, "type": "true-false", "text": T(qde, qen)}
    if material: d["material"] = material
    d["answer"] = ans; d["explanation"] = T(ede, een); return d
def num(id, qde, qen, ans, tol, ede, een, unit=None, mistakes=None, material=None):
    d = {"id": id, "type": "number", "text": T(qde, qen)}
    if material: d["material"] = material
    d["answer"] = ans; d["tolerance"] = tol
    if unit: d["unit"] = unit
    if mistakes: d["mistakes"] = [{"answer": a, "message": T(m1, m2)} for a, m1, m2 in mistakes]
    d["explanation"] = T(ede, een); return d
def order(id, qde, qen, items, ede, een, material=None):
    d = {"id": id, "type": "ordering", "text": T(qde, qen)}
    if material: d["material"] = material
    d["items"] = [T(a, b) for a, b in items]; d["explanation"] = T(ede, een); return d
def match(id, qde, qen, pairs, ede, een, distractors=None, material=None):
    d = {"id": id, "type": "matching", "text": T(qde, qen)}
    if material: d["material"] = material
    d["pairs"] = [{"left": T(*l), "right": T(*r)} for l, r in pairs]
    if distractors: d["distractors"] = [T(*x) for x in distractors]
    d["explanation"] = T(ede, een); return d
def quote(de, en, author, wde, wen, yde, yen, sde, sen, lic="CC0-1.0"):
    return {"type": "quote", "text": T(de, en), "origin": {"author": author if isinstance(author, dict) else T(author, author), "work": T(wde, wen), "year": T(yde, yen)}, "source": T(sde, sen), "licence": lic}
def table(cde, cen, header, rows, rowHeaders=True):
    t = {"type": "table", "caption": T(cde, cen)}
    if header: t["header"] = [T(*h) for h in header]
    if rowHeaders: t["rowHeaders"] = True
    t["rows"] = [[T(*c) for c in r] for r in rows]; return t
def karte_card(rows):
    """rows: six (de,en) pairs for Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?"""
    q = [("Was?", "What?"), ("Wer?", "Who?"), ("Wann?", "When?"), ("Für wen?", "For whom?"), ("Warum?", "Why?"), ("Überrest oder Tradition?", "Unintentional or intentional?")]
    return [[q[i], rows[i]] for i in range(6)]
def card(cde, cen, rows):
    return table(cde, cen, [("Frage", "Question"), ("Antwort", "Answer")], karte_card(rows))
def figure(img, alt_de, alt_en, cap_de, cap_en, src_de="eigene Zeichnung", src_en="own drawing", lic="CC0-1.0", author="Oliver Jägle"):
    return {"type": "figure", "image": img, "alt": T(alt_de, alt_en), "caption": T(cap_de, cap_en), "source": T(src_de, src_en), "author": author, "licence": lic}
def labelled(img, alt_de, alt_en, labels, legend=True, cap=None):
    d = {"type": "labelled-figure", "image": img, "alt": T(alt_de, alt_en)}
    if cap: d["caption"] = T(*cap)
    d["legend"] = legend
    d["labels"] = [{"marker": m, "x": x, "y": y, "text": T(a, b)} for m, x, y, a, b in labels]
    d["source"] = T("eigene Zeichnung", "own drawing"); d["author"] = "Oliver Jägle"; d["licence"] = "CC0-1.0"; return d
def page(title, desc, comps, blocks, recap=None):
    p = {"title": T(*title), "description": T(*desc)}
    if recap: p["recap"] = recap
    else: p["competencies"] = comps
    p["blocks"] = blocks; return p

# --- Komponenten
Z_TEXTE = lambda satz_de, satz_en: {
  "massstab": T("Maßstab: große Zeitleiste", "Scale: long timeline"), "kaestchen": T("", ""),
  "satz": T(satz_de, satz_en),
  "ur": T("Ur\u00adge\u00adschich\u00adte", "Pre\u00adhis\u00adtory"), "antike": T("Antike", "Ancient times"),
  "mittelalter": T("Mittel\u00adalter", "Middle Ages"), "neuzeit": T("Neuzeit", "Modern times"),
  "schrift": T("ca. 3000 v. Chr.", "about 3000 BC"), "christi": T("Christi Geburt", "Birth of Christ"), "heute": T("heute", "today"),
  "vChr": T("v. Chr.", "BC"), "ereignisse": T("Eingetragen:", "Marked:"), "davor": T("Davor schon eingetragen:", "Already marked before:")}
def zeitstrahl(abschnitt, von, bis, ereignisse, satz_de, satz_en, nojs_de, nojs_en):
    return {"type": "vue-component", "component": "ZeitstrahlAnzeige", "props": {
        "massstab": "gross", "abschnitt": {"von": von, "bis": bis, "name": T(*abschnitt)},
        "frueher": [{"name": T("Ägypten", "Egypt"), "jahr": -3000}, {"name": T("Griechenland", "Greece"), "jahr": -800}, {"name": T("Rom", "Rome"), "jahr": -753}],
        "ereignisse": [{"name": T(a, b), "jahr": j} for a, b, j in ereignisse],
        "texte": Z_TEXTE(satz_de, satz_en)}, "nojs": T(nojs_de, nojs_en)}
K_TEXTE = lambda karte_de, karte_en: {"staende": T("Stand der Karte", "Stage of the map"), "gebiete": T("Gebiete:", "Areas:"), "orte": T("Orte:", "Places:"),
  "neu": T("neu", "new"), "neuLegende": T("Neu:", "New:"), "schmal": T("Die Kürzel stehen in der Karte, die Namen in der Liste.", "The letters are in the map, the names in the list."),
  "karte": T(karte_de, karte_en)}
def karte(start, staende, karte_de, karte_en, nojs_de, nojs_en):
    """staende: list of (id, name_de, name_en, gebiete, orte, satz_de, satz_en, ausschnitt|None)"""
    ss = []
    for id, nd, ne, g, o, sd, se, a in staende:
        s = {"id": id, "name": T(nd, ne), "gebiete": g}
        if o: s["orte"] = o
        s["satz"] = T(sd, se)
        if a: s["ausschnitt"] = {"west": a[0], "ost": a[1], "sued": a[2], "nord": a[3]}
        ss.append(s)
    return {"type": "vue-component", "component": "KarteAnzeige", "props": {
        "grundkarte": {"data": "europa-grundkarte"}, "gebiete": {"data": "europa-gebiete"}, "orte": {"data": "europa-orte"},
        "start": start, "staende": ss, "texte": K_TEXTE(karte_de, karte_en)}, "nojs": T(nojs_de, nojs_en)}
def write(root, rel, obj):
    p = os.path.join(root, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("# yaml-language-server: $schema=../../node_modules/@lernapps/app-templates/runtime/explainer/explainer.v2.schema.json\n" + dump(obj) if rel.endswith("chapter.yaml") is False and "app.yaml" not in rel else dump(obj))
