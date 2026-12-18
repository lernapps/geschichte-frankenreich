from dsl import *

def p2():
    kc = card("Quellenkärtchen zu Gregor von Tours", "Source card for Gregory of Tours", [
      T("Zwei Stellen aus einer Geschichte der Franken: Chlodwigs Gebet vor der Schlacht und seine Taufe", "Two passages from a history of the Franks: Clovis's prayer before battle and his baptism"),
      T("Gregor, Bischof von Tours in Gallien", "Gregory, bishop of Tours in Gaul"),
      T("um 590, etwa 80 Jahre nach Chlodwigs Taufe", "about 590, around 80 years after Clovis's baptism"),
      T("Für Geistliche und gebildete Leser im Frankenreich", "For clergy and educated readers in the Frankish kingdom"),
      T("Gregor wollte zeigen, dass Gott dem rechtgläubigen Chlodwig half. Er war selbst Bischof.", "Gregory wanted to show that God helped the orthodox Clovis. He was a bishop himself."),
      T("Tradition: absichtlich geschrieben, lange nach den Ereignissen", "Intentional: written on purpose, long after the events")])
    return page(("Chlodwig und die Taufe der Franken", "Clovis and the baptism of the Franks"),
      ("Wie Chlodwig die Franken zu einem Reich machte, sich taufen ließ und warum das ein Wendepunkt war; mit Gregor von Tours als Quelle.", "How Clovis made the Franks into one kingdom, had himself baptised and why this was a turning point; with Gregory of Tours as a source."), ["frankenreich"],
      [sec("einstieg", "Ein kleines Reich wird größer", "A small kingdom grows",
        text("""Nach dieser Seite kannst du beschreiben, wie Chlodwig sein Reich vergrößerte und warum seine Taufe um 500 so wichtig war. Die **Franken** waren ein germanisches Volk am Rhein und in Nordgallien (heute Frankreich und Belgien). Chlodwig war König der Salischen Franken, also eines Teils der Franken. Er gehörte zur Familie der **Merowinger**, die nach einem Vorfahren Merowech heißt.

Schalte die Stände der Karte um. Was kommt jedes Mal dazu?""",
"""After this page you can describe how Clovis enlarged his kingdom and why his baptism about 500 was so important. The **Franks** were a Germanic people on the Rhine and in northern Gaul (today France and Belgium). Clovis was king of the Salian Franks, one part of the Franks. He belonged to the family of the **Merovingians**, named after an ancestor, Merovech.

Switch between the stages of the map. What is added each time?"""),
        karte("481", [
          ("481", "481", "481", ["salier481", "syagrius"], ["tournai", "soissons"],
           "481: Chlodwig wird König der Salischen Franken. Im Süden liegt noch ein römisches Restreich unter Syagrius.", "481: Clovis becomes king of the Salian Franks. To the south lies a Roman remnant under Syagrius.", (-6, 12, 42, 54)),
          ("500", "Um 500", "About 500", ["salier481", "nordgallien", "alemannen"], ["tournai", "soissons", "reims", "zuelpich"],
           "Um 500: Chlodwig hat Syagrius besiegt (486) und Gebiete der Alemannen am Rhein gewonnen. Nach seiner Taufe in Reims sind die Franken seine Bundesgenossen in der Kirche.", "About 500: Clovis has defeated Syagrius (486) and won areas of the Alemanni on the Rhine. After his baptism at Reims, the Church stands with him.", (-6, 12, 42, 54)),
          ("511", "511", "511", ["salier481", "nordgallien", "alemannen", "aquitanien"], ["paris", "vouille", "toulouse"],
           "511: Chlodwig stirbt. Er hat die Westgoten bei Vouillé besiegt (507) und Aquitanien gewonnen. Paris ist sein Sitz.", "511: Clovis dies. He has defeated the Visigoths at Vouillé (507) and won Aquitaine. Paris is his seat.", (-6, 12, 42, 54))],
          "Karte von Nordgallien und dem Rhein mit dem wachsenden Frankenreich.", "Map of northern Gaul and the Rhine with the growing Frankish kingdom.",
          "Karte in drei Ständen. 481: Reich Chlodwigs um Tournai, südlich davon das römische Restreich des Syagrius. Um 500: Chlodwig hat Nordgallien und Teile Alemanniens gewonnen; Reims, Soissons, Zülpich. 511: dazu Aquitanien; Paris, Vouillé, Toulouse.",
          "Map in three stages. 481: kingdom of Clovis around Tournai, south of it the Roman remnant of Syagrius. About 500: Clovis has won northern Gaul and parts of Alemannia; Reims, Soissons, Zülpich. 511: Aquitaine added; Paris, Vouillé, Toulouse."),
        sc("chlodwig-zuwachs", "Was kam zwischen dem Stand um 500 und dem Stand 511 dazu?", "What was added between the stage about 500 and the stage 511?",
          [opt("Aquitanien im Südwesten", "Aquitaine in the south-west", True, "Ja, nach dem Sieg über die Westgoten bei Vouillé.", "Yes, after the victory over the Visigoths at Vouillé."),
           opt("Italien", "Italy", False, "Italien gehörte um 500 den Ostgoten, nicht den Franken.", "Italy belonged to the Ostrogoths about 500, not to the Franks."),
           opt("Britannien", "Britain", False, "Britannien gehörte nie zu Chlodwigs Reich.", "Britain never belonged to Clovis's kingdom.")],
          "Die Karte zeigt, dass das Reich nach Südwesten wuchs.", "The map shows that the kingdom grew to the south-west.")),
       sec("erklaerung", "Die Taufe", "The baptism",
        text("""Die meisten Germanen im Römischen Reich waren Christen einer anderen Richtung, den **Arianern**. Die Bevölkerung Galliens war aber **katholisch**, wie die römische Kirche. Chlodwig ließ sich um 500 katholisch taufen, wahrscheinlich in Reims durch Bischof Remigius. Seine Frau Chrodechild, eine Burgunderin, war schon katholisch. Chlodwig sicherte sich so die Unterstützung der Bischöfe und der römischen Bevölkerung. Sie kannten sich mit Verwaltung und Schrift aus.

Wann genau die Taufe war, wissen wir nicht: Die Forschung nennt Jahre zwischen 497 und 508. Darum schreibt man „um 500“.""",
"""Most Germanic peoples in the Roman Empire were Christians of another kind, the **Arians**. The people of Gaul, however, were **Catholic**, like the Church of Rome. About 500 Clovis had himself baptised as a Catholic, probably at Reims by Bishop Remigius. His wife Chrodechild, a Burgundian, was already Catholic. In this way Clovis won the support of the bishops and the Roman population. They knew about administration and writing.

We do not know exactly when the baptism was: scholars name years between 497 and 508. So we write “about 500”."""),
        defn("Merowinger", "Merovingians", "Die Königsfamilie der Franken von Chlodwig bis 751. Sie ist nach dem Ahnherrn Merowech benannt.", "The royal family of the Franks from Clovis to 751. It is named after the ancestor Merovech."),
        quote("Jesus Christus, von dem Chrodechild sagt, du seist der Sohn des lebendigen Gottes: Wenn du mir den Sieg über diese Feinde gibst, will ich an dich glauben und mich in deinem Namen taufen lassen. Denn ich habe meine Götter gerufen, und sie haben mir nicht geholfen.",
              "Jesus Christ, of whom Chrodechild says that you are the son of the living God: if you give me victory over these enemies, I will believe in you and be baptised in your name. For I have called on my gods, and they have not helped me.",
              "Gregor von Tours", "Zehn Bücher Geschichten, Buch 2, Kapitel 30", "Ten Books of Histories, book 2, chapter 30", "um 590", "about 590",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        kc),
       sec("quelle", "Was verrät uns Gregor?", "What does Gregory tell us?",
        text("""Gregor schreibt, Chlodwig habe im Kampf gegen die Alemannen so gebetet. Er habe gesiegt und sich danach taufen lassen. Das ist eine Geschichte mit Absicht: Sie zeigt, dass der christliche Gott stärker ist als die alten Götter. Gregor war Bischof und lebte 80 Jahre später. Sicher ist nur: Chlodwig wurde katholisch, und das war politisch klug. Ob er wirklich so gebetet hat, wissen wir nicht.""",
"""Gregory writes that Clovis prayed like this in the battle against the Alemanni. He won, he says, and had himself baptised afterwards. This is a story with a purpose: it shows that the Christian God is stronger than the old gods. Gregory was a bishop and lived 80 years later. Only this is sure: Clovis became Catholic, and it was a clever political move. We do not know whether he really prayed like this.""")),
       sec("uebung", "Üben", "Practise",
        order("chlodwig-reihenfolge", "Bringe die Ereignisse in die richtige Reihenfolge, das Früheste zuerst.", "Put these events in the right order, the earliest first.",
          [("Chlodwig wird König der Salischen Franken", "Clovis becomes king of the Salian Franks"), ("Chlodwig besiegt den Römer Syagrius", "Clovis defeats the Roman Syagrius"), ("Chlodwig lässt sich katholisch taufen", "Clovis has himself baptised as a Catholic"), ("Chlodwig besiegt die Westgoten bei Vouillé", "Clovis defeats the Visigoths at Vouillé")],
          "481 König, 486 Syagrius, um 500 Taufe, 507 Vouillé.", "481 king, 486 Syagrius, about 500 baptism, 507 Vouillé."),
        mc("chlodwig-gruende", "Warum war die Taufe für Chlodwig klug? Wähle alle Gründe.", "Why was the baptism a clever move for Clovis? Choose all reasons.",
          [opt("Die katholischen Bischöfe und die römische Bevölkerung Galliens unterstützten ihn.", "The Catholic bishops and the Roman population of Gaul supported him.", True, "Ja, sie waren für die Verwaltung wichtig.", "Yes, they were important for administration."),
           opt("Seine Frau Chrodechild war schon katholisch.", "His wife Chrodechild was already Catholic.", True, "Ja, sie drängte ihn laut Gregor zur Taufe.", "Yes, according to Gregory she urged him to be baptised."),
           opt("Der Papst zwang ihn mit einem Heer.", "The pope forced him with an army.", False, "Nein, der Papst hatte kein Heer in Gallien. Chlodwig entschied selbst.", "No, the pope had no army in Gaul. Clovis decided himself."),
           opt("Andere Germanenkönige waren Arianer, er hob sich von ihnen ab.", "Other Germanic kings were Arians, so he stood apart from them.", True, "Ja, so gewann er Verbündete im Kampf gegen sie.", "Yes, this won him allies against them.")],
          "Die Taufe sicherte Unterstützung. Sie war eine Entscheidung mit politischem Nutzen.", "The baptism secured support. It was a decision with political use."),
        sc("chlodwig-quelle", "Was sagt Gregors Text sicher über die Zeit Chlodwigs aus?", "What does Gregory's text tell us for sure about the time of Clovis?",
          [opt("Wie man sich 80 Jahre später in der Kirche die Taufe erzählte und was sie bedeuten sollte.", "How the baptism was told in the Church 80 years later and what it was meant to mean.", True, "Das lässt sich aus dem Text sicher sagen. Er zeigt die Sicht eines Bischofs.", "That can be said for sure from the text. It shows the view of a bishop."),
           opt("Genau die Worte, die Chlodwig vor der Schlacht sprach.", "The exact words Clovis said before the battle.", False, "Das wissen wir nicht. Gregor war nicht dabei und schrieb 80 Jahre später.", "We do not know that. Gregory was not there and wrote 80 years later."),
           opt("Dass Chlodwig 481 geboren wurde.", "That Clovis was born in 481.", False, "Davon steht nichts im Text.", "Nothing about this is in the text.")],
          "Eine Tradition sagt viel über die Absicht ihres Verfassers, aber nicht automatisch, wie es wirklich war.", "A source written on purpose says a lot about its author's aim, but not automatically how things really were."),
        num("chlodwig-jahre", "Chlodwig wurde 481 König und starb 511. Wie viele Jahre regierte er?", "Clovis became king in 481 and died in 511. How many years did he reign?", 30, 0,
          "511 minus 481 sind 30 Jahre.", "511 minus 481 is 30 years.", unit=T("Jahre", "years"),
          mistakes=[(992, "Du hast addiert. Du sollst 481 von 511 abziehen.", "You added. You have to subtract 481 from 511.")]),
        match("chlodwig-kaertchen", "Gregors Text ist eine Quelle. Ordne die Fragen des Kärtchens den Antworten zu.", "Gregory's text is a source. Match the questions of the card with the answers.",
          [(("Wer?", "Who?"), ("Gregor, Bischof von Tours", "Gregory, bishop of Tours")), (("Wann?", "When?"), ("um 590, etwa 80 Jahre später", "about 590, around 80 years later")), (("Warum?", "Why?"), ("Er wollte die Hilfe Gottes für den rechtgläubigen König zeigen.", "He wanted to show God's help for the orthodox king."))],
          "Das Kärtchen hilft zu fragen, wer schreibt, wann und mit welcher Absicht.", "The card helps you to ask who writes, when and with what aim."))])

def p3():
    kc = card("Quellenkärtchen zu den Reichsannalen", "Source card for the Royal Frankish Annals", [
      T("Ein Eintrag über die Anfrage beim Papst, ob Pippin König werden darf", "An entry on the request to the pope whether Pippin may become king"),
      T("Ein unbekannter Geistlicher am Hof der Karolinger", "An unknown clergyman at the court of the Carolingians"),
      T("um 800, über 50 Jahre nach den Ereignissen (überarbeitete Fassung)", "about 800, more than 50 years after the events (revised version)"),
      T("Für den Hof und die Geistlichen des Reiches", "For the court and the clergy of the kingdom"),
      T("Der Text soll zeigen, dass Pippin mit Segen des Papstes König wurde. Er rechtfertigt die Karolinger.", "The text is meant to show that Pippin became king with the pope's blessing. It justifies the Carolingians."),
      T("Tradition: absichtlich geschrieben, später und aus der Sicht der Sieger", "Intentional: written on purpose, later and from the point of view of the winners")])
    return page(("Vom Königreich zum Großreich", "From kingdom to large empire"),
      ("Wie aus Chlodwigs Königreich unter den Karolingern ein Großreich wurde und wie dabei römische, christliche und germanische Traditionen zusammenkamen.", "How the Carolingians turned Clovis's kingdom into a large empire and how Roman, Christian and Germanic traditions came together."), ["frankenreich"],
      [sec("einstieg", "Drei Wurzeln", "Three roots",
        text("""Nach dieser Seite kannst du beschreiben, wie das Frankenreich zu einem Großreich wurde und welche drei Traditionen es verband. Die Franken kamen aus einer germanischen Welt, sie übernahmen römische Einrichtungen in Gallien und wurden Christen. Das Frankenreich verband alles drei.""",
"""After this page you can describe how the Frankish kingdom became a large empire and which three traditions it combined. The Franks came from a Germanic world, took over Roman institutions in Gaul and became Christians. The Frankish kingdom combined all three."""),
        table("Drei Traditionen im Frankenreich", "Three traditions in the Frankish kingdom", [("Tradition", "Tradition"), ("Beispiel im Frankenreich", "Example in the Frankish kingdom")],
          [[("Römisch", "Roman"), ("Latein als Sprache von Kirche und Verwaltung; Bischofssitze in römischen Städten; römisches Recht für die römische Bevölkerung", "Latin as the language of Church and administration; bishops' seats in Roman towns; Roman law for the Roman population")],
           [("Christlich", "Christian"), ("Taufe des Königs, Bischöfe als Berater, Klöster und Mission", "baptism of the king, bishops as advisers, monasteries and mission")],
           [("Germanisch", "Germanic"), ("Der König als Heerführer, Gefolgsleute, Stammesrecht wie das Salische Gesetz", "the king as war leader, followers, tribal law such as the Salic Law")]]),
        text("""Die Franken waren also keine Römer und keine einfachen Germanen mehr. Sie waren etwas Neues.""", """So the Franks were no longer Romans and no longer simple Germanic peoples. They were something new."""),
        sc("gross-wurzeln", "Das Salische Gesetz hielt fest, wie die Franken Streit regelten. Zu welcher Wurzel gehört es?", "The Salic Law recorded how the Franks settled disputes. Which root does it belong to?",
          [opt("Zur germanischen Tradition", "The Germanic tradition", True, "Es hielt das Stammesrecht der Franken fest, aufgeschrieben auf Latein.", "It recorded the tribal law of the Franks, written down in Latin."),
           opt("Zur christlichen Tradition", "The Christian tradition", False, "Es regelt Buße und Streit, nicht den Glauben.", "It regulates compensation and disputes, not faith."),
           opt("Zur römischen Tradition", "The Roman tradition", False, "Es ist auf Latein geschrieben, enthält aber fränkisches Recht.", "It is written in Latin, but it contains Frankish law.")],
          "Das Beispiel zeigt die Mischung: germanisches Recht in lateinischer Schrift.", "The example shows the mixture: Germanic law in Latin writing.")),
       sec("erklaerung", "Von den Merowingern zu den Karolingern", "From the Merovingians to the Carolingians",
        text("""Nach Chlodwig teilten seine Nachfolger das Reich oft unter den Söhnen. Streit gab es viel. Mit der Zeit regierten in den Teilreichen nicht mehr die Könige, sondern ihre obersten Beamten, die **Hausmeier**. Einer von ihnen, Karl Martell, besiegte 732 ein Heer aus Spanien bei Tours und Poitiers. Sein Sohn Pippin wollte selbst König sein.

751 ließ sich Pippin zum König erheben, mit Zustimmung des Papstes. Der Papst brauchte Schutz vor den Langobarden in Italien. Der Heilige **Bonifatius** hatte als Missionar und Bischof die Kirche im Frankenreich gestärkt und eng an Rom gebunden. Pippin schützte den Papst und bekam dessen Segen. Die neue Königsfamilie heißt **Karolinger**, nach Karl Martell und später Karl dem Großen.""",
"""After Clovis, his successors often divided the kingdom among their sons. There was a lot of quarrelling. In time the kings no longer ruled in the divided kingdoms. Their chief officials, the **mayors of the palace**, did. One of them, Charles Martel, defeated an army from Spain at Tours and Poitiers in 732. His son Pippin wanted to be king himself.

In 751 Pippin had himself raised to be king, with the pope's agreement. The pope needed protection from the Lombards in Italy. Saint **Boniface**, as missionary and bishop, had strengthened the Church in the Frankish kingdom and tied it closely to Rome. Pippin protected the pope and got his blessing. The new royal family is called the **Carolingians**, after Charles Martel and later Charlemagne."""),
        defn("Hausmeier", "Mayor of the palace", "Der oberste Beamte am Hof der fränkischen Könige. Später hatte er die wirkliche Macht.", "The chief official at the court of the Frankish kings. Later he held the real power."),
        defn("Karolinger", "Carolingians", "Die Königsfamilie der Franken nach den Merowingern, von Pippin bis ins 10. Jahrhundert.", "The royal family of the Franks after the Merovingians, from Pippin into the 10th century."),
        quote("Der Papst ließ Pippin sagen, es sei besser, den König zu nennen, der die Macht habe, als den, der ohne königliche Macht bleibe.",
              "The pope sent word to Pippin that it was better to call the man king who held the power than the one who stayed without royal power.",
              "Reichsannalen (überarbeitete Fassung)", "Eintrag zum Jahr 749", "Entry for the year 749", "um 800", "about 800",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        kc),
       sec("uebung", "Üben", "Practise",
        match("gross-wurzeln-zuordnen", "Ordne jedes Beispiel der Tradition zu, aus der es kommt.", "Match each example to the tradition it comes from.",
          [(("Bischofssitz in einer römischen Stadt", "A bishop's seat in a Roman town"), ("römisch", "Roman")), (("Mission des Bonifatius", "The mission of Boniface"), ("christlich", "Christian")), (("König als Heerführer", "King as war leader"), ("germanisch", "Germanic"))],
          "Städte und Latein stammen aus dem Römischen Reich, Mission aus dem Christentum, der Heerkönig aus der germanischen Welt.", "Towns and Latin come from the Roman Empire, mission from Christianity, the war-king from the Germanic world."),
        order("gross-reihenfolge", "Bringe die Entwicklung in die richtige Reihenfolge, das Früheste zuerst.", "Put the development in the right order, the earliest first.",
          [("Chlodwig gründet das Frankenreich", "Clovis founds the Frankish kingdom"), ("Hausmeier führen die Regierung", "Mayors of the palace run the government"), ("Pippin wird König mit Zustimmung des Papstes", "Pippin becomes king with the pope's agreement")],
          "Erst Chlodwig (481), dann die Zeit der Hausmeier, dann Pippin (751).", "First Clovis (481), then the time of the mayors, then Pippin (751)."),
        num("gross-jahre", "Chlodwig wurde 481 König. Pippin wurde 751 König. Wie viele Jahre liegen dazwischen?", "Clovis became king in 481. Pippin became king in 751. How many years lie between?", 270, 0,
          "751 minus 481 sind 270 Jahre. Das Frankenreich bestand schon lange, als die Karolinger kamen.", "751 minus 481 is 270 years. The Frankish kingdom had existed for a long time when the Carolingians came.", unit=T("Jahre", "years")),
        sc("gross-quelle", "Die Reichsannalen erzählen, der Papst habe Pippins Königtum gutgeheißen. Warum ist Vorsicht nötig?", "The annals tell that the pope approved of Pippin's kingship. Why is care needed?",
          [opt("Der Text wurde später von Anhängern der Karolinger überarbeitet, um Pippin zu rechtfertigen.", "The text was revised later by supporters of the Carolingians to justify Pippin.", True, "Ja: Wer die Sieger sind, schreibt oft die Geschichte.", "Yes: the winners often write the history."),
           opt("Weil Pippin selbst den Text geschrieben hat.", "Because Pippin wrote the text himself.", False, "Das ist nicht überliefert. Verfasser war ein Geistlicher am Hof.", "That is not recorded. The author was a clergyman at the court."),
           opt("Weil Annalen immer erfunden sind.", "Because annals are always invented.", False, "Annalen enthalten viel Richtiges, aber sie haben eine Absicht.", "Annals contain much that is right, but they have an aim.")],
          "Eine Quelle ist nützlich, wenn man ihre Absicht kennt.", "A source is useful when you know its aim.")),
       sec("urteil", "Urteil zur Leitfrage", "Verdict on the key question",
        text("""Die Leitfrage lautete: **Was blieb vom Römischen Reich, als es im Westen zerfiel, und wer führte es weiter?**

Antwort: Viel blieb. Latein, Städte, Bischöfe und Verwaltungswissen lebten weiter. Die Franken führten es fort und verbanden es mit germanischem Recht und dem katholischen Glauben. Ein Reich wie das römische entstand nicht neu, aber die Franken machten sich zu Erben von Teilen davon.""",
"""The key question was: **What was left of the Roman Empire when it fell apart in the west, and who carried it on?**

Answer: a lot was left. Latin, towns, bishops and knowledge of administration lived on. The Franks carried it on and joined it with Germanic law and the Catholic faith. An empire like the Roman one did not appear again, but the Franks made themselves heirs of parts of it."""),
        mc("gross-urteil-belege", "Welche Belege stützen die Antwort „Vieles blieb erhalten“? Wähle alle.", "Which pieces of evidence support the answer “A lot was kept”? Choose all.",
          [opt("Latein blieb Sprache der Kirche und der Schrift.", "Latin stayed the language of the Church and of writing.", True, "Ja, auch Chlodwigs Hof benutzte römische Schreiber.", "Yes, Clovis's court also used Roman scribes."),
           opt("Bischöfe saßen weiter in den römischen Städten.", "Bishops kept sitting in the Roman towns.", True, "Ja, sie halfen bei der Verwaltung.", "Yes, they helped with administration."),
           opt("Das Weströmische Reich bestand unverändert weiter.", "The Western Roman Empire went on unchanged.", False, "Nein, der Kaiser im Westen war weg.", "No, the emperor in the west was gone.")],
          "Die Belege zeigen Kontinuität neben dem Bruch.", "The evidence shows continuity next to the break."),
        sc("gross-urteil-art", "Welche Antwort passt am besten zur Leitfrage?", "Which answer fits the key question best?",
          [opt("Das Römische Reich verschwand nicht ganz: Die Franken führten Teile fort und mischten sie mit Neuem.", "The Roman Empire did not vanish altogether: the Franks carried parts on and mixed them with new things.", True, "Das ist eine begründete Antwort mit Belegen.", "That is a reasoned answer with evidence."),
           opt("Das Römische Reich verschwand 476 spurlos.", "The Roman Empire vanished without a trace in 476.", False, "Dagegen sprechen Latein, Kirche und Städte.", "Latin, Church and towns speak against this."),
           opt("Die Römer eroberten die Franken zurück.", "The Romans conquered the Franks back.", False, "Das geschah nicht.", "That did not happen.")],
          "Ein Urteil nennt seine Gründe.", "A verdict gives its reasons."))])
