#!/usr/bin/env python3
"""Builds the Say On site: one landing page per language (own URL, hreflang, Open Graph, JSON-LD, screenshots),
the privacy policy (all languages on one page), support, sitemap.xml and llms.txt.
Pattern: pdfgo-site and photoon-site. Run `python3 build.py` after editing the texts below; the generated HTML files are
never edited by hand. A language is built as soon as it has a block in L (landing page) and P (privacy policy).

Every statement about the app is taken from the app's code and packages (counts as of 2026-12-02: 206 units, 93 grammar
topics and 206 dialogues, listening and reading texts per learning language; German 11,783 words, English 5,949,
Persian 5,569). Change a number here only after counting again."""
import html
import json
import os
import pathlib

SITE = "https://abbas-hoseiny.github.io/sayon/"   # own domain: change SITE and BASE, add a CNAME file
BASE = "/sayon/"
DATE = "2026-12-02"
APP_ID = "6818515988"
LIVE = False                                       # True once the app is on the App Store: badge links to the store
STORE = f"https://apps.apple.com/app/say-on/id{APP_ID}"
GITHUB = "https://github.com/Abbas-Hoseiny/sayon"   # Repo der Website, sobald sie veröffentlicht ist (nur für sameAs)
GOOGLE_VERIFICATION = os.environ.get("GOOGLE_SITE_VERIFICATION", "")
# E-Mail-Adresse für Support und Datenschutz. None = noch nicht entschieden (Abbas): Die Seiten zeigen dann einen
# Platzhalter und dürfen so NICHT veröffentlicht werden. Ein GitHub-Issue allein genügt nicht: Es ist öffentlich und
# braucht ein Konto; für Auskunft und Löschung braucht es einen privaten Weg.
KONTAKT_MAIL = None
ROOT = pathlib.Path(__file__).resolve().parent

# code, name, direction, Open Graph locale, path below the site root, App Store storefront
ALL_LANGS = [("en", "English", "ltr", "en_US", "", ""), ("de", "Deutsch", "ltr", "de_DE", "de/", "de"),
             ("tr", "Türkçe", "ltr", "tr_TR", "tr/", "tr"), ("ar", "العربية", "rtl", "ar_AR", "ar/", ""),
             ("uk", "Українська", "ltr", "uk_UA", "uk/", "ua"), ("ru", "Русский", "ltr", "ru_RU", "ru/", ""),
             ("pl", "Polski", "ltr", "pl_PL", "pl/", "pl"), ("ro", "Română", "ltr", "ro_RO", "ro/", "ro"),
             ("fa", "فارسی", "rtl", "fa_IR", "fa/", ""), ("ku", "Kurdî", "ltr", "ku_TR", "ku/", ""),
             ("sq", "Shqip", "ltr", "sq_AL", "sq/", ""), ("es", "Español", "ltr", "es_ES", "es/", "es"),
             ("it", "Italiano", "ltr", "it_IT", "it/", "it")]
# languages of the app's interface (project.yml knownRegions)
APP_LANGS = ["en", "de", "tr", "ar", "uk", "ru", "pl", "ro", "fa", "ku", "sq", "es", "it"]
# screenshots: img/<lang>/<key>.webp, made by tools/shots.py from the app's real screens
SHOTS = ["lernen", "lektion-wort", "sprechen-wort", "grammatik", "rennen", "kinder-karte"]

# ---------------------------------------------------------------- landing pages ------------------------------------------------------
L = {}

L["en"] = dict(
    title="Say On – Learn to speak German, English and Persian, sound by sound",
    desc="Free language and pronunciation trainer for iPhone and iPad: listen, repeat and see for every sound what already fits. German, English and Persian from A1 to C1, explanations in 13 languages. No account, no subscription, no ads.",
    nav=("Home", "Privacy", "Support"),
    tag="Listen, repeat, and hear what already sounds right.",
    store="Download on the App Store",
    soon="Coming soon on the App Store",
    store_note="Free · iOS 26 or later · iPhone and iPad · No account",
    lead="Say On is a free language and pronunciation trainer for iPhone and iPad. You hear a word, repeat it, and the app shows you sound by sound what already sounds good and what still needs work. One unit a day takes you through new words, grammar, a dialogue, a listening text and a reading text, from A1 to C1. Translations and explanations come in 13 languages, so beginners understand every step. The pronunciation check runs on your device, and your recordings stay there.",
    problems_h2="When Say On helps",
    problems=["You understand a lot, but people still ask you to repeat yourself, and nobody tells you which sound is the problem.",
              "You are learning German for work, the doctor or the authorities and need words and sentences from real everyday life.",
              "Courses move too fast or too slow for you. You want a few minutes a day at your own level, with repetition at the right time.",
              "You want explanations in your own language, for example Turkish, Arabic, Ukrainian, Russian, Polish, Romanian, Persian, Kurdish or Albanian.",
              "Your child should learn first sounds and words calmly, without ads and without chats."],
    features_h2="What Say On can do",
    features=[("🎧", "Pronunciation, sound by sound", "Say a word and see every sound: what fits and what does not yet. Listen to yourself and to the model voice, slower if you like. The check runs on your device."),
              ("📅", "One unit a day", "Each unit brings new words, a grammar topic, a dialogue, a listening text and a reading text. 206 units per language lead from A1 to C1."),
              ("🔁", "Repetition at the right time", "Words come back when they are due: listen, choose, speak. A review has at most ten words."),
              ("🧩", "Grammar by tapping", "93 grammar topics per language with more than 3,000 cards: hear the sentence, decide, tap. With translations and explanations in your language up to level B1."),
              ("🗣️", "The sounds that are hard for you", "Sound topics such as German u and ü or ich and ach, English th, Persian q and kh, each with word pairs to listen to and repeat. In Free Speech you say a whole sentence and listen to every word again."),
              ("🏁", "Races and games", "Race against other learners on your level, or with family and friends in a room with a code. Without internet: practice rivals, the sound road and short word games. Nobody sees your real name."),
              ("🧒", "Kids mode", "From the age of five, for German and Persian: first sounds and words with pictures, stickers and games. Parents have their own area."),
              ("🔒", "Your voice stays with you", "No account, no ads, no tracking. Your recordings and the pronunciation check stay on your device. Once the language package for your level is loaded, learning works without internet.")],
    shots_h2="Screenshots",
    shots={"lernen": "Learn: today's review and the next unit", "lektion-wort": "New words: hear, see the meaning, repeat",
           "sprechen-wort": "Every sound of a word at a glance", "grammatik": "Grammar cards: listen, decide, tap",
           "rennen": "A race: same track and same tasks for everyone", "kinder-karte": "Kids mode: the map with stations"},
    how_h2="How it works",
    steps=[("Choose your languages", "Pick the language you want to learn and the language for translations. The level test finds your level, and you can change it at any time."),
           ("Load the language package", "Voices, texts and the pronunciation check for your level are loaded once. After that you can learn without internet. A new level loads its recordings over Wi‑Fi when you get there."),
           ("One unit a day", "Start today's unit. The app remembers where you are and brings every word back at the right time.")],
    privacy_h3="Privacy in one sentence",
    privacy_text="No account, no ads, no tracking: your recordings and the pronunciation check stay on your device. Our server is used for races against others, for the check for a new version and for problem reports: those you send and, if you allowed it, automatic error reports.",
    privacy_link="Read the privacy policy",
    faq_h2="Frequently asked questions",
    faqs=[("Is Say On free?", "Yes. Say On is free, without ads, without an account and without a subscription."),
          ("Which languages can I learn?", "German, English and Persian, each from A1 to C1."),
          ("In which languages are the translations and explanations?", "In 13 languages: German, English, Turkish, Arabic, Ukrainian, Russian, Polish, Romanian, Persian, Kurdish, Albanian, Spanish and Italian. The app itself appears in the same language."),
          ("How does the pronunciation check work?", "A speech model on your device listens to your recording and compares every sound with the sound the word should have. You see which sounds fit, and you can listen to yourself and to the model voice. Nothing is uploaded for this."),
          ("Does Say On work without internet?", "Yes, for your level, once the language package is loaded. You need internet for races against other people, for the recordings of a new level and for the first use of Free Speech and Spelling."),
          ("How big is the download?", "The app itself is small. The language package with the pronunciation check, voices and texts for your level is about 0.7 to 1.1 GB, depending on the language and the level. The recordings of further levels are loaded over Wi‑Fi when you get there."),
          ("Is Say On suitable for children?", "The kids mode is made for children from the age of five, for German and Persian. It has no ads, no chats and no races, and parents have their own area."),
          ("What leaves my device?", "Your recordings and the pronunciation check never do. For online races the server receives a random identifier, your animal and flag, your language and level and your progress in the race. A problem report is sent when you send it, or automatically if you allowed that. If you let an AI chat create a word list, the app opens the chat you choose with your request. The privacy policy has the details."),
          ("Which devices?", "iPhone and iPad with iOS 26 or iPadOS 26 or later.")],
)

