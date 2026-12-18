from dsl import *

def p0():
    return page(("Das brauchst du hier", "What you need here"),
      ("Wiederholung zu Epochen, Limes und frühem Christentum, bevor es um Völkerwanderung und Frankenreich geht.", "A reminder of periods, the limes and early Christianity before we turn to the Migration Period and the Frankish kingdom."), None,
      [sec("wiederholung", "Kannst du das schon?", "Can you do this already?",
        text("""**Leitfrage dieses Kapitels: Was blieb vom Römischen Reich, als es im Westen zerfiel, und wer führte es weiter?**

Der Zeitstrahl zeigt, wo wir sind: Das Mittelalter beginnt. Davor stehen die Explainer über Ägypten, Griechenland und Rom.""",
"""**Key question of this chapter: What was left of the Roman Empire when it fell apart in the west, and who carried it on?**

The timeline shows where we are: the Middle Ages begin. Before it come the explainers on Egypt, Greece and Rome."""),
        zeitstrahl(("Nach dem Ende Roms", "After the end of Rome"), 375, 751, [("Ende des Weströmischen Reiches", "End of the Western Roman Empire", 476), ("Taufe Chlodwigs", "Baptism of Clovis", 500)],
          "Zeitstrahl: Das Kapitel „Nach dem Ende Roms“ reicht von 375 bis 751 und liegt am Anfang des Mittelalters, nach Ägypten, Griechenland und Rom.",
          "Timeline: the chapter “After the end of Rome” runs from 375 to 751 and lies at the start of the Middle Ages, after Egypt, Greece and Rome.",
          "Zeitstrahl mit vier Epochen. Hervorgehoben ist der Abschnitt von 375 bis 751 am Anfang des Mittelalters. Eingetragen sind 476 (Ende des Weströmischen Reiches) und um 500 (Taufe Chlodwigs). Davor: Ägypten, Griechenland und Rom.",
          "Timeline with four periods. The section from 375 to 751 at the start of the Middle Ages is marked. Marked: 476 (end of the Western Roman Empire) and about 500 (baptism of Clovis). Before it: Egypt, Greece and Rome."),
        text("""Drei Dinge brauchst du für dieses Kapitel:

- **Epochen** (Epochen der Geschichte): Ich kann die Epochen Urgeschichte, Antike, Mittelalter und Neuzeit in die richtige Reihenfolge bringen und ungefähr datieren. Das Mittelalter beginnt um 500.
- **Limes** (Limes: Römer und Germanen): Ich kann erklären, was der Limes war und wie Römer und Germanen an dieser Grenze zusammenlebten und Handel trieben.
- **Christen im Römischen Reich**: Ich kann beschreiben, wie die Christen im Römischen Reich erst verfolgt wurden und das Christentum dann Staatsreligion wurde.""",
"""You need three things for this chapter:

- **Periods** (Historical periods): I can put the periods Prehistory, Ancient times, the Middle Ages and Modern times in order and date them roughly. The Middle Ages begin about AD 500.
- **Limes** (The Roman frontier): I can explain what the limes was and how Romans and Germanic peoples lived and traded together at this frontier.
- **Christians in the Roman Empire**: I can describe how Christians were first persecuted in the Roman Empire and how Christianity then became the state religion."""),
        {"type": "self-test", "question": T("Der Limes war die Grenze des Römischen Reiches. Wer lebte auf der anderen Seite?", "The limes was the frontier of the Roman Empire. Who lived on the other side?"),
         "options": [opt("Germanische Stämme, die oft mit den Römern Handel trieben", "Germanic tribes that often traded with the Romans", True, "Richtig: An der Grenze gab es Handel, aber auch Kämpfe.", "Right: there was trade at the frontier, but also fighting."),
                     opt("Nur Wüste, es lebte dort niemand", "Only desert, nobody lived there", False, "Nördlich des Limes lebten viele Menschen, die Römer nannten sie Germanen.", "Many people lived north of the limes. The Romans called them Germani."),
                     opt("Die Griechen", "The Greeks", False, "Die Griechen lebten im Osten und im Süden, nicht jenseits des Limes im Norden.", "The Greeks lived in the east and south, not beyond the limes in the north.")],
         "right": T("Gut. Dann kannst du weiterlesen.", "Good. Then you can read on."), "wrong": T("Lies noch einmal bei „Limes: Römer und Germanen“ nach.", "Read “The Roman frontier (limes)” again.")}
      )], recap=["geschichte/epochen", "geschichte/limes", "geschichte/christen-im-roemischen-reich"])

