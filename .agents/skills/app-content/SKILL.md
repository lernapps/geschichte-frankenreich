---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

## Curriculum

Deutschland, Sekundarstufe I, Fach Geschichte; keine Klassenstufe in Titeln und Texten, weil die Länder die Themen in verschiedenen Jahren unterrichten. Orientierung: Lernlandkarte `https://lernapps.net/apps/map/geschichte/` (Strang `geschichte/mittelalter`) und die Lehrplanbezüge von Hessen, Bayern und Nordrhein-Westfalen darin; sie sind Orientierung, nicht Vorgabe. Die App folgt der Karte.

## Competencies

Strang `geschichte/mittelalter`, Format 2. Kapitel `nach-rom`: `voelkerwanderung` (Seite `voelkerwanderung`), `frankenreich` (Seiten `chlodwig`, `grossreich`); Wiederholung `wiederholung` (recap: epochen, limes, christen-im-roemischen-reich). Kapitel `karl-und-kaisertum`: `karl-der-grosse` (Seiten `karl-reich`, `regieren`), `kaiserkroenung-800` (Seite `kaiserkroenung`), `heiliges-roemisches-reich` (Seite `heiliges-roemisches-reich`). Der „Ich kann“-Satz steht in `map/geschichte.yaml` und wird nicht umformuliert. Übungsids tragen das Seitenkürzel, zum Beispiel `chlodwig-reihenfolge`.

## Content structure

Jede Seite hat Abschnitte `einstieg`, `erklaerung`, bei Quellen `quelle` (oder `quellen`), dann `uebung`; die letzte Seite eines Kapitels hat `urteil` zur Leitfrage, die letzte Seite der App `gegenwart`. Kapitel 1 beginnt auf `wiederholung` mit Leitfrage und Zeitstrahl, Kapitel 2 auf `karl-reich`. Jede Lernseite (nicht die Wiederholung) hat mindestens vier Übungen verschiedener Art. Texte: Deutsch in einfacher Sprache („du“), Englisch in plain English („you“), jede Seite gleiche Struktur in beiden Sprachen.

Offene Aufgabe am Kapitelende: Am Ende des Abschnitts `urteil` steht je Kapitel eine `open-task` „Beschreibe in eigenen Worten, wie die Lage von … war und was … dazu brachte, …“, weil hier mehrere Parteien handeln. Sie hat Prüfpunkte und eine Musterantwort, deren Gründe alle aus dem Kapitel stammen. Kapitel 1: `gross-lage-750` (Pippin und der Papst um 750), Kapitel 2: `hrr-kaiser-lage` (Leo III. und Karl um 800).

`scope`: Weil die App `open-task` hat, stehen ein `scope` in `src/app.yaml` (`text` und `out`) und eines auf jeder Seite, auch auf der Wiederholung, in beiden Sprachen. Der Tutor urteilt danach: Fließtext mit genau den Fakten, Begriffen und Gründen der Seite, nichts Neues. Wer eine Seite ändert, zieht ihr `scope` nach.

## Language

Maßstab ist gutes Deutsch nach Wolf Schneider: kurze Sätze, starke Verben, konkrete Wörter, kein Füllstoff. Oberstes Ziel sind Verständlichkeit und Konsistenz: Ein Kind versteht den Text ohne Vorwissen, und dieselbe Sache heißt auf allen Seiten gleich. Lieber zwei klare Sätze mehr als ein dichter Satz. Englisch ebenso.

- Zusammenhänge statt Datenmenge: Stehen zwei Aussagen nebeneinander, sagt der Text, wie sie zusammenhängen (weil, deshalb, trotzdem, dabei).
- Motive zeigen: Sind mehrere Parteien beteiligt, erklärt der Text für jede ihre Lage, was sie wollte und was sie zum Handeln trieb.
- Ein Gedanke je Absatz, eingeleitet mit dem, worum es geht. Merksätze fassen nur zusammen, sie bringen nichts Neues und keine Andeutungen.
- Tabellen, Schaubilder und Karten bekommen einen Satz Kontext: Welche Frage beantworten sie?
- „Darstellung“ nur neben einer Quelle, nie vor Erklärtexten, Tabellen oder Übersichten.
- Fachwörter beim ersten Vorkommen auf jeder Seite kurz erklären.

## Terminology

Ein Name je Sache, zum Beispiel „Gebiet des Papstes“ (Karte: Kürzel P), nicht „Kirchenstaat“. Begriffe: Völkerwanderung, Frankenreich, Merowinger, Karolinger, Hausmeier, Mark, Pfalz, Graf, Königsbote, Kaiser, Heiliges Römisches Reich (je einmal als `definition` im Glossar, auf den anderen Seiten im Text erklärt). Vermieden: „Untergang Roms“ als Stichtag. Jahre: „476“, „um 500“; ohne „n. Chr.“, wo klar. Quellenkärtchen: `table` mit den sechs Fragen Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?.

## Exercise patterns