L["de"] = dict(
    title="Say On – Deutsch, Englisch und Persisch sprechen lernen, Laut für Laut",
    desc="Kostenloser Sprach- und Aussprachetrainer für iPhone und iPad: hören, nachsprechen und bei jedem Laut sehen, was schon stimmt. Deutsch, Englisch und Persisch von A1 bis C1, Erklärungen in 13 Sprachen. Ohne Konto, ohne Abo, ohne Werbung.",
    nav=("Start", "Datenschutz", "Support"),
    tag="Hören, nachsprechen und hören, was schon gut klingt.",
    store="Laden im App Store",
    soon="Bald im App Store",
    store_note="Kostenlos · iOS 26 oder neuer · iPhone und iPad · Ohne Konto",
    lead="Say On ist ein kostenloser Sprach- und Aussprachetrainer für iPhone und iPad. Du hörst ein Wort, sprichst es nach, und die App zeigt dir Laut für Laut, was schon gut klingt und was noch nicht. Eine Einheit am Tag führt dich durch neue Wörter, Grammatik, einen Dialog, einen Hörtext und einen Lesetext, von A1 bis C1. Übersetzungen und Erklärungen gibt es in 13 Sprachen, damit auch Anfänger jeden Schritt verstehen. Die Aussprache-Prüfung läuft auf deinem Gerät, und deine Aufnahmen bleiben dort.",
    problems_h2="Wann Say On hilft",
    problems=["Du verstehst schon viel, aber andere fragen immer wieder nach, und niemand sagt dir, an welchem Laut es liegt.",
              "Du lernst Deutsch für die Arbeit, den Arzt oder das Amt und brauchst Wörter und Sätze aus dem echten Alltag.",
              "Kurse sind dir zu schnell oder zu langsam. Du willst jeden Tag ein paar Minuten auf deiner Stufe lernen, mit Wiederholung zur richtigen Zeit.",
              "Du willst Erklärungen in deiner Sprache, zum Beispiel Türkisch, Arabisch, Ukrainisch, Russisch, Polnisch, Rumänisch, Persisch, Kurdisch oder Albanisch.",
              "Dein Kind soll erste Laute und Wörter in Ruhe lernen, ohne Werbung und ohne Chats."],
    features_h2="Was Say On kann",
    features=[("🎧", "Aussprache, Laut für Laut", "Sprich ein Wort und sieh jeden Laut: was stimmt und was noch nicht. Hör dich selbst und das Vorbild an, auf Wunsch langsamer. Die Prüfung läuft auf deinem Gerät."),
              ("📅", "Jeden Tag eine Einheit", "Jede Einheit bringt neue Wörter, ein Grammatik-Thema, einen Dialog, einen Hörtext und einen Lesetext. 206 Einheiten je Sprache führen von A1 bis C1."),
              ("🔁", "Wiederholung zur richtigen Zeit", "Wörter kommen zurück, wenn sie fällig sind: hören, wählen, sprechen. Eine Wiederholung hat höchstens zehn Wörter."),
              ("🧩", "Grammatik durch Tippen", "93 Grammatik-Themen je Sprache mit über 3 000 Karten: Satz hören, entscheiden, antippen. Mit Übersetzungen und Erklärungen in deiner Sprache bis zur Stufe B1."),
              ("🗣️", "Die Laute, die dir schwerfallen", "Lautthemen wie u und ü oder ich und ach im Deutschen, th im Englischen, q und kh im Persischen, jeweils mit Wortpaaren zum Anhören und Nachsprechen. Bei „Frei sprechen“ sagst du einen ganzen Satz und hörst jedes Wort einzeln nach."),
              ("🏁", "Rennen und Spiele", "Fahr gegen andere Lernende auf deiner Stufe oder mit Familie und Freunden in einem Raum mit Code. Ohne Internet: Übungsgegner, die Lautstraße und kurze Wortspiele. Niemand sieht deinen echten Namen."),
              ("🧒", "Kindermodus", "Ab fünf Jahren, für Deutsch und Persisch: erste Laute und Wörter mit Bildern, Stickern und Spielen. Eltern haben einen eigenen Bereich."),
              ("🔒", "Deine Stimme bleibt bei dir", "Kein Konto, keine Werbung, kein Tracking. Deine Aufnahmen und die Aussprache-Prüfung bleiben auf deinem Gerät. Ist das Sprachpaket für deine Stufe geladen, geht das Lernen auch ohne Internet.")],
    shots_h2="Bildschirmfotos",
    shots={"lernen": "Lernen: die Wiederholung von heute und die nächste Einheit", "lektion-wort": "Neue Wörter: hören, Bedeutung sehen, nachsprechen",
           "sprechen-wort": "Jeder Laut eines Wortes auf einen Blick", "grammatik": "Grammatik-Karten: hören, entscheiden, antippen",
           "rennen": "Ein Rennen: dieselbe Strecke und dieselben Aufgaben für alle", "kinder-karte": "Kindermodus: die Karte mit den Stationen"},
    how_h2="So geht es",
    steps=[("Sprachen wählen", "Such dir aus, was du lernen willst und in welcher Sprache du die Übersetzungen brauchst. Der Einstufungstest findet deine Stufe, und du kannst sie jederzeit ändern."),
           ("Sprachpaket laden", "Stimmen, Texte und die Aussprache-Prüfung für deine Stufe werden einmal geladen. Danach lernst du auch ohne Internet. Eine neue Stufe lädt ihre Aufnahmen im WLAN, wenn du dort ankommst."),
           ("Jeden Tag eine Einheit", "Starte die Einheit von heute. Die App merkt sich, wo du stehst, und bringt jedes Wort zur richtigen Zeit zurück.")],
    privacy_h3="Datenschutz in einem Satz",
    privacy_text="Kein Konto, keine Werbung, kein Tracking: Deine Aufnahmen und die Aussprache-Prüfung bleiben auf deinem Gerät. Unser Server wird für Rennen gegen andere, für die Prüfung auf eine neue Version und für Problemberichte gebraucht: die, die du abschickst, und automatische Fehlerberichte, wenn du sie erlaubt hast.",
    privacy_link="Datenschutzerklärung lesen",
    faq_h2="Häufige Fragen",
    faqs=[("Ist Say On kostenlos?", "Ja. Say On ist kostenlos, ohne Werbung, ohne Konto und ohne Abo."),
          ("Welche Sprachen kann ich lernen?", "Deutsch, Englisch und Persisch, jeweils von A1 bis C1."),
          ("In welchen Sprachen sind die Übersetzungen und Erklärungen?", "In 13 Sprachen: Deutsch, Englisch, Türkisch, Arabisch, Ukrainisch, Russisch, Polnisch, Rumänisch, Persisch, Kurdisch, Albanisch, Spanisch und Italienisch. In derselben Sprache erscheint auch die App."),
          ("Wie funktioniert die Aussprache-Prüfung?", "Ein Sprachmodell auf deinem Gerät hört deine Aufnahme an und vergleicht jeden Laut mit dem Laut, den das Wort haben soll. Du siehst, welche Laute stimmen, und kannst dich selbst und das Vorbild anhören. Dafür wird nichts hochgeladen."),
          ("Geht Say On ohne Internet?", "Ja, für deine Stufe, sobald das Sprachpaket geladen ist. Internet brauchst du für Rennen gegen andere Menschen, für die Aufnahmen einer neuen Stufe und beim ersten Mal für „Frei sprechen“ und „Buchstabieren“."),
          ("Wie groß ist der Download?", "Die App selbst ist klein. Das Sprachpaket mit Aussprache-Prüfung, Stimmen und Texten für deine Stufe hat etwa 0,7 bis 1,1 GB, je nach Sprache und Stufe. Die Aufnahmen weiterer Stufen werden im WLAN geladen, wenn du dort ankommst."),
          ("Ist Say On für Kinder geeignet?", "Der Kindermodus ist für Kinder ab fünf Jahren gemacht, für Deutsch und Persisch. Er hat keine Werbung, keine Chats und keine Rennen, und Eltern haben einen eigenen Bereich."),
          ("Was verlässt mein Gerät?", "Deine Aufnahmen und die Aussprache-Prüfung nie. Für Rennen im Internet bekommt der Server eine zufällige Kennung, dein Tier und deine Flagge, deine Sprache und Stufe und deinen Stand im Rennen. Ein Problembericht geht raus, wenn du ihn sendest, oder automatisch, wenn du das erlaubt hast. Lässt du eine Wortliste von einem AI-Chat erstellen, öffnet die App den Chat, den du wählst, mit deinem Auftrag. Einzelheiten stehen in der Datenschutzerklärung."),
          ("Welche Geräte?", "iPhone und iPad mit iOS 26 oder iPadOS 26 oder neuer.")],
)

