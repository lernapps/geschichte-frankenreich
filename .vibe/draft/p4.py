from dsl import *

def p4():
    return page(("Das Reich Karls des Großen wächst", "The empire of Charlemagne grows"),
      ("Wie Karl der Große sein Reich durch Kriege gegen Langobarden, Sachsen, Bayern und Awaren vergrößerte und was die Marken waren.", "How Charlemagne enlarged his empire by wars against the Lombards, Saxons, Bavarians and Avars, and what the marches were."), ["karl-der-grosse"],
      [sec("einstieg", "Ein Reich ohne Hauptstadt", "An empire without a capital",
        text("""**Leitfrage dieses Kapitels: War Karl wirklich „der Große“, und warum wurde er Kaiser?**

Der Zeitstrahl zeigt Karls Zeit: Er wurde 768 König und starb 814. Du siehst, dass sie mitten im frühen Mittelalter liegt.""",
"""**Key question of this chapter: Was Charlemagne really “the Great”, and why did he become emperor?**

The timeline shows Charlemagne's time: he became king in 768 and died in 814. You can see that it lies in the middle of the early Middle Ages."""),
        zeitstrahl(("Karl der Große", "Charlemagne"), 768, 962, [("Karl wird König", "Charles becomes king", 768), ("Kaiserkrönung Karls", "Coronation of Charles as emperor", 800), ("Otto I. wird Kaiser", "Otto I becomes emperor", 962)],
          "Zeitstrahl: Von Karls Königserhebung 768 bis zur Kaiserkrönung Ottos I. 962, im Mittelalter, nach Rom und dem Frankenreich.",
          "Timeline: from Charles becoming king in 768 to the imperial coronation of Otto I in 962, in the Middle Ages, after Rome and the Frankish kingdom.",
          "Zeitstrahl mit vier Epochen. Hervorgehoben ist der Abschnitt von 768 bis 962 im Mittelalter. Eingetragen: 768 Karl wird König, 800 Kaiserkrönung Karls, 962 Otto I. wird Kaiser.",
          "Timeline with four periods. The section from 768 to 962 in the Middle Ages is marked. Marked: 768 Charles becomes king, 800 coronation of Charles as emperor, 962 Otto I becomes emperor."),
        text("""Nach dieser Seite kannst du beschreiben, wie Karl sein Reich vergrößerte. **Karl der Große** (lateinisch Carolus Magnus) war ein König der Franken aus der Familie der Karolinger. Er führte fast sein ganzes Leben Kriege. Schalte die Stände der Karte um: Was kommt dazu?""",
"""After this page you can describe how Charles enlarged his empire. **Charlemagne** (Latin Carolus Magnus, “Charles the Great”) was a king of the Franks from the family of the Carolingians. He fought wars for almost his whole life. Switch between the stages of the map: what is added?"""),
        karte("768", [
          ("768", "768", "768", ["frk768", "sachsen", "bayern768", "langobarden", "papst", "byzanz800"], ["aachen", "pavia", "rom"],
           "768: Karl wird König (zuerst mit seinem Bruder Karlmann). Sachsen, Bayern und das Langobardenreich in Italien sind noch selbstständig. Der Papst hat ein Gebiet um Rom.", "768: Charles becomes king (at first together with his brother Carloman). Saxony, Bavaria and the Lombard kingdom in Italy are still independent. The pope has a territory around Rome.", (-6, 22, 40, 56)),
          ("774", "774", "774", ["frk768", "sachsen", "bayern768", "italien774", "papst", "byzanz800"], ["aachen", "pavia", "rom"],
           "774: Karl hat die Langobarden besiegt und ist selbst König in Pavia. Sachsen und Bayern sind noch frei.", "774: Charles has defeated the Lombards and is king in Pavia himself. Saxony and Bavaria are still free.", (-6, 22, 40, 56)),
          ("800", "800", "800", ["frk768", "sachsen-fr", "bayern-fr", "italien774", "awarenmark", "spanische-mark", "papst", "byzanz800"], ["aachen", "paderborn", "verden", "roncesvalles", "barcelona", "rom"],
           "800: Bayern ist fränkisch (788). Sachsen ist nach langen Kriegen unterworfen. Im Osten liegt die Awarenmark, im Südwesten die Spanische Mark.", "800: Bavaria is Frankish (788). Saxony is conquered after long wars. In the east lies the Avar March, in the south-west the Spanish March.", (-6, 22, 40, 56))],
          "Karte Europas mit dem Reich Karls des Großen in drei Ständen.", "Map of Europe with Charlemagne's empire in three stages.",
          "Karte in drei Ständen. 768: Frankenreich; Sachsen, Bayern, Langobardenreich und Kirchenstaat selbstständig. 774: Italien fränkisch. 800: dazu Sachsen, Bayern, Awarenmark und Spanische Mark.",
          "Map in three stages. 768: Frankish kingdom; Saxony, Bavaria, Lombard kingdom and papal territory independent. 774: Italy Frankish. 800: Saxony, Bavaria, the Avar March and the Spanish March added."),
        sc("karl-neu774", "Welches große Gebiet kam zwischen 768 und 774 zum Reich?", "Which large area was added to the empire between 768 and 774?",
          [opt("Das Langobardenreich in Italien", "The Lombard kingdom in Italy", True, "Ja, Karl eroberte es und wurde König der Langobarden.", "Yes, Charles conquered it and became king of the Lombards."),
           opt("Sachsen", "Saxony", False, "Sachsen kam erst nach vielen Kriegen dazu, bis 800.", "Saxony came only after many wars, by 800."),
           opt("Byzanz", "Byzantium", False, "Byzanz blieb ein eigenes Reich.", "Byzantium stayed an empire of its own.")],
          "Die Karte zeigt: Zuerst Italien, später Sachsen, Bayern und die Marken.", "The map shows: first Italy, later Saxony, Bavaria and the marches.")),
       sec("erklaerung", "Kriege und Marken", "Wars and marches",
        text("""Karl kämpfte vor allem gegen vier Gegner. 773 und 774 besiegte er die **Langobarden** in Italien, weil der Papst ihn um Hilfe gebeten hatte. Von 772 bis 804 kämpfte er gegen die Sachsen. Sie waren nicht getauft. Karl zwang viele zur Taufe, auch mit der Todesstrafe, und ließ 782 bei Verden viele Sachsen hinrichten. 788 setzte er den Herzog von Bayern ab. Zwischen 791 und 796 besiegte er die Awaren, ein Reitervolk an der Donau.

Gegen Feinde am Rand schützte Karl das Reich durch **Marken**, Grenzgebiete mit einem Markgrafen. Es gab sie zum Beispiel gegen die Awaren und gegen die Araber in Spanien.""",
"""Charles fought mainly four opponents. In 773 and 774 he defeated the **Lombards** in Italy because the pope had asked him for help. From 772 to 804 he fought the Saxons. They were not baptised. Charles forced many to be baptised, even by threatening death, and in 782 he had many Saxons executed at Verden. In 788 he deposed the duke of Bavaria. Between 791 and 796 he defeated the Avars, a people of horse riders on the Danube.

Against enemies on the edge, Charles protected the empire with **marches**, border areas ruled by a margrave. There were marches, for example, against the Avars and against the Arabs in Spain."""),
        defn("Mark", "March", "Ein Grenzgebiet des Reiches mit einem Markgrafen, der es verteidigte.", "A border area of the empire with a margrave who defended it."),
        quote("Der Glaube ist eine Sache des freien Willens, nicht des Zwanges. Einen Menschen kann man zur Taufe zwingen, aber nicht zum Glauben.",
              "Faith is a matter of free will, not of force. You can force a person to be baptised, but not to believe.",
              "Alkuin", "Brief an Karl den Großen", "Letter to Charlemagne", "um 796", "about 796",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        card("Quellenkärtchen zu Alkuins Brief", "Source card for Alcuin's letter", [
          T("Ein Brief mit einem Rat zur Mission bei Sachsen und Awaren", "A letter with advice on mission among Saxons and Avars"),
          T("Alkuin, ein gelehrter Mönch aus England am Hof Karls", "Alcuin, a learned monk from England at Charles's court"),
          T("um 796, mitten in den Kriegen", "about 796, in the middle of the wars"),
          T("Für Karl persönlich", "For Charles personally"),
          T("Alkuin wollte Karl überzeugen, den Glauben ohne Zwang zu verbreiten.", "Alcuin wanted to convince Charles to spread the faith without force."),
          T("Überrest: ein Brief an eine einzelne Person, nicht für spätere Leser geschrieben", "Unintentional: a letter to one person, not written for later readers")])),
       sec("uebung", "Üben", "Practise",
        order("karl-reihenfolge", "Bringe Karls Eroberungen in die richtige Reihenfolge, die früheste zuerst.", "Put Charles's conquests in the right order, the earliest first.",
          [("Karl besiegt die Langobarden in Italien", "Charles defeats the Lombards in Italy"), ("Karl setzt den Herzog von Bayern ab", "Charles deposes the duke of Bavaria"), ("Karl besiegt die Awaren an der Donau", "Charles defeats the Avars on the Danube")],
          "773/774 Langobarden, 788 Bayern, 791 bis 796 Awaren.", "773/774 Lombards, 788 Bavaria, 791 to 796 Avars."),
        num("karl-sachsenkriege", "Die Sachsenkriege dauerten von 772 bis 804. Wie viele Jahre waren das ungefähr?", "The Saxon wars lasted from 772 to 804. About how many years was that?", 32, 0,
          "804 minus 772 sind 32 Jahre. Karl brauchte mehr als drei Jahrzehnte, um Sachsen zu unterwerfen.", "804 minus 772 is 32 years. Charles needed more than three decades to conquer Saxony.", unit=T("Jahre", "years")),
        match("karl-gegner", "Welches Gebiet hängt mit welchem Ereignis zusammen? Ordne zu.", "Which area belongs to which event? Match.",
          [(("Italien", "Italy"), ("Der Papst bat um Hilfe gegen die Langobarden.", "The pope asked for help against the Lombards.")), (("Sachsen", "Saxony"), ("Über 30 Jahre Krieg und Zwangstaufen", "More than 30 years of war and forced baptisms")), (("Donau", "Danube"), ("Sieg über die reitenden Awaren", "Victory over the Avar horse riders"))],
          "Karl hatte verschiedene Gegner und verschiedene Gründe.", "Charles had different opponents and different reasons.",
          distractors=[("Rom wird Hauptstadt", "Rome becomes the capital")]),
        mc("karl-quelle", "Was zeigt Alkuins Brief? Wähle alle Aussagen, die stimmen.", "What does Alcuin's letter show? Choose all statements that are true.",
          [opt("Schon zu Karls Zeit hielten manche Zeitgenossen Zwangstaufen für falsch.", "Even in Charles's time some contemporaries thought forced baptisms were wrong.", True, "Ja, der Brief ist ein Beleg dafür.", "Yes, the letter is evidence of this."),
           opt("Alle Franken waren mit Karls Mission einverstanden.", "All Franks agreed with Charles's mission.", False, "Der Brief zeigt das Gegenteil.", "The letter shows the opposite."),
           opt("Der Brief stammt von einem Mann, der Karl nahestand.", "The letter comes from a man close to Charles.", True, "Ja, Alkuin lebte am Hof.", "Yes, Alcuin lived at the court.")],
          "Quellen zeigen, dass es verschiedene Sichten gab.", "Sources show that there were different views."),
        mc("karl-dazu", "Vergleiche die beiden Karten. Welche Gebiete gehören 800, aber nicht 768 zum Reich? Wähle alle.", "Compare the two maps. Which areas belong to the empire in 800 but not in 768? Choose all.",
          [opt("Bayern", "Bavaria", True, "Ja, seit 788.", "Yes, since 788."), opt("Sachsen", "Saxony", True, "Ja, nach den langen Kriegen.", "Yes, after the long wars."), opt("Oberitalien", "Northern Italy", True, "Ja, seit 774.", "Yes, since 774."), opt("Aquitanien", "Aquitaine", False, "Das gehörte schon 768 zum Frankenreich.", "That already belonged to the Frankish kingdom in 768.")],
          "Der Vergleich zweier Stände zeigt, was neu ist.", "Comparing two stages shows what is new.",
          material=[
figure("images/karl-karte-reich-768.svg", "Karte Europas, auf der das Reich Karls 768 als Fläche in Frankreich, Westdeutschland und den Benelux-Ländern liegt.", "Map of Europe where Charles's empire in 768 lies as an area covering France, western Germany and the Benelux countries.", "Das Reich Karls im Jahr 768, als Schema gezeichnet.", "Charles's empire in 768, drawn as a schema."),
            figure("images/karl-karte-reich-800.svg", "Karte Europas, auf der das Reich Karls 800 als größere Fläche liegt: dazu Oberitalien, Bayern, Sachsen, Awarenmark und Spanische Mark.", "Map of Europe where Charles's empire in 800 is a larger area: northern Italy, Bavaria, Saxony, the Avar March and the Spanish March added.", "Das Reich Karls im Jahr 800, als Schema gezeichnet.", "Charles's empire in 800, drawn as a schema.")
          ]))])
