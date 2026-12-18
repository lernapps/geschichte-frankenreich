from dsl import *

def p6():
    kc1 = card("Quellenkärtchen zu den Reichsannalen (Krönung)", "Source card for the Royal Frankish Annals (coronation)", [
      T("Ein Bericht über die Krönung Karls zum Kaiser in Rom", "A report on Charles's coronation as emperor in Rome"),
      T("Ein unbekannter Geistlicher am Hof der Franken", "An unknown clergyman at the court of the Franks"),
      T("kurz nach 800", "shortly after 800"),
      T("Für den fränkischen Hof", "For the Frankish court"),
      T("Der Text zeigt: Das Volk von Rom rief Karl zum Kaiser aus, und Gott hatte ihn gekrönt.", "The text shows: the people of Rome acclaimed Charles as emperor, and God had crowned him."),
      T("Tradition: absichtlich geschrieben, aus fränkischer Sicht", "Intentional: written on purpose, from the Frankish point of view")])
    kc2 = card("Quellenkärtchen zum Papstbuch (Liber Pontificalis)", "Source card for the Book of the Popes (Liber Pontificalis)", [
      T("Ein Bericht über das Leben von Papst Leo III. mit der Krönung", "A report on the life of Pope Leo III with the coronation"),
      T("Römische Geistliche, die Lebensbeschreibungen der Päpste führten", "Roman clergy who kept the lives of the popes"),
      T("kurz nach 800", "shortly after 800"),
      T("Für die Kirche von Rom", "For the Church of Rome"),
      T("Der Text zeigt: Der Papst selbst krönte Karl mit eigenen Händen.", "The text shows: the pope himself crowned Charles with his own hands."),
      T("Tradition: absichtlich geschrieben, aus der Sicht der römischen Kirche", "Intentional: written on purpose, from the point of view of the Church of Rome")])
    return page(("Weihnachten 800: Karl wird Kaiser", "Christmas 800: Charles becomes emperor"),
      ("Warum Karl der Große im Jahr 800 vom Papst zum Kaiser gekrönt wurde und was das für Kaiser und Papst bedeutete; mit zwei Sichten auf dasselbe Ereignis.", "Why Charlemagne was crowned emperor by the pope in 800, and what this meant for emperor and pope; with two views of the same event."), ["kaiserkroenung-800"],
      [sec("einstieg", "Ein Weihnachtsfest in Rom", "A Christmas in Rome",
        text("""Nach dieser Seite kannst du erklären, warum Karl im Jahr 800 zum Kaiser gekrönt wurde und was das für Kaiser und Papst bedeutete. Ein **Kaiser** ist der oberste Herrscher über mehrere Reiche. Im Westen gab es seit 476 keinen mehr. Im Osten herrschte in Konstantinopel noch ein römischer Kaiser, 797 aber an seiner Stelle eine Frau, Irene.

Papst Leo III. war 799 in Rom von Gegnern angegriffen worden. Er floh zu Karl nach Paderborn. Karl kam Ende 800 nach Rom und sorgte für Ordnung.""",
"""After this page you can explain why Charles was crowned emperor in 800 and what this meant for emperor and pope. An **emperor** is the highest ruler over several kingdoms. In the west there had been none since 476. In the east, in Constantinople, a Roman emperor still ruled, but since 797 a woman, Irene, held the throne instead.

Pope Leo III had been attacked in Rome by opponents in 799. He fled to Charles at Paderborn. Charles came to Rome at the end of 800 and restored order."""),
        karte("rom800", [("rom800", "800", "800", ["frk768", "sachsen-fr", "bayern-fr", "italien774", "papst", "byzanz800"], ["aachen", "paderborn", "rom", "konstantinopel"],
          "800: Karl herrscht über das fränkische Reich mit Italien. Der Papst in Rom und der Kaiser in Konstantinopel sind die anderen Mächte.", "800: Charles rules the Frankish empire with Italy. The pope in Rome and the emperor in Constantinople are the other powers.", (-6, 32, 38, 56))],
          "Karte mit Aachen, Paderborn, Rom und Konstantinopel.", "Map with Aachen, Paderborn, Rome and Constantinople.",
          "Karte um 800: das Reich Karls mit Italien, der Kirchenstaat des Papstes, Byzanz. Orte: Aachen, Paderborn, Rom, Konstantinopel.", "Map about 800: Charles's empire with Italy, the papal territory, Byzantium. Places: Aachen, Paderborn, Rome, Constantinople."),
        sc("kaiser-wer", "Wer herrschte um 800 als einziger Kaiser?", "Who ruled as the only emperor about 800?",
          [opt("Der Herrscher in Konstantinopel", "The ruler in Constantinople", True, "Ja, das Oströmische Reich bestand weiter.", "Yes, the Eastern Roman Empire went on."),
           opt("Der Papst in Rom", "The pope in Rome", False, "Der Papst war Kirchenoberhaupt, kein Kaiser.", "The pope was head of the Church, not an emperor."),
           opt("Karl, schon seit 768", "Charles, since 768", False, "Karl war bis 800 König, nicht Kaiser.", "Charles was king until 800, not emperor.")],
          "Vor der Krönung gab es im Westen keinen Kaiser, nur den in Konstantinopel.", "Before the coronation there was no emperor in the west, only the one in Constantinople.")),
       sec("quellen", "Zwei Berichte über dieselbe Krönung", "Two reports of the same coronation",
        text("""Am 25. Dezember 800 setzte der Papst Karl in der Peterskirche in Rom eine Krone auf. Das ist sicher. Wie man es erzählt, ist verschieden. Hier sprechen zwei Stimmen. Die Stimmen sind **erfunden**, aber sie sagen nur, was in den Quellen steht.""",
"""On 25 December 800 the pope put a crown on Charles in St Peter's church in Rome. That is certain. How it is told differs. Here two voices speak. The voices are **invented**, but they say only what the sources say."""),
        text("""**Fränkischer Hofgeistlicher** (erfunden, gestützt auf die Reichsannalen): „Das römische Volk rief: Karl, dem von Gott gekrönten Kaiser, Leben und Sieg! Das Volk hat ihn gewählt, Gott hat ihn bestimmt.“

**Römischer Geistlicher** (erfunden, gestützt auf das Papstbuch): „Unser Papst hat Karl mit eigenen Händen gekrönt. Ohne den Papst gibt es im Westen keinen Kaiser.“""",
"""**Frankish court clergyman** (invented, based on the Royal Frankish Annals): “The Roman people cried: To Charles, crowned by God, life and victory! The people chose him, God appointed him.”

**Roman clergyman** (invented, based on the Book of the Popes): “Our pope crowned Charles with his own hands. Without the pope there is no emperor in the west.”"""),
        quote("Der Papst setzte ihm eine Krone auf, und das ganze römische Volk rief: Karl, dem Augustus, von Gott gekrönten, großen, friedenbringenden Kaiser der Römer, Leben und Sieg! Er wurde nun Kaiser und Augustus genannt.",
              "The pope put a crown on him, and the whole Roman people cried: To Charles, Augustus, crowned by God, great and peace-bringing emperor of the Romans, life and victory! He was now called emperor and Augustus.",
              "Reichsannalen", "Eintrag zum Jahr 801 (nach heutiger Zählung 800)", "Entry for the year 801 (800 by our count)", "kurz nach 800", "shortly after 800",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        kc1,
        quote("Der Papst krönte Karl mit eigener Hand mit einer sehr kostbaren Krone.", "The pope crowned Charles with his own hand with a very precious crown.",
              "Liber Pontificalis (Leben Leos III.)", "Lebensbeschreibung Papst Leos III.", "Life of Pope Leo III", "kurz nach 800", "shortly after 800",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        kc2,
        quote("Wenn er die Absicht des Papstes vorher gewusst hätte, wäre er an jenem Tag nicht in die Kirche gegangen, obwohl es ein hohes Fest war.",
              "If he had known the pope's intention beforehand, he would not have gone into the church that day, although it was a high feast.",
              "Einhard", "Das Leben Karls des Großen, Kapitel 28", "The Life of Charlemagne, chapter 28", "um 830", "about 830",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß", "own translation from the Latin, by sense"),
        text("""Einhard behauptet, Karl sei von der Krönung überrascht worden. Vielleicht wollte Karl nicht aussehen, als verdanke er den Titel dem Papst. Der Papst gab Karl den Titel und Schutz, Karl schützte die Kirche. Für beide Seiten brachte die Krönung Vorteile.""",
"""Einhard claims that Charles was surprised by the coronation. Perhaps Charles did not want to look as if he owed the title to the pope. The pope gave Charles the title and protection, and Charles protected the Church. The coronation brought advantages for both sides.""")),
       sec("uebung", "Üben", "Practise",
        match("kaiser-sicht", "Welche Sicht gehört zu welcher Stimme? Ordne zu.", "Which view belongs to which voice? Match.",
          [(("Fränkischer Hofgeistlicher", "Frankish court clergyman"), ("Das Volk und Gott machten Karl zum Kaiser.", "The people and God made Charles emperor.")), (("Römischer Geistlicher", "Roman clergyman"), ("Der Papst krönte Karl mit eigener Hand.", "The pope crowned Charles with his own hand.")), (("Einhard", "Einhard"), ("Karl hätte die Kirche nicht betreten, wenn er es gewusst hätte.", "Charles would not have entered the church had he known."))],
          "Dasselbe Ereignis, drei Sichten. Jede Quelle hebt anderes hervor.", "The same event, three views. Each source stresses something different."),
        order("kaiser-ablauf", "Bringe die Ereignisse in die richtige Reihenfolge, das Früheste zuerst.", "Put the events in the right order, the earliest first.",
          [("Papst Leo III. wird in Rom angegriffen", "Pope Leo III is attacked in Rome"), ("Leo III. sucht Hilfe bei Karl", "Leo III seeks help from Charles"), ("Karl kommt nach Rom", "Charles comes to Rome"), ("Der Papst krönt Karl in der Peterskirche", "The pope crowns Charles in St Peter's church")],
          "799 Angriff, Flucht zu Karl, Ende 800 Karl in Rom, Weihnachten 800 Krönung.", "799 attack, flight to Charles, end of 800 Charles in Rome, Christmas 800 coronation."),
        mc("kaiser-gewinn", "Was brachte die Krönung für Karl und für den Papst? Wähle alle zutreffenden Aussagen.", "What did the coronation bring for Charles and for the pope? Choose all statements that apply.",
          [opt("Karl stand nun dem Kaiser in Konstantinopel gleich.", "Charles now stood on a level with the emperor in Constantinople.", True, "Ja, er trug den gleichen Titel.", "Yes, he bore the same title."),
           opt("Der Papst gewann einen mächtigen Beschützer.", "The pope gained a powerful protector.", True, "Ja, Karl schützte Rom und die Kirche.", "Yes, Charles protected Rome and the Church."),
           opt("Der Papst wurde Kaiser.", "The pope became emperor.", False, "Nein, er setzte nur die Krone auf.", "No, he only placed the crown."),
           opt("Das Frankenreich wurde ein römischer Staat mit Senat.", "The Frankish empire became a Roman state with a senate.", False, "Das Frankenreich blieb ein fränkisches Reich.", "The Frankish empire remained a Frankish empire.")],
          "Beide Seiten gewannen. Auch Streit war angelegt, wer wem verpflichtet sei.", "Both sides gained. A quarrel was also planted over who owed what to whom."),
        num("kaiser-koenig", "Karl wurde 768 König und 800 Kaiser. Wie viele Jahre war er König, bevor er Kaiser wurde?", "Charles became king in 768 and emperor in 800. How many years was he king before he became emperor?", 32, 0,
          "800 minus 768 sind 32 Jahre.", "800 minus 768 is 32 years.", unit=T("Jahre", "years")),
        tf("kaiser-einhard", "Einhards Satz über Karls Überraschung beweist, dass Karl die Krönung wirklich nicht erwartet hat.", "Einhard's sentence about Charles's surprise proves that Charles really did not expect the coronation.", False,
          "Falsch: Einhard schrieb 30 Jahre später und wollte Karl ehren. Vielleicht ist es Absicht, dass Karl nicht vom Papst abhängig scheint.", "False: Einhard wrote 30 years later and wanted to honour Charles. Perhaps it is deliberate that Charles does not seem to depend on the pope."))])

def p7():
    kc = card("Quellenkärtchen zu Widukind von Corvey", "Source card for Widukind of Corvey", [
      T("Ein Satz aus der Sachsengeschichte: Das Heer ruft Otto nach dem Sieg zum Kaiser aus", "A sentence from the history of the Saxons: the army proclaims Otto emperor after the victory"),
      T("Widukind, Mönch im Kloster Corvey", "Widukind, monk in the monastery of Corvey"),
      T("um 968, etwa 13 Jahre nach der Schlacht", "about 968, around 13 years after the battle"),
      T("Für die Ottonen, vor allem Ottos Tochter Mathilde", "For the Ottonians, above all Otto's daughter Matilda"),
      T("Widukind wollte den Ruhm der Sachsen und ihrer Könige zeigen.", "Widukind wanted to show the glory of the Saxons and their kings."),
      T("Tradition: absichtlich geschrieben, wohlwollend gegenüber den Ottonen", "Intentional: written on purpose, favourable to the Ottonians")])
    return page(("Von Karl zu Otto: das Heilige Römische Reich", "From Charlemagne to Otto: the Holy Roman Empire"),
      ("Wie das Reich Karls 843 geteilt wurde und wie unter Otto dem Großen 962 das Heilige Römische Reich entstand, warum es mit dem Kaisertum verbunden war und was das heute noch bedeutet.", "How Charlemagne's empire was divided in 843 and how the Holy Roman Empire arose under Otto the Great in 962, why it was tied to the emperorship, and what it still means today."), ["heiliges-roemisches-reich"],
      [sec("einstieg", "Ein Reich wird geteilt", "An empire is divided",
        text("""Nach dieser Seite kannst du erklären, wie unter Otto dem Großen das Heilige Römische Reich entstand und warum es mit dem Kaisertum verbunden war. Karls Sohn Ludwig der Fromme regierte als Kaiser bis 840. Dann stritten seine Söhne. 843 teilten sie das Reich im Vertrag von Verdun in drei Teile. Schalte die Stände der Karte um.""",
"""After this page you can explain how the Holy Roman Empire arose under Otto the Great and why it was tied to the emperorship. Charles's son Louis the Pious ruled as emperor until 840. Then his sons quarrelled. In 843 they divided the empire into three parts in the Treaty of Verdun. Switch between the stages of the map."""),
        karte("843", [
          ("843", "843", "843", ["westfranken", "mittelreich", "ostfranken"], ["verdun", "aachen"],
           "843: Das Reich ist in drei geteilt: das Westfrankenreich, das Mittelreich und das Ostfrankenreich.", "843: The empire is divided in three: the West Frankish kingdom, the Middle kingdom and the East Frankish kingdom.", (-6, 22, 40, 56)),
          ("962", "962", "962", ["westfranken962", "hrr962", "burgund962"], ["magdeburg", "rom", "lechfeld"],
           "962: Otto I. ist Kaiser. Sein Reich umfasst das Ostfrankenreich und Italien. Daraus wird das Heilige Römische Reich.", "962: Otto I is emperor. His empire includes the East Frankish kingdom and Italy. This becomes the Holy Roman Empire.", (-6, 22, 40, 56))],
          "Karte Europas mit der Teilung von 843 und dem Reich Ottos von 962.", "Map of Europe with the division of 843 and Otto's empire of 962.",
          "Karte in zwei Ständen. 843: Westfrankenreich, Mittelreich und Ostfrankenreich. 962: Westfrankenreich, Königreich Burgund und das Reich Ottos I. mit Ostfranken und Italien.", "Map in two stages. 843: West Frankish kingdom, Middle kingdom and East Frankish kingdom. 962: West Frankish kingdom, Kingdom of Burgundy and the empire of Otto I with East Francia and Italy."),
        sc("hrr-teilung", "Wie viele Teile entstanden 843 aus dem Reich?", "Into how many parts was the empire divided in 843?",
          [opt("Drei", "Three", True, "Westfranken, Mittelreich und Ostfranken.", "West Francia, the Middle kingdom and East Francia."),
           opt("Zwei", "Two", False, "Es waren drei Söhne und drei Teile.", "There were three sons and three parts."),
           opt("Vier", "Four", False, "Es waren drei Teile.", "There were three parts.")],
          "Die Teilung unter den Söhnen war ein altes fränkisches Erbrecht.", "Dividing among the sons was an old Frankish rule of inheritance.")),
       sec("erklaerung", "Otto wird Kaiser", "Otto becomes emperor",
        text("""Im Ostfrankenreich starben die Karolinger aus. Ab 919 wählten die Herzöge einen König aus dem Herzogtum Sachsen. Der zweite sächsische König, Otto I., siegte 955 auf dem Lechfeld über die Ungarn, die immer wieder ins Land einfielen. Das Heer rief ihn dort zum Kaiser aus. Er herrschte schon über Italien, und 962 krönte ihn der Papst in Rom zum **Kaiser**. Otto knüpfte damit an Karl den Großen an: Wer das fränkisch-deutsche Reich regierte und zum Kaiser gekrönt wurde, war auch der Schutzherr der Kirche.

So entstand das Reich, das später **Heiliges Römisches Reich** hieß. „Römisch“ wegen des Kaisertitels, „heilig“ wegen der Verbindung mit der Kirche. Den Namen gab es erst später. Das Reich bestand bis 1806.""",
"""In the East Frankish kingdom the Carolingians died out. From 919 the dukes elected a king from the duchy of Saxony. The second Saxon king, Otto I, defeated the Hungarians at the Lechfeld in 955; they kept raiding the land. The army proclaimed him emperor there. He already ruled over Italy, and in 962 the pope crowned him **emperor** in Rome. In doing so Otto took up where Charlemagne had left off: whoever ruled the Frankish-German empire and was crowned emperor was also the protector of the Church.

This is how the empire arose that was later called the **Holy Roman Empire**. “Roman” because of the imperial title, “holy” because of the link with the Church. The name came only later. The empire lasted until 1806."""),
        defn("Heiliges Römisches Reich", "Holy Roman Empire", "Das Reich der Kaiser, die vom Papst in Rom gekrönt wurden, seit Otto dem Großen 962 bis 1806.", "The empire of the emperors crowned by the pope in Rome, from Otto the Great in 962 to 1806."),
        defn("Kaiser", "Emperor", "Der oberste Herrscher über mehrere Reiche. Im Westen war es seit Karl dem Großen ein vom Papst gekrönter Herrscher.", "The highest ruler over several kingdoms. In the west, since Charlemagne, it was a ruler crowned by the pope."),
        quote("Das Heer rief den König nach dem Sieg zum Vater des Vaterlandes und zum Kaiser aus.", "After the victory the army proclaimed the king father of the fatherland and emperor.",
              "Widukind von Corvey", "Sachsengeschichte, Buch 3, Kapitel 49", "History of the Saxons, book 3, chapter 49", "um 968", "about 968",
              "eigene Übersetzung aus dem Lateinischen, sinngemäß und gekürzt", "own translation from the Latin, by sense and shortened"),
        kc),
       sec("uebung", "Üben", "Practise",
        order("hrr-reihenfolge", "Bringe die Ereignisse in die richtige Reihenfolge, das Früheste zuerst.", "Put the events in the right order, the earliest first.",
          [("Karl der Große wird zum Kaiser gekrönt", "Charlemagne is crowned emperor"), ("Die Söhne Ludwigs teilen das Reich", "The sons of Louis divide the empire"), ("Otto I. besiegt die Ungarn auf dem Lechfeld", "Otto I defeats the Hungarians at the Lechfeld"), ("Der Papst krönt Otto I. zum Kaiser", "The pope crowns Otto I as emperor")],
          "800 Karl, 843 Teilung, 955 Lechfeld, 962 Kaiserkrönung Ottos.", "800 Charlemagne, 843 division, 955 Lechfeld, 962 Otto's imperial coronation."),
        num("hrr-abstand", "Karl wurde 800 Kaiser, Otto I. 962. Wie viele Jahre liegen dazwischen?", "Charles became emperor in 800, Otto I in 962. How many years lie between?", 162, 0,
          "962 minus 800 sind 162 Jahre. Die Kaiserwürde im Westen ruhte lange, bevor Otto sie erneuerte.", "962 minus 800 is 162 years. The emperorship in the west lay dormant for a long time before Otto renewed it.", unit=T("Jahre", "years")),
        sc("hrr-warum-roemisch", "Warum hieß das Reich „Römisch“ und „Heilig“?", "Why was the empire called “Roman” and “Holy”?",
          [opt("„Römisch“ wegen des Kaisertitels, „heilig“ wegen der Verbindung mit der Kirche.", "“Roman” because of the imperial title, “holy” because of the link with the Church.", True, "Ja, beides geht auf die Krönung durch den Papst zurück.", "Yes, both go back to the coronation by the pope."),
           opt("Weil Rom die Hauptstadt war.", "Because Rome was the capital.", False, "Der Kaiser regierte nicht von Rom aus.", "The emperor did not rule from Rome."),
           opt("Weil die Römer das Reich zurückerobert hatten.", "Because the Romans had reconquered the empire.", False, "Das stimmt nicht. Es ging um den Titel.", "That is not true. It was about the title.")],
          "Der Name kam später, aber er zeigt die Verbindung von Kaisertum und Kirche.", "The name came later, but it shows the link between emperorship and Church."),
        match("hrr-orte", "Was gehört zu welcher Zeit? Ordne zu.", "What belongs to which time? Match.",
          [(("Verdun", "Verdun"), ("Teilung des Reiches Karls", "Division of Charles's empire")), (("Lechfeld", "Lechfeld"), ("Sieg Ottos über die Ungarn", "Otto's victory over the Hungarians")), (("Rom", "Rome"), ("Krönung zum Kaiser", "Coronation as emperor"))],
          "Die Orte merken sich die Etappen von Karl zu Otto.", "The places help you remember the stages from Charles to Otto."),
        tf("hrr-name", "Den Namen „Heiliges Römisches Reich“ gab es schon bei Ottos Krönung 962.", "The name “Holy Roman Empire” already existed at Otto's coronation in 962.", False,
          "Falsch: Der Name kam erst später auf. Aber das Reich geht auf Otto zurück.", "False: the name came into use only later. But the empire goes back to Otto.")),
       sec("urteil", "Urteil zur Leitfrage", "Verdict on the key question",
        text("""Die Leitfrage lautete: **War Karl wirklich „der Große“, und warum wurde er Kaiser?**

Antwort: Karl vergrößerte das Reich stark und ordnete es mit Grafen und Königsboten. Dafür nannten ihn viele „den Großen“. Er führte aber auch Kriege mit Zwang, und Quellen wie Alkuins Brief zeigen, dass das schon damals kritisiert wurde. Kaiser wurde er, weil der Papst einen Beschützer brauchte und Karl mächtig war. Daraus entstand eine Verbindung von Kaisertum und Kirche, die bis zu Otto und zum Heiligen Römischen Reich führte.""",
"""The key question was: **Was Charlemagne really “the Great”, and why did he become emperor?**

Answer: Charles greatly enlarged the empire and ordered it with counts and royal envoys. For this many called him “the Great”. But he also fought wars by force, and sources such as Alcuin's letter show that this was criticised even then. He became emperor because the pope needed a protector and Charles was powerful. This created a link between emperorship and Church which led to Otto and the Holy Roman Empire."""),
        mc("hrr-urteil-belege", "Welche Belege stützen die Antwort? Wähle alle.", "Which pieces of evidence support the answer? Choose all.",
          [opt("Das Reich reichte 800 von Spanien bis zur Donau.", "In 800 the empire reached from Spain to the Danube.", True, "Ja, das zeigt die Karte.", "Yes, the map shows this."),
           opt("Alkuin kritisierte Zwangstaufen.", "Alcuin criticised forced baptisms.", True, "Ja, das spricht gegen reines Lob.", "Yes, this speaks against pure praise."),
           opt("Karl wurde im Jahr 800 vom Papst gekrönt.", "Charles was crowned by the pope in 800.", True, "Ja, das ist die Grundlage des Kaisertums.", "Yes, this is the basis of the emperorship."),
           opt("Karl hat nie Krieg geführt.", "Charles never fought a war.", False, "Das Gegenteil stimmt.", "The opposite is true.")],
          "Gute Urteile stützen sich auf mehrere Belege, auch auf solche, die nicht ins Bild passen.", "Good verdicts rest on several pieces of evidence, also on those that do not fit the picture."),
        sc("hrr-urteil-art", "Welche Antwort ist die beste?", "Which answer is best?",
          [opt("Karl war in vieler Hinsicht groß, aber nicht nur: Es gab Zwang und Kritik. Kaiser wurde er mit dem Papst.", "Charles was great in many respects, but not only: there was force and criticism. He became emperor together with the pope.", True, "Diese Antwort wägt ab und nennt Gründe.", "This answer weighs things up and gives reasons."),
           opt("Karl war ein perfekter Held.", "Charles was a perfect hero.", False, "Das übersieht die Kritik der Zeitgenossen.", "This overlooks the criticism of his contemporaries."),
           opt("Karl war schlecht, weil er Krieg führte.", "Charles was bad because he fought wars.", False, "Das übersieht, was er aufbaute.", "This overlooks what he built.")],
          "Ein Urteil wägt ab.", "A verdict weighs things up.")),
       sec("gegenwart", "Und heute?", "And today?",
        text("""In Aachen wird seit 1950 der **Karlspreis** verliehen, für Verdienste um Europa. Karl wird manchmal „Vater Europas“ genannt. Fragen darfst du immer: Ist das eine Darstellung von heute, die Karl benutzt? Und was würde Alkuin dazu sagen?""",
"""Since 1950 the **Charlemagne Prize** has been awarded in Aachen for services to Europe. Charles is sometimes called the “father of Europe”. You can always ask: is this an account from today that uses Charles? And what would Alcuin say about it?"""))])