def p1():
    quelle_kaertchen = card("Quellenkärtchen zu Marcellinus Comes", "Source card for Marcellinus Comes", [
      T("Ein Satz aus einer Chronik: Mit dem letzten Kaiser des Westens ging das Westreich unter.", "A sentence from a chronicle: with the last emperor of the west, the Western Empire came to an end."),
      T("Marcellinus Comes, ein Beamter und Geschichtsschreiber in Konstantinopel", "Marcellinus Comes, an official and historian in Constantinople"),
      T("um 518, also etwa 40 Jahre nach den Ereignissen", "about 518, around 40 years after the events"),
      T("Für Leser im Oströmischen Reich", "For readers in the Eastern Roman Empire"),
      T("Er wollte die Geschichte des Reiches von Konstantinopel aus ordnen. Für ihn war das Kaisertum im Osten das eigentliche Römische Reich.", "He wanted to put the history of the empire in order from Constantinople. For him, the emperorship in the east was the real Roman Empire."),
      T("Tradition: absichtlich geschrieben, später und aus der Sicht des Ostens", "Intentional: written on purpose, later and from the point of view of the east")])
    return page(("Völkerwanderung: neue Reiche auf römischem Boden", "The Migration Period: new kingdoms on Roman soil"),
      ("Wie Völkerwanderung und das Ende des Weströmischen Reiches 476 zusammenhängen und warum sich der Übergang zum Mittelalter nicht an einem Jahr festmachen lässt.", "How the Migration Period and the end of the Western Roman Empire in 476 are linked, and why the move to the Middle Ages cannot be pinned to one year."), ["voelkerwanderung"],
      [sec("einstieg", "Die Karte verändert sich", "The map changes",
        text("""Nach dieser Seite kannst du erklären, wie die **Völkerwanderung** zum Ende des Weströmischen Reiches beitrug und warum man den Übergang zum Mittelalter nicht an einem Jahr festmachen kann. Die **Völkerwanderung** war die Zeit, in der viele Gruppen, vor allem Germanen, im Römischen Reich neue Wohnorte suchten und eigene Reiche gründeten.

Schalte die drei Stände der Karte um und achte darauf, wo das Römische Reich bleibt und welche neuen Gebiete entstehen.""",
"""After this page you can explain how the **Migration Period** helped to end the Western Roman Empire, and why the move to the Middle Ages cannot be pinned to one year. The **Migration Period** was the time when many groups, mostly Germanic peoples, looked for new homes inside the Roman Empire and founded kingdoms of their own.

Switch between the three stages of the map and watch where the Roman Empire stays and which new areas appear."""),
        karte("375", [
          ("375", "Um 375", "About 375", ["roemisch375", "germanen375", "goten375", "hunnen375"], ["konstantinopel"],
           "Um 375: Das Römische Reich reicht von Britannien bis Kleinasien. Im Norden leben Germanen und Goten, von Osten kommen die Hunnen.", "About 375: The Roman Empire reaches from Britain to Asia Minor. Germanic peoples and Goths live in the north, and the Huns come from the east.", None),
          ("450", "Um 450", "About 450", ["westrom450", "ostrom", "westgoten", "vandalen", "burgunder", "franken450", "angelsachsen", "hunnenreich"], ["rom", "karthago"],
           "Um 450: Im Westen entstehen Gebiete von Westgoten, Vandalen, Burgundern, Franken und Angelsachsen. Das Weströmische Reich ist kleiner geworden. Im Osten besteht das Reich weiter.", "About 450: In the west, areas of the Visigoths, Vandals, Burgundians, Franks and Anglo-Saxons appear. The Western Roman Empire has become smaller. In the east the empire goes on.", None),
          ("500", "Um 500", "About 500", ["ostrom", "westgoten", "vandalen", "burgunder", "salier481", "angelsachsen", "ostgoten"], ["rom", "konstantinopel"],
           "Um 500: Es gibt keinen Kaiser im Westen mehr. Ostgoten in Italien, Westgoten in Spanien, Vandalen in Nordafrika, Burgunder, Franken und Angelsachsen herrschen. Das Oströmische Reich besteht.", "About 500: There is no emperor in the west any more. Ostrogoths in Italy, Visigoths in Spain, Vandals in North Africa, Burgundians, Franks and Anglo-Saxons rule. The Eastern Roman Empire goes on.", None)],
          "Europakarte mit Römischem Reich und germanischen Reichen.", "Map of Europe with the Roman Empire and Germanic kingdoms.",
          "Karte Europas in drei Ständen. Um 375: Römisches Reich von Britannien bis Kleinasien; im Norden Germanen und Goten, im Osten Hunnen. Um 450: Weströmisches Reich kleiner, Reiche der Westgoten, Vandalen, Burgunder, Franken und Angelsachsen, Hunnenreich in Pannonien, Oströmisches Reich. Um 500: kein Kaiser im Westen; Ostgoten in Italien, Westgoten in Spanien, Vandalen in Nordafrika, Burgunder, Franken, Angelsachsen, Oströmisches Reich.",
          "Map of Europe in three stages. About 375: Roman Empire from Britain to Asia Minor; Germanic peoples and Goths in the north, Huns in the east. About 450: smaller Western Roman Empire, kingdoms of the Visigoths, Vandals, Burgundians, Franks and Anglo-Saxons, Hunnic empire in Pannonia, Eastern Roman Empire. About 500: no emperor in the west; Ostrogoths in Italy, Visigoths in Spain, Vandals in North Africa, Burgundians, Franks, Anglo-Saxons, Eastern Roman Empire."),
        tf("voelker-ein-reich", "Um 500 gab es im Westen noch einen römischen Kaiser, der über ganz Italien, Gallien und Spanien herrschte.", "About 500 there was still a Roman emperor in the west who ruled all of Italy, Gaul and Spain.", False,
           "Falsch: Um 500 herrschten im Westen germanische Könige in eigenen Reichen. Nur im Osten gab es weiter einen Kaiser.", "False: about 500 Germanic kings ruled in kingdoms of their own in the west. Only the east still had an emperor.")),
       sec("erklaerung", "Was geschah?", "What happened?",
        text("""Die Völkerwanderung hatte viele Gründe. Als um 375 die **Hunnen**, Reiter aus dem Osten, auf die Goten stießen, flohen diese Richtung Römisches Reich. Die Römer ließen Gruppen ins Land, brauchten sie als Soldaten und stritten oft mit ihnen. Im Jahr 410 plünderten Westgoten sogar Rom. Das Reich war zu groß, die Grenzen zu lang, der Kaiser im Westen zu schwach.

Im Jahr 476 setzte der Heerführer Odoaker den letzten Kaiser im Westen, den Jungen Romulus Augustulus, ab. Er schickte die Zeichen der Kaiserwürde nach Konstantinopel, wo noch ein Kaiser herrschte. Um 490 zog Theoderich, der König der **Ostgoten**, nach Italien und regierte dort.""",
"""The Migration Period had many causes. When the **Huns**, riders from the east, met the Goths about 375, the Goths fled towards the Roman Empire. The Romans let groups in, needed them as soldiers and often quarrelled with them. In 410 Visigoths even plundered Rome. The empire was too large, its borders too long, and the emperor in the west too weak.

In 476 the general Odoaker removed the last emperor in the west, the boy Romulus Augustulus. He sent the signs of imperial rank to Constantinople, where an emperor still ruled. About 490 Theoderic, king of the **Ostrogoths**, marched into Italy and ruled there."""),
        defn("Völkerwanderung", "Migration Period", "Die Zeit, in der vor allem Germanen und andere Gruppen in das Römische Reich zogen und dort eigene Reiche gründeten.", "The time when mainly Germanic peoples and other groups moved into the Roman Empire and founded kingdoms of their own there."),
        text("""Das Jahr 476 gilt oft als **Ende des Weströmischen Reiches**. Aber niemand merkte damals, dass ein neues Zeitalter anfing. Viele Römer lebten weiter wie zuvor, sprachen Latein und gingen in die Kirche. Germanische Könige regierten mit römischen Beamten. Das Oströmische Reich mit Konstantinopel bestand noch fast tausend Jahre. Darum ist der Übergang eher ein langer Weg als ein einzelnes Jahr.""",
"""The year 476 is often seen as the **end of the Western Roman Empire**. But nobody at the time noticed that a new age was beginning. Many Romans went on living as before, spoke Latin and went to church. Germanic kings ruled with Roman officials. The Eastern Roman Empire with Constantinople lasted for almost a thousand years more. So the change is more a long road than a single year.""")),
       sec("quelle", "Eine Quelle zum Jahr 476", "A source on the year 476",
        quote("Mit diesem Augustulus ging das westliche Reich des römischen Volkes unter.", "With this Augustulus the western empire of the Roman people came to an end.",
              "Marcellinus Comes", "Chronik (zum Jahr 476)", "Chronicle (for the year 476)", "um 518", "about 518",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        quelle_kaertchen,
        text("""Beachte: Marcellinus schreibt aus Konstantinopel, rund 40 Jahre später. In Italien selbst regierte Odoaker weiter und hielt sich für den Vertreter des Kaisers im Osten. Das Jahr 476 ist ein Deutungsvorschlag, kein Ereignis, das jeder damals so erlebte.""",
"""Note: Marcellinus writes from Constantinople, about 40 years later. In Italy itself Odoaker went on ruling and saw himself as the representative of the emperor in the east. The year 476 is a suggestion for interpreting events, not something that everybody experienced this way at the time.""")),
       sec("uebung", "Üben", "Practise",
        sc("voelker-nicht-ein-jahr", "Warum lässt sich der Beginn des Mittelalters nicht an einem Jahr festmachen?", "Why can the beginning of the Middle Ages not be pinned to one year?",
           [opt("Das Leben vieler Menschen änderte sich nur langsam, und im Osten bestand das Römische Reich weiter.", "Life changed only slowly for many people, and in the east the Roman Empire went on.", True, "Genau: Nach 476 gab es Römer, Latein und römische Beamte weiter, und der Kaiser in Konstantinopel herrschte noch.", "Exactly: after 476 there were still Romans, Latin and Roman officials, and the emperor in Constantinople still ruled."),
            opt("Weil niemand das Jahr 476 aufgeschrieben hat.", "Because nobody wrote down the year 476.", False, "Doch, es gibt Quellen zu 476. Aber sie zeigen, wie verschieden man das Ereignis deutete.", "Yes they did; there are sources for 476. But they show how differently people read the event."),
            opt("Weil es damals einen Kalender mit nur drei Monaten gab.", "Because there was a calendar with only three months then.", False, "Die Römer hatten einen Kalender mit zwölf Monaten, er ist die Grundlage unseres Kalenders.", "The Romans had a calendar of twelve months. It is the basis of our calendar."),
            opt("Weil die Germanen am selben Tag in ganz Europa angriffen.", "Because the Germanic peoples attacked all over Europe on the same day.", False, "Die Wanderungen dauerten Jahrhunderte und verliefen sehr verschieden.", "The migrations lasted centuries and went very differently.")],
           "Geschichte wird in Epochen eingeteilt, um zu ordnen. Die Grenzen sind Vorschläge von Historikern, die wirklichen Veränderungen dauerten lange.", "History is divided into periods to bring order. The borders are suggestions by historians; the real changes took a long time."),
        order("voelker-reihenfolge", "Bringe die Ereignisse in die richtige Reihenfolge, das Früheste zuerst.", "Put these events in the right order, the earliest first.",
           [("Die Hunnen drängen die Goten Richtung Römisches Reich", "The Huns push the Goths towards the Roman Empire"), ("Westgoten plündern Rom", "Visigoths plunder Rome"), ("Odoaker setzt den letzten Kaiser im Westen ab", "Odoaker removes the last emperor in the west"), ("Theoderich zieht mit seinen Ostgoten nach Italien", "Theoderic marches into Italy with his Ostrogoths")],
           "Zuerst die Hunnen um 375, dann die Plünderung Roms 410, dann 476 Odoaker, um 490 Theoderich.", "First the Huns about 375, then the plundering of Rome in 410, then Odoaker in 476, about 490 Theoderic."),
        match("voelker-reiche", "Welches Volk gründete sein Reich wo? Ordne zu.", "Which people founded its kingdom where? Match.",
           [(("Westgoten", "Visigoths"), ("Spanien und Südwestgallien", "Spain and south-west Gaul")), (("Vandalen", "Vandals"), ("Nordafrika", "North Africa")), (("Ostgoten", "Ostrogoths"), ("Italien", "Italy")), (("Angelsachsen", "Anglo-Saxons"), ("Britannien", "Britain"))],
           "Die Karte zeigt es: Westgoten im Westen, Vandalen jenseits des Meeres in Nordafrika, Ostgoten in Italien und Angelsachsen auf der Insel.", "The map shows it: Visigoths in the west, Vandals across the sea in North Africa, Ostrogoths in Italy and Anglo-Saxons on the island.",
           distractors=[("Island", "Iceland")]),
        num("voelker-jahre", "Die Hunnen stießen um 375 auf die Goten. 476 setzte Odoaker den letzten Kaiser ab. Wie viele Jahre liegen dazwischen?", "The Huns met the Goths about 375. In 476 Odoaker removed the last emperor. How many years lie between?", 101, 0,
           "476 minus 375 sind 101 Jahre. Die Völkerwanderung bis zum Ende des Westreichs dauerte also etwa ein Jahrhundert.", "476 minus 375 is 101 years. So the Migration Period up to the end of the Western Empire lasted about a century.", unit=T("Jahre", "years"),
           mistakes=[(100, "Du hast ein Jahr zu wenig. Rechne genau 476 minus 375.", "You are one year short. Calculate exactly 476 minus 375."), (851, "Du hast gerechnet 476 plus 375. Du sollst abziehen.", "You added 476 and 375. You have to subtract.")]),
        mc("voelker-gruende", "Welche Dinge trugen zum Ende des Weströmischen Reiches bei? Wähle alle.", "Which things helped to end the Western Roman Empire? Choose all.",
           [opt("Gruppen zogen ins Reich, oft als Soldaten oder Flüchtlinge.", "Groups moved into the empire, often as soldiers or refugees.", True, "Ja, das schwächte die Ordnung im Reich.", "Yes, that weakened order in the empire."),
            opt("Die Grenzen waren sehr lang und schwer zu schützen.", "The borders were very long and hard to defend.", True, "Ja, das Heer konnte nicht überall sein.", "Yes, the army could not be everywhere."),
            opt("Der Kaiser im Westen war oft schwach, Heerführer hatten die Macht.", "The emperor in the west was often weak, and generals held the power.", True, "Ja, wie bei Odoaker.", "Yes, as with Odoaker."),
            opt("Die Franken hatten schon das ganze Reich erobert.", "The Franks had already conquered the whole empire.", False, "Nein, die Franken wuchsen erst danach zu einem Großreich.", "No, the Franks grew into a large kingdom only later.")],
           "Mehrere Gründe wirkten zusammen. Eine einzelne Ursache gab es nicht.", "Several causes worked together. There was no single cause."))])