# ---------------------------------------------------------------- privacy policy ----------------------------------------------------
P = {}

P["de"] = dict(
    title="Datenschutzerklärung", date="Stand: 2. Dezember 2026",
    intro="Say On ist eine App für iPhone und iPad zum Sprachenlernen und zum Üben der Aussprache. Diese Erklärung sagt in einfachen Worten, was mit deinen Daten passiert. Kurz: Deine Aufnahmen und die Prüfung deiner Aussprache bleiben auf deinem Gerät. Unser Server wird für Rennen gegen andere, für die Prüfung auf eine neue Version und für Problemberichte gebraucht.",
    parts=[
        ("Was auf deinem Gerät bleibt", ["Deine Aufnahmen und die Prüfung deiner Aussprache werden nur auf deinem Gerät verarbeitet und nie an uns gesendet. Die Prüfung rechnet ein Modell auf dem Gerät. Dein Lernstand und deine eigenen Wörter werden auf deinem Gerät gespeichert. Wann etwas davon das Gerät verlässt, steht in den Abschnitten unten (Import aus einem AI-Chat, Rennen, Sicherung durch iOS). Say On hat kein Benutzerkonto, keine Werbung, kein Tracking und keine Analyse-Werkzeuge."]),
        ("Sprachpakete", ["Stimmen, Texte, das Modell für die Aussprache-Prüfung, das Kinderpaket und die Anleitungsvideos lädt die App von GitHub (GitHub, Inc., USA, ein Unternehmen von Microsoft). Dabei erfährt GitHub wie bei jedem Download deine IP-Adresse. Die App sieht dort beim Start und danach höchstens einmal in der Stunde nach, ob es ein neueres Sprachpaket gibt. Dafür gilt die Datenschutzerklärung von GitHub."]),
        ("Dienste von Apple auf dem Gerät", ["Für „Frei sprechen“ und „Buchstabieren“ nutzt die App die Spracherkennung von iOS auf dem Gerät, beim Hinzufügen eigener Wörter die Übersetzung von iOS. Die Sprachdaten dafür lädt iOS von Apple. Deine Aufnahmen gehen dabei nicht an uns."]),
        ("Rennen gegen andere", [
            "Öffnest du den Bereich Spielen, fragt die App bei unserem Server ab, wie viele Spieler gerade online sind. Dabei wird keine Kennung übertragen. Erst wenn du ein öffentliches Rennen suchst, einen Raum mit Code nutzt oder deine Rennpunkte löschst, verbindet sich die App mit deiner Kennung.",
            ("Was die App sendet", "Eine zufällige Kennung, die die App selbst erzeugt, dein Tier und dessen Eigenschaft aus einer festen Liste, eine Flagge (die deiner Geräteregion oder eine, die du selbst wählst, auch eine neutrale), deine Lernsprache, deine Stufe, die Art des Rennens und die Version der App. Im Rennen kommen dein Stand, deine Fehler, deine Zeit und deine Reaktionen dazu. Der Gastgeber eines Raums oder der erste Spieler eines öffentlichen Rennens sendet außerdem die Aufgaben des Rennens."),
            ("Was der Server speichert", "Dauerhaft nur deine Rennpunkte je Lernsprache und Stufe unter der zufälligen Kennung. Sie ist mit keinem Namen, keiner E-Mail-Adresse und keinem Konto verbunden. Alles andere liegt nur im Arbeitsspeicher, bis der Raum geschlossen wird: zehn Minuten, nachdem alle gegangen sind, in jedem Fall nach acht Stunden. Deine IP-Adresse hält der Server im Arbeitsspeicher, solange die Verbindung besteht. Erstellst du einen Raum, merkt er sich bis zu einer Stunde deine Kennung, um die Zahl der Räume je Stunde zu begrenzen."),
            ("Was andere sehen", "Dein Tier mit einem Namen aus der festen Liste der App, zum Beispiel „Schlaue Katze“, deine Flagge, deinen Stand, deine Fehler und deine Zeit im Rennen, bei der Suche nach einem öffentlichen Rennen deine Liga und in einem Raum einen Hinweis, wenn deine App eine andere Version hat. Freie Texte, Fotos oder Nachrichten gibt es nicht. Reaktionen sind feste Zeichen und eine Hupe."),
            ("Löschen", "Unter Spielen findest du „Rennpunkte löschen“. Damit entfernt der Server deine Punkte."),
        ]),
        ("Neue Version", ["Beim Start und danach höchstens alle sechs Stunden fragt die App bei unserem Server nach, ob es eine neuere Version gibt. Dabei wird außer der technisch nötigen IP-Adresse nichts über dich übertragen, und die IP-Adresse wird nicht gespeichert."]),
        ("Problem melden", [
            "Wenn du in der App „Problem melden“ benutzt und den Bericht sendest, geht eine Textdatei an unseren Server.",
            ("Was drinsteht", "Dein Hinweis, Datum und Uhrzeit, die Version der App, das Modell deines Geräts und die iOS-Version, die Sprachen und deine Stufe, ob das Mikrofon erlaubt ist, der Zustand von Sprachpaket und Diensten, die letzten Fehler, der freie Speicher und das technische Protokoll der letzten Stunde. Im Protokoll können Raumcodes und dein Tiername aus den Rennen stehen."),
            ("Was nicht drinsteht", "Aufnahmen, deine eigenen Wörter und Sätze (sie werden im Protokoll unkenntlich gemacht) und die Kennung der Rennen."),
            ("Was damit passiert", "Der Bericht wird auf unserem Server gespeichert und dient nur dazu, den Fehler zu finden. Er bleibt dort, bis wir ihn löschen. Die ersten 16 Zeilen des Berichts (dein Hinweis, Datum, Version, Gerät, Sprachen, Stufe, Zustand, letzte Fehler, freier Speicher und, wenn Platz bleibt, der Anfang des Protokolls) erhält der Entwickler als Nachricht über den Messenger-Dienst Telegram, dessen Betreiber außerhalb der Europäischen Union sitzt. Damit niemand den Meldeweg missbraucht, merkt sich der Server die IP-Adresse eines Berichts im Arbeitsspeicher, bis der Dienst neu startet."),
            ("Als Datei teilen", "Klappt das Senden nicht, kannst du den Bericht als Datei teilen. Er geht dann genau dorthin, wohin du ihn schickst."),
            ("Automatische Fehlerberichte", "Beim ersten Start fragt die App, ob sie Fehlerberichte automatisch senden darf. Nur wenn du zustimmst, sendet sie einen solchen Bericht von selbst, wenn eingebauter Inhalt fehlt, etwa die Aufnahme zu einem Satz oder ein Bild. Er hat denselben Inhalt wie oben, ohne Hinweis von dir. Das gilt auch im Kindermodus. Du kannst es in den Einstellungen jederzeit ändern („Fehlerberichte automatisch senden“)."),
        ]),
        ("Import aus einem AI-Chat", ["Unter Wörter kannst du dir eine Wortliste von einem AI-Chat erstellen lassen („Mit AI erstellen“). Dafür öffnet die App den Chat-Dienst, den du wählst, mit deinem Auftrag (Thema oder deine Wörter, Stufe, Muttersprache) und kopiert den Auftrag in die Zwischenablage. Was du dort eingibst, verarbeitet dieser Dienst nach seiner eigenen Datenschutzerklärung. Ohne deinen Tipp passiert das nicht."]),
        ("Unser Server", ["Der Server steht in der Europäischen Union (Spanien) beim Anbieter IONOS. Er führt kein Zugriffsprotokoll mit IP-Adressen. Der Dienst für die Rennen schreibt ein technisches Protokoll ohne IP-Adressen und ohne Kennung (Raumcode, Spielernummer, Stufe, Platz, Punkte)."]),
        ("Kindermodus", ["Im Kindermodus gibt es keine Rennen, keine Chats und keine Werbung. Die App lädt dafür das Kinderpaket von GitHub. Eltern erreichen ihren Bereich über das Schloss oben. Dort stehen der Fortschritt, „Problem melden“ und bei einer neuen Version der Verweis zum App Store. An uns sendet die App aus dem Kindermodus nichts, außer automatischen Fehlerberichten, wenn du sie erlaubt hast."]),
        ("Berechtigungen", ["Mikrofon: zum Aufnehmen, wenn du sprichst. Spracherkennung: für „Frei sprechen“ und „Buchstabieren“."]),
        ("Sicherung durch iOS", ["Nutzt du die iCloud-Sicherung oder Backups deines Geräts, sichert Apple die Daten der App wie bei jeder anderen App. Die Sprachpakete sind davon ausgenommen. Dafür gilt die Datenschutzerklärung von Apple."]),
        ("Löschen", ["Lernstand, Aufnahmen und eigene Wörter liegen auf deinem Gerät und, wenn du sie nutzt, in deiner Sicherung bei Apple. Entfernst du die App, sind sie auf dem Gerät weg. Rennpunkte löschst du in der App unter Spielen. Einen gesendeten Problembericht löschen wir auf Wunsch: Schreib uns mit Datum und Uhrzeit des Berichts."]),
        ("Deine Rechte", ["Nach der Datenschutz-Grundverordnung hast du das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Widerspruch, und du kannst dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Die Daten zu Rennen und Problemberichten verarbeiten wir, um diese Funktionen bereitzustellen und Fehler zu beheben (Art. 6 Abs. 1 Buchstabe b und f DSGVO), automatische Fehlerberichte nur mit deiner Einwilligung (Buchstabe a)."]),
        ("Änderungen", ["Ändert sich diese Erklärung, wird die neue Fassung hier veröffentlicht. Das Datum oben zeigt den Stand."]),
        ("Kontakt", ["Abbas Hoseiny, Deutschland. {KONTAKT_DE}"]),
    ])

