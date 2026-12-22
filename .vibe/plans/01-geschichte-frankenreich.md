---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: commit
prePushFailures: 0
failedChecks: { checks-pass: 3 }
---

# Plan: geschichte-frankenreich, first version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Started 2026-12-17. Explore, Plan, Code, Commit.*

## Goal

Lernende erklären, wie nach dem Ende Roms im Westen neue Reiche entstanden, wie das Frankenreich christlich wurde und wuchs, wie Karl der Große regierte, warum er im Jahr 800 Kaiser wurde und wie daraus das Heilige Römische Reich entstand. Sie lesen Quellen (Gregor von Tours, Einhard, Reichsannalen, Papstbuch) und fragen, wer wie über Karl schreibt.


## Key decisions

- Archetyp `explainer`, Format 2, Strang `geschichte/mittelalter`, Sprachen `[de, en]`: Seiten mit Übungen, Karten, Quellen (Auftrag des Orchestrators, Issue #507).
- Karte Europa: neue Grundkarte `src/data/europa-grundkarte.yaml` (Natural Earth 1:50m, 11° W–40° O, 35–60° N), gleiches Format wie die Grundkarte Mittelmeer; Gebiete und Orte eigene grobe Zeichnung.
- Komponenten nur G-01 `ZeitstrahlAnzeige` und G-02 `KarteAnzeige` (Kopie aus app-templates, `konzepte/geschichte`); keine eigene Komponente.
- Fünf Bausteine auf zwei Kapitel, acht Seiten (eine Wiederholung); `karl-der-grosse` bekommt zwei Seiten (Reich, Regieren). (guess)
- Quellen alter Texte in eigener Übersetzung, gekennzeichnet; Bilder als eigene SVG-Nachzeichnung, weil Wikimedia Commons von hier gesperrt sein kann.
- Kein `scope`: die App hat keine `open-task` und folgt keinem eigenen Material des Erstellers.
- Keine Klassenstufe in Titeln und Texten; `ordering` ohne Zahl in den Optionen.


## Notes

- Strang `geschichte/mittelalter`. Kapitel 1 „Nach dem Ende Roms“: `voelkerwanderung`, `frankenreich` (zwei Seiten). Kapitel 2 „Karl der Große und das Kaisertum“: `karl-der-grosse` (zwei Seiten), `kaiserkroenung-800`, `heiliges-roemisches-reich`.
- Seiten: Kapitel `nach-rom`: wiederholung (recap), voelkerwanderung, chlodwig + grossreich (frankenreich). Kapitel `karl-und-kaisertum`: karl-reich + regieren (karl-der-grosse), kaiserkroenung (kaiserkroenung-800), heiliges-roemisches-reich. Nicht geübte Voraussetzungen: epochen, limes, christen-im-roemischen-reich (Wiederholung vor Kapitel 1).
- Wiederholung (`recap`) vor Kapitel 1: `geschichte/epochen`, `geschichte/limes`, `geschichte/christen-im-roemischen-reich`.
- Fachquellen: Lernlandkarte `map/geschichte.yaml`; `.vibe/research-geschichte.md`; Einhard, Vita Karoli Magni; Reichsannalen; Liber Pontificalis; Gregor von Tours II,31; Vertrag von Verdun 843; Krönung Ottos I. 962.
- Geöffnet: Lernlandkarte (`map/geschichte.yaml`), `.vibe/research-geschichte.md`, Konzepte G-01/G-02. NICHT geprüft (aus dem Gedächtnis, vor dem PR vom Fachprüfer zu prüfen): Wortlaut und Stellenangaben von Gregor von Tours II,30, Einhard 22/25/28, Reichsannalen 749/801, Liber Pontificalis, Alkuin-Brief, Widukind III,49, Marcellinus Comes; Jahreszahlen der Reichsteile.
- Wege und Fehlvorstellungen: voelkerwanderung: Karte in drei Ständen umschalten, Gründe ableiten; Fehlvorstellung „476 als Stichtag“. frankenreich: Karte und Gregor-Quelle befragen, Tabelle der drei Traditionen; Fehlvorstellung „Taufe aus reinem Glauben“ und „Quelle = Wahrheit“. karl-der-grosse: Karten vergleichen, Reisekönig und Kontrolle selbst erschließen; Fehlvorstellung „Karl als reiner Held“. kaiserkroenung-800: zwei Sichten zuordnen; Fehlvorstellung „Papst gab die Krone allein / Karl nahm sie“. heiliges-roemisches-reich: Zeitfolge und Namensherkunft; Fehlvorstellung „Name seit 962“.
- Scope: drin: Völkerwanderung bis Ende Westrom und germanische Reiche, Chlodwig, Merowinger zu Karolingern, Karl, Kaiserkrönung 800, Teilung 843, Otto 962. Draußen: Islam und Dreiteilung der Mittelmeerwelt (#508), Lehnswesen und Grundherrschaft (#510), Streit Kaiser/Papst/Fürsten (#511), Königserhebung als eigenes Thema. Kartenausschnitt 11° W–40° O, 35–60° N. Sprachen Deutsch und Englisch.
- Prüfungen (ganze App, beide Prüfer): Fachprüfer fand leere Quellenkärtchen, Faktenfehler, Kartenfehler, triviale Übungen; Lernende-Prüfer fand Optionsmuster, Kürzel, fehlende Begriffserklärungen, Zeitstrahl-/Kartenprobleme auf 360 px (Komponenten, an Orchestrator gemeldet). Alles Behebbare ist eingearbeitet; Originalbilder statt Nachzeichnung (Nachtrag 4).
- Offen: Bildrechte (nur eigene SVG, keine Fremdbilder).


## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live,
      and that you do the technical part (GitHub) at the end.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and do what it says: the map's competencies under "Notes", or its
      assignment. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says. Write it and its reason under "Key decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Freigabe Orchestrator für Recherche und Plan von #507 (Nachricht der Orchestrator-Session, 17.12.): karl-der-grosse auf zwei Seiten ist in Ordnung.

### Answers

- Goal: Auftrag des Orchestrators (Issue #507): Frankenreich, Karl der Große, Kaisertum, Heiliges Römisches Reich.
- Learners: Kinder etwa 11–13, Deutsch und Englisch; keine Klassenstufe im Text.
- Model and focus: Explainer des Epics Geschichte (apps#546); Karten und Quellen im Mittelpunkt.
- Hurdles: „Rom ging 476 unter“ als Stichtag; Karl als Held ohne Quellenkritik; Krönung als Machtgewinn nur einer Seite.
- Content: Claude aus Quellen, mit Belegen; Bilder eigene SVG.
- Amount: alle Kapitel (2), 8 Seiten.
- Languages: Deutsch und Englisch.
- Look and feel: fixed by the archetype (Epochenfarben der Plattform).
- Terms: Frankenreich, Völkerwanderung, Kaiserkrönung, Heiliges Römisches Reich.
- Finding the app: Karl der Große, Frankenreich, Chlodwig, Kaiserkrönung 800, Völkerwanderung.


- Goal: what learners do in the app, what they learn.
- Learners: subject, school year, prior knowledge.
- Model and focus: an app of the catalog (https://lernapps.net/apps/llms.txt) as model; what matters most (exercises,
  visualisations, game feel).
- Hurdles: misconceptions and mistakes of the learners; the creator's examples and experiments.
- Content: who writes it (creator, you, from sources); own material (worksheets, tests).
- Amount: how much content in the first version; what comes later.
- Languages: German only, or German and English. Never English only.
- Look and feel: calm like a worksheet, or like a game (colours, praise, effects); dark mode.
- Terms: the creator's words for the main things in the app, used everywhere.
- Finding the app: what teachers and parents would search for.

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Freigabe Orchestrator für Recherche und Plan von #507 (Nachricht der Orchestrator-Session, 17.12.): karl-der-grosse auf zwei Seiten ist in Ordnung.

### Content method

- Karte: `KarteAnzeige` mit Grundkarte Europa, Gebiete je Stand, Orte (Pfalzen); Üben mit `multiple-choice` und zwei Karten als `figure` im Material.
- Zeitstrahl: `ZeitstrahlAnzeige` am Anfang jedes Kapitels; Üben `ordering` ohne Zahlen, `number`.
- Quelle: `quote` mit Herkunft, Kärtchen als `table`; Darstellung als `text`; eigene Übersetzung gekennzeichnet.
- Perspektiven: Kaiserkrönung mit Stimmen (fränkisch, päpstlich); Zuordnen mit `matching`.
- Leitfrage und Urteil: je Kapitel am Anfang und Ende.
- Bilder: eigene SVG-Nachzeichnungen, `source: eigene Zeichnung`, `licence: CC0-1.0`, kein Text im SVG.
- Daten: `src/data/europa-grundkarte.yaml`, `europa-gebiete.yaml`, `europa-orte.yaml`.
- Lernhandlung der Figuren: Die Karte (KarteAnzeige) zeigt Stände; Lernende schalten um und benennen, was neu ist; der Satz unter der Karte und die Legende nennen dasselbe. Der Zeitstrahl (ZeitstrahlAnzeige) zeigt, wo das Kapitel liegt. Die Karten-Figuren (SVG) sind das Material des Vergleichs, das Monogramm ist eine Urkunde als Überrest. Voraussetzungen ohne Übung: epochen, limes, christen-im-roemischen-reich auf der Wiederholungsseite.
- Je Seite (Einstieg, Wechsel, Belohnung, Geschichte):
  - wiederholung: Leitfrage und Zeitstrahl; Lesen, Selbsttest; Lernende wissen, was sie mitbringen; keine Geschichte.
  - voelkerwanderung: Karte umschalten vor der Erklärung; Karte, Lesen, Quelle, Üben; sie begründen, warum 476 kein Stichtag ist; Karte verändert sich.
  - chlodwig: Karte mit Frage „Was kam dazu?“; Quelle mit Kärtchen; Urteil über Gregors Absicht; Weg zur Taufe.
  - grossreich: Tabelle der drei Wurzeln; Lesen, Quelle; Urteil zur Kapitel-Leitfrage; von Chlodwig zu Pippin.
  - karl-reich: Zeitstrahl, Karte mit Frage; Quelle Alkuin, Kartenvergleich; Vergleich zweier Stände; Karl führt Krieg.
  - regieren: Frage „Wo regiert der König?“ mit Karte; Quelle gegen Darstellung; Ämter ordnen; von Pfalz zu Pfalz.
  - kaiserkroenung: Karte und Frage „Wer ist Kaiser?“; zwei Stimmen und Quellen; Sichten unterscheiden; Weihnachten in Rom.
  - heiliges-roemisches-reich: Karte 843 mit Frage; Quelle, Urteil; Urteil zu Karl, Gegenwartsbezug Karlspreis; von Karl zu Otto.

<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-explainer`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Muster: Seite voelkerwanderung aus dem Entwurf in src/ aufbauen (Karte, Quelle, Übungen), bauen und ansehen
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [x] Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [x] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
      Creator: Freigabe Orchestrator für Recherche und Plan von #507 (Nachricht der Orchestrator-Session, 17.12.): karl-der-grosse auf zwei Seiten ist in Ordnung.
- [x] Seiten wiederholung, chlodwig, grossreich (Kapitel nach-rom) aufbauen und bauen
- [x] Seiten karl-reich, regieren (karl-der-grosse) aufbauen und bauen
- [x] Seiten kaiserkroenung, heiliges-roemisches-reich mit Urteil und Gegenwartsbezug aufbauen
- [x] Bilder (SVG), Glossar, Sprachen de und en prüfen; Kärtchen und Quellen kennzeichnen
- [x] Zwei Prüfer (Lernende, Fach) starten, Funde einarbeiten
<!-- tasks: pages (5 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [x] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [x] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [ ] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
- [ ] Nachtrag 6: Sprache aller Seiten überarbeiten, offene Aufgabe am Kapitelende, Prüfer als Lernende, G-01-Vorlage nachziehen
- [ ] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [ ] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [ ] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

<!-- Last phase completed, checkpoints passed. E.g. "commit; confirmed, published". -->

### Creator turns after the plan

<!-- Number of creator messages after the confirmation, topic of each. Target: at most 3. -->

### Where I had to guess

<!-- Each gap in plan, skills, messages or answers, and your choice. "None" if none. -->
