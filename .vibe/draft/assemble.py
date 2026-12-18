import os, sys, re, shutil
sys.path.insert(0, os.path.dirname(__file__))
from dsl import *
from p1 import p0, p1
from p2 import p2, p3
from p4 import p4
from p5 import p5
from p6 import p6, p7
GEO = "/tmp/claude-0/s/741257800191/scratchpad/geo"
out = os.path.join(os.path.dirname(__file__), "out", "src")
shutil.rmtree(os.path.dirname(out), ignore_errors=True)
def w(rel, obj, schema=True):
    p = os.path.join(out, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(dump(obj))
w("app.yaml", {"format": 2, "strand": "geschichte/mittelalter", "title": T("Das Frankenreich und Karl der Große", "The Frankish Empire and Charlemagne"),
  "intro": T("""Nach dem Ende des Weströmischen Reiches entstanden auf seinem Boden neue Reiche. Eines davon, das der Franken, wurde unter Karl dem Großen so mächtig, dass der Papst ihn im Jahr 800 zum Kaiser krönte. Du liest Quellen, vergleichst Karten und fragst: Wer schreibt hier, wann und warum?""", """After the end of the Western Roman Empire, new kingdoms arose on its soil. One of them, that of the Franks, grew so powerful under Charlemagne that the pope crowned him emperor in 800. You read sources, compare maps and ask: who is writing here, when and why?"""),
  "languages": ["de", "en"], "chapters": ["nach-rom", "karl-und-kaisertum"],
  "sources": [{"title": T("Lernlandkarte Geschichte: Mittelalter", "Learning map History: Middle Ages"), "url": "https://lernapps.net/apps/map/geschichte/"}]})
w("nach-rom/chapter.yaml", {"title": T("Nach dem Ende Roms", "After the end of Rome"), "summary": T("Wie nach dem Ende Roms im Westen neue Reiche entstanden und das Frankenreich christlich wurde und wuchs.", "How new kingdoms arose in the west after the end of Rome and how the Frankish kingdom became Christian and grew."), "pages": ["wiederholung", "voelkerwanderung", "chlodwig", "grossreich"]})
w("karl-und-kaisertum/chapter.yaml", {"title": T("Karl der Große und das Kaisertum", "Charlemagne and the emperorship"), "summary": T("Wie Karl der Große regierte, warum er 800 Kaiser wurde und wie daraus das Heilige Römische Reich entstand.", "How Charlemagne ruled, why he became emperor in 800 and how the Holy Roman Empire arose from this."), "pages": ["karl-reich", "regieren", "kaiserkroenung", "heiliges-roemisches-reich"]})
for rel, pg in [("nach-rom/wiederholung", p0()), ("nach-rom/voelkerwanderung", p1()), ("nach-rom/chlodwig", p2()), ("nach-rom/grossreich", p3()), ("karl-und-kaisertum/karl-reich", p4()), ("karl-und-kaisertum/regieren", p5()), ("karl-und-kaisertum/kaiserkroenung", p6()), ("karl-und-kaisertum/heiliges-roemisches-reich", p7())]:
    w(rel + ".yaml", pg)
for f in ("europa-grundkarte", "europa-gebiete", "europa-orte"):
    os.makedirs(os.path.join(out, "data"), exist_ok=True)
    shutil.copy(f"/home/user/geschichte-frankenreich/src/data/{f}.yaml", os.path.join(out, "data", f + ".yaml"))
# Bilder
import subprocess
subprocess.run(["node", os.path.join(GEO, "images.mjs"), os.path.join(out, "images")], check=True)
print("ok", out)