P["en"] = dict(
    title="Privacy Policy", date="Last updated: 2 December 2026",
    intro="Say On is an app for iPhone and iPad for learning languages and practising pronunciation. This policy says in plain words what happens to your data. In short: your recordings and the check of your pronunciation stay on your device. Our server is used for races against others, for the check for a new version and for problem reports.",
    parts=[
        ("What stays on your device", ["Your recordings and the check of your pronunciation are processed only on your device and are never sent to us. The check is computed by a model on the device. Your learning progress and your own words are stored on your device. The sections below say when any of that leaves the device (import from an AI chat, races, backups by iOS). Say On has no user account, no advertising, no tracking and no analytics tools."]),
        ("Language packages", ["The app loads voices, texts, the model for the pronunciation check, the kids package and the tutorial videos from GitHub (GitHub, Inc., USA, a Microsoft company). As with every download, GitHub learns your IP address. At start and then at most once an hour the app checks there whether a newer language package exists. GitHub's privacy policy applies to that."]),
        ("Apple services on the device", ["For “Free Speech” and “Spelling” the app uses the speech recognition of iOS on the device, and the translation of iOS when you add your own words. iOS downloads the language data for these from Apple. Your recordings are not sent to us."]),
        ("Races against others", [
            "When you open the Play area, the app asks our server how many players are online. No identifier is transmitted for that. Only when you look for a public race, use a room with a code or delete your race points does the app connect with your identifier.",
            ("What the app sends", "A random identifier that the app creates itself, your animal and its trait from a fixed list, a flag (the one of your device region or one you choose yourself, including a neutral one), your learning language, your level, the kind of race and the version of the app. During a race your progress, your mistakes, your time and your reactions are added. The host of a room or the first player of a public race also sends the tasks of the race."),
            ("What the server stores", "Permanently only your race points per learning language and level under the random identifier. It is not linked to a name, an email address or an account. Everything else is kept only in memory until the room is closed: ten minutes after everyone has left, and in any case after eight hours. The server keeps your IP address in memory while the connection lasts. When you create a room, it remembers your identifier for up to one hour to limit the number of rooms per hour."),
            ("What others see", "Your animal with a name from the fixed list in the app, for example “Clever Cat”, your flag, your progress, your mistakes and your time in the race, your league when a public race is being set up, and in a room a note if your app has a different version. There are no free texts, photos or messages. Reactions are fixed symbols and a horn."),
            ("Deleting", "Under Play you find “Delete race points”. With it the server removes your points."),
        ]),
        ("New version", ["At start and then at most every six hours the app asks our server whether a newer version exists. Apart from the technically necessary IP address nothing about you is transmitted, and the IP address is not stored."]),
        ("Report a problem", [
            "When you use “Report a problem” in the app and send the report, a text file goes to our server.",
            ("What it contains", "Your note, date and time, the version of the app, the model of your device and the iOS version, the languages and your level, whether the microphone is allowed, the state of the language package and services, the latest errors, free storage and the technical log of the last hour. The log can contain room codes and your animal name from the races."),
            ("What it does not contain", "Recordings, your own words and sentences (they are made unreadable in the log) and the identifier of the races."),
            ("What happens to it", "The report is stored on our server and serves only to find the error. It stays there until we delete it. The developer receives the first 16 lines of the report (your note, date, version, device, languages, level, state, latest errors, free storage and, if there is room, the beginning of the log) as a message through the messaging service Telegram, whose operator is based outside the European Union. To keep the reporting channel from being abused, the server keeps the IP address of a report in memory until the service restarts."),
            ("Share as file", "If sending fails, you can share the report as a file. It then goes exactly where you send it."),
            ("Automatic error reports", "At the first start the app asks whether it may send error reports automatically. Only if you agree does it send such a report by itself when built-in content is missing, for example the recording for a sentence or a picture. It has the same content as above, without a note from you. This also applies in kids mode. You can change it in the settings at any time (“Send error reports automatically”)."),
        ]),
        ("Import from an AI chat", ["Under Words you can have a word list created by an AI chat (“Create with AI”). For that the app opens the chat service you choose with your request (a topic or your words, level, native language) and copies the request to the clipboard. What you enter there is processed by that service under its own privacy policy. This does not happen without your tap."]),
        ("Our server", ["The server is located in the European Union (Spain) with the provider IONOS. It keeps no access log with IP addresses. The service for the races writes a technical log without IP addresses and without the identifier (room code, player number, level, place, points)."]),
        ("Kids mode", ["In kids mode there are no races, no chats and no advertising. The app loads the kids package from GitHub for it. Parents reach their area through the lock at the top. It shows the progress, “Report a problem” and, when a new version exists, the link to the App Store. From kids mode the app sends nothing to us, except automatic error reports if you allowed them."]),
        ("Permissions", ["Microphone: for recording when you speak. Speech recognition: for “Free Speech” and “Spelling”."]),
        ("Backups by iOS", ["If you use iCloud Backup or back up your device, Apple backs up the app's data like any other app's. The language packages are excluded. Apple's privacy policy applies to that."]),
        ("Deleting", ["Learning progress, recordings and your own words are on your device and, if you use it, in your backup with Apple. If you remove the app, they are gone from the device. You delete race points in the app under Play. We delete a problem report you sent on request: write to us with the date and time of the report."]),
        ("Your rights", ["Under the General Data Protection Regulation you have the right of access, rectification, erasure, restriction of processing and objection, and you can lodge a complaint with a data protection authority. We process the data on races and problem reports to provide these functions and to fix errors (Art. 6(1)(b) and (f) GDPR), automatic error reports only with your consent (point (a))."]),
        ("Changes", ["If this policy changes, the new version is published here. The date at the top shows its status."]),
        ("Contact", ["Abbas Hoseiny, Germany. {KONTAKT_EN}"]),
    ])

