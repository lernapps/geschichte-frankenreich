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

Jede Seite hat Abschnitte `einstieg`, `erklaerung`, bei Quellen `quelle` (oder `quellen`), dann `uebung`; die letzte Seite eines Kapitels hat `urteil` zur Leitfrage, die letzte Seite der App `gegenwart`. Kapitel 1 beginnt auf `wiederholung` mit Leitfrage und Zeitstrahl, Kapitel 2 auf `karl-reich`. Jede Seite hat mindestens vier Übungen verschiedener Art. Texte: Deutsch in einfacher Sprache („du“), Englisch in plain English („you“), jede Seite gleiche Struktur in beiden Sprachen.

## Terminology

Begriffe: Völkerwanderung, Frankenreich, Merowinger, Karolinger, Hausmeier, Mark, Pfalz, Graf, Königsbote, Kaiser, Heiliges Römisches Reich (je einmal als `definition` im Glossar, auf den anderen Seiten im Text erklärt). Vermieden: „Untergang Roms“ als Stichtag. Jahre: „476“, „um 500“; ohne „n. Chr.“, wo klar. Quellenkärtchen: `table` mit den sechs Fragen Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?.

## Exercise patterns

- Reihenfolge: `ordering` ohne Zahlen in den Optionen; Zahlen in der Erklärung. Beispiel `chlodwig-reihenfolge`.
- Jahre: `number` mit Rechnung in der Erklärung. Beispiel `voelker-jahre`.
- Zuordnen: `matching` (Volk – Gebiet, Stimme – Sicht). Beispiel `kaiser-sicht`.
- Quelle: `single-choice` zur Absicht und Zeit einer Quelle. Beispiel `chlodwig-quelle`.
- Belege und Urteil: `multiple-choice` mit Belegen, `single-choice` für die Urteilsart. Beispiel `gross-urteil-belege`.
- Kartenvergleich: `number` mit zwei Karten als `labelled-figure` im `material` (Legende an). Beispiel `karl-dazu`.
Falsche Optionen sind typische Fehlvorstellungen, gleich lang, kein Signalwort („immer“, „nie“); die richtige Option steht nicht immer an erster Stelle (der Generator rotiert sie). Eine Übung darf ohne die Seite nicht lösbar sein.

## Figures

Karte: `KarteAnzeige` mit `src/data/europa-grundkarte.yaml` (Natural Earth 1:50m, 11° W–40° O, 35–60° N), `europa-gebiete.yaml` (grobe Schemata, Grenzen ungefähr), `europa-orte.yaml`; Stände je Zeitpunkt, `muster` 1–6 je Herrschaft. Zeitstrahl: `ZeitstrahlAnzeige` am Kapitelanfang. Küsten: Natural Earth (gemeinfrei) über world-atlas 2.0.2 (ISC), als Quelle in `src/app.yaml` genannt. Bilder: Karten als eigene SVG in `src/images/` (`karl-karte-reich-768.svg`, `karl-karte-reich-800.svg`, `source: eigene Zeichnung`, `licence: CC0-1.0`, kein Text im SVG). Historische Bilder nur im Original (Urkunde, Münze, Gemälde, Buchmalerei, geliefert in lernapps/geschichte-frankenreich Branch `vorgaben` unter `bilder/`), mit Quellen-URL, Urheber und Lizenz am `figure`; keine gezeichnete historische Person. `alt` und Bildunterschrift in beiden Sprachen. Komponenten sind Kopien aus lernapps/app-templates (`konzepte/geschichte`), Herkunft im Dateikopf.

## Sources

Lernlandkarte; Einhard, Gregor von Tours, Reichsannalen, Liber Pontificalis, Alkuin, Widukind, Marcellinus Comes, jeweils in eigener Übersetzung und gekennzeichnet („sinngemäß und gekürzt“). Der Wortlaut der Stellen wurde nicht an den Originalausgaben geprüft; ein Fachprüfer prüft ihn. Nicht aufgenommen: Islam (#508), Lehnswesen (#510), Streit Kaiser und Papst (#511).

## Adding a chapter or round

1. Kompetenz aus der Karte wählen, Seite in `src/<kapitel>/` anlegen, in `chapter.yaml` unter `pages` und in `src/app.yaml` unter `chapters` eintragen.
2. Gleiche Abschnitts-ids; Grundkarte, Gebiete und Orte wiederverwenden, neue Gebiete in `europa-gebiete.yaml` ergänzen.
3. Quellen mit Kärtchen; Übungen aus den Mustern; Deutsch und Englisch vollständig.
4. `npx vp check --fix`, `npx --no -- lernapps check`, Commit.

## Rules learned from mistakes

None yet.