- Reihenfolge: `ordering` ohne Zahlen in den Optionen; Zahlen in der Erklärung. Beispiel `chlodwig-reihenfolge`.
- Jahre: `number` mit Rechnung in der Erklärung. Beispiel `voelker-jahre`.
- Zuordnen: `matching` (Volk – Gebiet, Stimme – Sicht). Beispiel `kaiser-sicht`.
- Quelle: `single-choice` zur Absicht und Zeit einer Quelle. Beispiel `chlodwig-quelle`.
- Belege und Urteil: `multiple-choice` mit Belegen, `single-choice` für die Urteilsart. Beispiel `gross-urteil-belege`.
- Kartenvergleich: `number` mit zwei Karten als `labelled-figure` im `material` (Legende an). Beispiel `karl-dazu`.
Falsche Optionen sind typische Fehlvorstellungen, gleich lang, kein Signalwort („immer“, „nie“); die richtige Option steht nicht immer an erster Stelle (der Generator rotiert sie). Eine Übung darf ohne die Seite nicht lösbar sein.

## Figures

Karte: `KarteAnzeige` mit `src/data/europa-grundkarte.yaml` (Natural Earth 1:50m, 11° W–40° O, 35–60° N), `europa-gebiete.yaml` (grobe Schemata, Grenzen ungefähr), `europa-orte.yaml`; Stände je Zeitpunkt, `muster` 1–6 je Herrschaft; das Gebiet `papst` heißt „Gebiet des Papstes“ / „Territory of the pope“, Kürzel P. Zeitstrahl: `ZeitstrahlAnzeige` am Kapitelanfang; die neue Vorlage (G-01 aus `konzepte/komponenten/G-01/`) zeigt unter dem Balken einen vergrößerten Ausschnitt mit den Ereignissen, Titel über `texte.ausschnitt` („Ausschnitt“ / „Close-up“). Küsten: Natural Earth (gemeinfrei) über world-atlas 2.0.2 (ISC), als Quelle in `src/app.yaml` genannt. Bilder: Karten als eigene SVG in `src/images/` (`karl-karte-reich-768.svg`, `karl-karte-reich-800.svg`, `source: eigene Zeichnung`, `licence: CC0-1.0`, kein Text im SVG). Historische Bilder nur im Original (Urkunde, Gemälde, Buchmalerei, geliefert in lernapps/geschichte-frankenreich Branch `vorgaben` unter `bilder/`), mit Quellen-URL, Urheber und Lizenz am `figure`; keine gezeichnete historische Person. Fotos von dreidimensionalen Dingen (Münze) nur mit bekanntem Fotografen und Lizenz; sonst beschreibt der Text das Ding und verlinkt die Quelle (Karls Denar auf `regieren`). `alt` und Bildunterschrift in beiden Sprachen. Komponenten sind Kopien aus lernapps/app-templates (`konzepte/geschichte`), Herkunft im Dateikopf.

## Components

Die erste Seite mit einer Komponente erklärt, was man sieht und was man bedienen kann. Spätere Seiten nennen nur die Aufgabe. Neue Aufgaben setzen nicht voraus, dass man Punkte auf der Karte mit Namen erkennt: Auf schmalen Bildschirmen stehen die Ortsnamen nur unter der Karte.

| Name | Einführung | Bedienung | Begriffe | Beschriftungen |
|---|---|---|---|---|
| Zeitstrahl (`ZeitstrahlAnzeige`) | `wiederholung` | keine, nur lesen | Zeitstrahl, Epoche, Ausschnitt | „Maßstab: großer Zeitstrahl“, „Ausschnitt“, „Eingetragen:“, „Frühere Zeiten:“ |
| Karte (`KarteAnzeige`) | `voelkerwanderung` | Knöpfe je Zeitpunkt, Pfeiltasten | Karte, Gebiet, Kürzel, Ort (Punkt), dicker Rand und „neu“ | „Stand der Karte“, „Gebiete:“, „Orte:“, „neu“; Muster 1 = Frankenreich, 6 = Römisches und Oströmisches Reich, 5 = Gebiet des Papstes |
| Schemakarte (`labelled-figure`) | `karl-reich`, Aufgabe `karl-dazu` | keine, Kürzel mit Liste | Kürzel wie in der Karte | kurze Namen ohne Zusätze, Legende an |
| Quellenkärtchen (`table`) | `voelkerwanderung` | keine, nur lesen | Quelle, Überrest, Tradition | Spalten „Frage“, „Antwort“; sechs Fragen |

## Sources

Lernlandkarte; Einhard, Gregor von Tours, Reichsannalen, Liber Pontificalis, Alkuin, Widukind, Marcellinus Comes, jeweils in eigener Übersetzung und gekennzeichnet („sinngemäß und gekürzt“). Der Wortlaut der Stellen wurde nicht an den Originalausgaben geprüft; ein Fachprüfer prüft ihn. Nicht aufgenommen: Islam (#508), Lehnswesen (#510), Streit Kaiser und Papst (#511).

## Adding a chapter or round

1. Kompetenz aus der Karte wählen, Seite in `src/<kapitel>/` anlegen, in `chapter.yaml` unter `pages` und in `src/app.yaml` unter `chapters` eintragen.
2. `scope` auf der neuen Seite schreiben, `scope` in `src/app.yaml` prüfen; am Kapitelende `urteil` und die offene Aufgabe auf die letzte Seite setzen. Gleiche Abschnitts-ids; Grundkarte, Gebiete und Orte wiederverwenden, neue Gebiete in `europa-gebiete.yaml` ergänzen.
3. Quellen mit Kärtchen; Übungen aus den Mustern; Deutsch und Englisch vollständig.
4. `npx vp check --fix`, `npx --no -- lernapps check`, Commit.

## Rules learned from mistakes

None yet.