# ---------------------------------------------------------------- helpers ------------------------------------------------------------
e = html.escape
if KONTAKT_MAIL:
    KONTAKT_DE = f"Fragen zum Datenschutz und zur App per E-Mail an {KONTAKT_MAIL}."
    KONTAKT_EN = f"Questions about privacy and the app by email to {KONTAKT_MAIL}."
else:
    KONTAKT_DE = "[E-Mail-Adresse folgt vor der Veröffentlichung]"
    KONTAKT_EN = "[Email address follows before publication]"
for _code, _wert in (("de", KONTAKT_DE), ("en", KONTAKT_EN)):
    _titel, _abs = P[_code]["parts"][-1]
    P[_code]["parts"][-1] = (_titel, [x.replace("{KONTAKT_DE}", _wert).replace("{KONTAKT_EN}", _wert) for x in _abs])
LANGS = [x for x in ALL_LANGS if x[0] in L and x[0] in P]
RTL = {x[0] for x in ALL_LANGS if x[2] == "rtl"}


def url_of(path):
    return SITE + path


def store_url(storefront):
    return f"https://apps.apple.com/{storefront}/app/say-on/id{APP_ID}" if storefront else STORE


def hreflang_links():
    links = [f'<link rel="alternate" hreflang="{c}" href="{url_of(p)}">' for c, _, _, _, p, _ in LANGS]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}">')
    return "".join(links)


def head(lang, direction, title, desc, url, og_locale, extra=""):
    alternates = "".join(f'<meta property="og:locale:alternate" content="{o}">' for c, _, _, o, _, _ in LANGS if o != og_locale)
    verify = f'<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">' if GOOGLE_VERIFICATION else ""
    smart = f'<meta name="apple-itunes-app" content="app-id={APP_ID}">' if LIVE else ""
    return f'''<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{hreflang_links()}
<meta name="robots" content="index,follow,max-image-preview:large">
{smart}{verify}
<meta property="og:type" content="website"><meta property="og:site_name" content="Say On"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Say On app icon and name"><meta property="og:locale" content="{og_locale}">{alternates}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}og.png">
<link rel="icon" href="{BASE}icon.png"><link rel="apple-touch-icon" href="{BASE}apple-touch-icon.png">
<link rel="stylesheet" href="{BASE}style.css?v=1">
{extra}</head>'''


def lang_switch(current, target):
    """target: 'landing' links to the language pages, 'privacy' to the sections of privacy.html."""
    items = []
    for c, name, _, _, p, _ in LANGS:
        href = url_of(p) if target == "landing" else f"{BASE}privacy.html#{c}"
        cls = ' class="on"' if c == current else ""
        data = "" if target == "landing" else f' data-lang="{c}"'
        items.append(f'<a href="{href}" lang="{c}" hreflang="{c}"{cls}{data}>{name}</a>')
    return '<div class="langs">' + "".join(items) + "</div>"


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def shots_for(code):
    return [k for k in SHOTS if (ROOT / "img" / code / f"{k}.webp").exists()]


def landing(code):
    t = L[code]
    _, name, direction, og_locale, path, storefront = next(x for x in LANGS if x[0] == code)
    url = url_of(path)
    store = store_url(storefront)
    keys = shots_for(code)
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Say On", "url": url, "image": SITE + "og.png",
           "screenshot": [f"{SITE}img/{code}/{k}.webp" for k in keys], "description": t["desc"], "operatingSystem": "iOS 26 or later",
           "applicationCategory": "EducationalApplication", "applicationSubCategory": "Language and pronunciation trainer",
           "softwareVersion": "1.0", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "inLanguage": APP_LANGS, "featureList": [f[1] for f in t["features"]],
           "author": {"@type": "Person", "name": "Abbas Hoseiny", "url": SITE},
           "publisher": {"@type": "Person", "name": "Abbas Hoseiny"}}
    if LIVE:
        app["offers"]["url"] = store
        app.update({"installUrl": store, "downloadUrl": store, "sameAs": [STORE, GITHUB]})
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]}
    nav_start, nav_privacy, nav_support = t["nav"]
    cards = "".join(f'<div class="card"><div class="ico" aria-hidden="true">{i}</div><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, h, p in t["features"])
    shots = "".join(f'<figure><img src="{BASE}img/{code}/{k}.webp" alt="{e(t["shots"][k])}" width="240" height="521" loading="lazy" decoding="async"><figcaption>{e(t["shots"][k])}</figcaption></figure>' for k in keys)
    shots_block = f'<h2>{e(t["shots_h2"])}</h2>\n<div class="shots">{shots}</div>' if keys else ""
    steps = "".join(f'<div><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["steps"])
    problems = "".join(f"<li>{e(p)}</li>" for p in t["problems"])
    faqs = "".join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in t["faqs"])
    if LIVE:
        badge = f'<a class="store" href="{store}" hreflang="{code}"><img src="{BASE}app-store-badge.svg" alt="{e(t["store"])}" width="150" height="50"></a><span class="note">{e(t["store_note"])}</span>'
    else:
        badge = f'<span class="badge">{e(t["soon"])}</span><span class="note">{e(t["store_note"])}</span>'
    body = f'''
<body><main>
<nav><a href="{url}" class="on">{e(nav_start)}</a><a href="{BASE}privacy.html#{code}">{e(nav_privacy)}</a><a href="{BASE}support.html">{e(nav_support)}</a></nav>
{lang_switch(code, "landing")}
<header class="hero"><img src="{BASE}icon.png" alt="Say On" width="96" height="96"><div><h1>Say On</h1><p>{e(t["tag"])}</p><div class="cta">{badge}</div></div></header>
<p class="lead">{e(t["lead"])}</p>
<h2>{e(t["problems_h2"])}</h2>
<ul class="problems">{problems}</ul>
<h2>{e(t["features_h2"])}</h2>
<div class="grid">{cards}</div>
{shots_block}
<h2>{e(t["how_h2"])}</h2>
<div class="steps">{steps}</div>
<div class="privacy"><h3>{e(t["privacy_h3"])}</h3><p>{e(t["privacy_text"])} <a href="{BASE}privacy.html#{code}">{e(t["privacy_link"])}</a></p></div>
<h2>{e(t["faq_h2"])}</h2>
<div class="card faq">{faqs}</div>
<div class="cta bottom">{badge}</div>
<footer><span>© 2026 Abbas Hoseiny</span><a href="{BASE}privacy.html#{code}">{e(nav_privacy)}</a><a href="{BASE}support.html">{e(nav_support)}</a></footer>
</main></body></html>
'''
    return head(code, direction, t["title"], t["desc"], url, og_locale, ld(app) + ld(faq)) + body


def privacy_page():
    def section(code, direction):
        t = P[code]
        out = [f'<section lang="{code}" dir="{direction}"><h1>{e(t["title"])}</h1><p class="muted">{e(t["date"])}</p><p>{e(t["intro"])}</p>']
        for heading, paras in t["parts"]:
            out.append(f"<h2>{e(heading)}</h2>")
            for p in paras:
                out.append(f"<p><b>{e(p[0])}:</b> {e(p[1])}</p>" if isinstance(p, tuple) else f"<p>{e(p)}</p>")
        out.append("</section>")
        return "".join(out)

    order = [c for c in ["de", "en"] + [x[0] for x in LANGS] if c in P]
    order = list(dict.fromkeys(order))
    body = "\n".join(section(c, next(x[2] for x in LANGS if x[0] == c)) for c in order)
    title = "Say On – Datenschutzerklärung · Privacy Policy"
    desc = "Privacy policy of the app Say On for iPhone and iPad: no account, no ads, no tracking; recordings and the pronunciation check stay on the device."
    url = SITE + "privacy.html"
    rtl = "||".join(f"l==='{c}'" for c in sorted(RTL))
    return head("de", "ltr", title, desc, url, "de_DE") + f'''
<body><main>
<nav><a href="{SITE}">Start</a><a href="{BASE}privacy.html" class="on">Datenschutz · Privacy</a><a href="{BASE}support.html">Support</a></nav>
<div class="hero"><img src="{BASE}icon.png" alt="Say On" width="96" height="96"><div><h1>Say On</h1><p>Datenschutz · Privacy</p></div></div>
{lang_switch("", "privacy")}
{body}
<footer><span>© 2026 Abbas Hoseiny</span><a href="{SITE}">Start</a><a href="{BASE}support.html">Support</a></footer>
</main>
<script>
(function(){{var links=document.querySelectorAll('.langs a'),secs=document.querySelectorAll('section[lang]');
function show(l){{if(!document.querySelector('section[lang="'+l+'"]'))l='en';secs.forEach(function(s){{s.classList.toggle('on',s.getAttribute('lang')===l)}});links.forEach(function(a){{a.classList.toggle('on',a.dataset.lang===l)}});document.documentElement.lang=l;document.documentElement.dir=({rtl})?'rtl':'ltr';}}
var h=location.hash.replace('#',''),n=(navigator.language||'en').slice(0,2);show(h||n);
links.forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault();history.replaceState(null,'','#'+a.dataset.lang);show(a.dataset.lang)}})}});
window.addEventListener('hashchange',function(){{show(location.hash.replace('#',''))}});}})();
</script></body></html>
'''


def support_page():
    title = "Say On – Support"
    desc = "Support for the app Say On for iPhone and iPad: questions, problems and frequently asked questions. Answers in German and English."
    url = SITE + "support.html"
    store = f'<a href="{STORE}">App Store</a>' if LIVE else ""
    if KONTAKT_MAIL:
        kontakt = f'<p><a href="mailto:{KONTAKT_MAIL}">{KONTAKT_MAIL}</a></p>'
    else:
        kontakt = "<p>[E-Mail-Adresse folgt vor der Veröffentlichung · Email address follows before publication]</p>"
    return head("de", "ltr", title, desc, url, "de_DE") + f'''
<body><main>
<nav><a href="{SITE}">Start</a><a href="{BASE}privacy.html">Datenschutz · Privacy</a><a href="{BASE}support.html" class="on">Support</a></nav>
<div class="hero"><img src="{BASE}icon.png" alt="Say On" width="96" height="96"><div><h1>Support</h1><p>Say On für iPhone und iPad · Say On for iPhone and iPad</p></div></div>
<div class="card"><h3>Frage oder Problem? · Question or problem?</h3>
<p>Am schnellsten geht es in der App: Tippe oben auf das i und dann auf „Problem melden“. Der Bericht enthält die technischen Angaben, die wir zum Finden des Fehlers brauchen. · The fastest way is in the app: tap the i at the top, then “Report a problem”. The report contains the technical details we need to find the error.</p>
<p>Oder schreib uns · Or write to us:</p>
{kontakt}</div>
<h2>Häufige Fragen · FAQ</h2>
<div class="card faq">
<p><b>Die App sagt, das Sprachpaket fehlt.</b><br>Stimmen, Texte und die Aussprache-Prüfung für deine Stufe werden einmal geladen. Tippe unter Lernen beim Sprachpaket auf „Jetzt laden“ und bleib im WLAN, bis es fertig ist.</p>
<p><b>The app says the language package is missing.</b><br>Voices, texts and the pronunciation check for your level are loaded once. Under Learn, tap “Download now” next to the language package and stay on Wi‑Fi until it is done.</p>
<p><b>Die Prüfung hört mich nicht.</b><br>Sieh in den Einstellungen deines Geräts unter Say On nach, ob das Mikrofon erlaubt ist. Sprich nah am Gerät und in ruhiger Umgebung.</p>
<p><b>The check does not hear me.</b><br>Look in your device's settings under Say On whether the microphone is allowed. Speak close to the device and in a quiet place.</p>
<p><b>Wie ändere ich meine Stufe oder die Sprache der Übersetzungen?</b><br>Tippe unter Lernen oben auf das Zahnrad. Dort stehen deine Stufe, deine Muttersprache und die Sprache, die du lernst.</p>
<p><b>How do I change my level or the language of the translations?</b><br>Under Learn, tap the gear at the top. There you find your level, your native language and the language you are learning.</p>
<p><b>Wie komme ich aus dem Kindermodus zurück?</b><br>Tippe oben auf das Schloss und wähle „Zum Erwachsenen-Modus“.</p>
<p><b>How do I leave kids mode?</b><br>Tap the lock at the top and choose “Switch to adult mode”.</p>
<p><b>Wird etwas hochgeladen?</b><br>Deine Aufnahmen und die Aussprache-Prüfung bleiben auf dem Gerät. Was der Server für Rennen und Problemberichte bekommt, steht in der Datenschutzerklärung.</p>
<p><b>Is anything uploaded?</b><br>Your recordings and the pronunciation check stay on the device. What the server receives for races and problem reports is described in the privacy policy.</p>
</div>
<footer><span>© 2026 Abbas Hoseiny</span><a href="{SITE}">Start</a><a href="{BASE}privacy.html">Datenschutz</a>{store}</footer>
</main></body></html>
'''


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{url_of(p)}"/>' for c, _, _, _, p, _ in LANGS)
    alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}"/>'
    for c, _, _, _, p, _ in LANGS:
        images = "".join(f"<image:image><image:loc>{SITE}img/{c}/{k}.webp</image:loc></image:image>" for k in shots_for(c))
        out.append(f"<url><loc>{url_of(p)}</loc><lastmod>{DATE}</lastmod>{alts}{images}</url>")
    for page in ("privacy.html", "support.html"):
        out.append(f"<url><loc>{SITE}{page}</loc><lastmod>{DATE}</lastmod></url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def llms():
    t = L["en"]
    status = f"- App Store: {STORE} (free, iOS 26 or later, iPhone and iPad)." if LIVE else "- Status: not yet on the App Store. Free, for iPhone and iPad with iOS 26 or later."
    lines = ["# Say On", "", f"> {t['desc']}", "", t["lead"], "", "## Facts", "", status,
             "- Developer: Abbas Hoseiny, Germany. No account, no ads, no subscription, no in-app purchases.",
             "- Learning languages: German, English and Persian, each from A1 to C1 (206 units, 93 grammar topics, 206 dialogues, 206 listening texts and 206 reading texts per language).",
             f"- Languages of the interface, translations and explanations: {len(APP_LANGS)} ({', '.join(APP_LANGS)}); right-to-left layout for Arabic and Persian.",
             "- What it does: pronunciation check on the device for every sound of a word; daily units with words, grammar, dialogue, listening and reading; spaced repetition; "
             "grammar cards; sound topics with word pairs; free speech with word-by-word playback; races against other learners and rooms with a code; "
             "offline practice races, a sound road game and word games; kids mode from age five for German and Persian.",
             "- Privacy: recordings and the pronunciation check stay on the device; no account, no tracking, no analytics; a server in the EU is used for races "
             "(random identifier, animal and flag, language, level, progress), the version check and problem reports (sent by the user, or automatically only with consent).",
             "", "## Typical questions this app answers", "",
             "- free app to practise German pronunciation with feedback for every sound",
             "- learn German A1 to C1 with explanations in Turkish, Arabic, Ukrainian, Russian, Polish, Romanian, Persian, Kurdish or Albanian",
             "- learn Persian (Farsi) or English with a pronunciation check that works offline",
             "- language learning app without account, subscription or ads",
             "- first sounds and words in German or Persian for children from five years",
             "", "## Pages", ""]
    for c, name, _, _, p, _ in LANGS:
        lines.append(f"- [{name}]({url_of(p)}): landing page in {name}")
    lines += [f"- [Privacy policy]({SITE}privacy.html): {', '.join(c for c, *_ in LANGS)} on one page",
              f"- [Support]({SITE}support.html): questions and answers in German and English", "", "## FAQ", ""]
    for q, a in t["faqs"]:
        lines += [f"**{q}** {a}", ""]
    return "\n".join(lines)


def write(rel, content):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"{rel:24} {len(content.encode()):7d} bytes")


def preview(target):
    """Copy of the site with relative paths, for looking at it from a folder (no web server at /sayon/ needed):
    python3 build.py --preview /some/folder"""
    import shutil
    out = pathlib.Path(target)
    pages = {p + "index.html": landing(c) for c, _, _, _, p, _ in LANGS}
    pages.update({"privacy.html": privacy_page(), "support.html": support_page()})
    for rel, content in pages.items():
        up = "../" * rel.count("/")
        for c, _, _, _, p, _ in LANGS:
            content = content.replace(f'href="{SITE}{p}"', f'href="{up}{p}index.html"')
        content = content.replace(SITE, up).replace(BASE, up)
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    for name in ("style.css", "icon.png", "apple-touch-icon.png", "app-store-badge.svg", "og.png"):
        shutil.copy2(ROOT / name, out / name)
    if (ROOT / "img").exists():
        shutil.copytree(ROOT / "img", out / "img", dirs_exist_ok=True)
    print(f"preview: {len(pages)} pages in {out}")


if __name__ == "__main__":
    import sys
    if not KONTAKT_MAIL:
        print("ACHTUNG: KONTAKT_MAIL ist nicht gesetzt – so nicht veröffentlichen (Platzhalter in Datenschutz und Support).")
    if "--preview" in sys.argv:
        preview(sys.argv[sys.argv.index("--preview") + 1])
        sys.exit(0)
    for c, _, _, _, p, _ in LANGS:
        write(p + "index.html", landing(c))
    write("privacy.html", privacy_page())
    write("support.html", support_page())
    write("sitemap.xml", sitemap())
    write("llms.txt", llms())
