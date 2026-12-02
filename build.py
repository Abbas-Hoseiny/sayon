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
GITHUB = "https://github.com/Abbas-Hoseiny/sayon"
GOOGLE_VERIFICATION = os.environ.get("GOOGLE_SITE_VERIFICATION", "")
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
    lead="Say On is a free language and pronunciation trainer for iPhone and iPad. You hear a word, repeat it, and the app shows you sound by sound what already sounds good and what does not yet. One unit a day takes you through new words, grammar, a dialogue, a listening text and a reading text, from A1 to C1. Translations and explanations come in 13 languages, so beginners understand every step. The pronunciation check runs on your device, and your recordings stay there.",
    problems_h2="When Say On helps",
    problems=["You understand a lot, but people still ask you to repeat yourself, and nobody tells you which sound is the problem.",
              "You are learning German for work, the doctor or the authorities and need words and sentences from real everyday life.",
              "Courses move too fast or too slow for you. You want a few minutes a day at your own level, with repetition at the right time.",
              "You want explanations in your own language, for example Turkish, Arabic, Ukrainian, Russian, Polish, Romanian, Persian, Kurdish or Albanian.",
              "Your child should learn first sounds and words calmly, without ads and without chats."],
    features_h2="What Say On can do",
    features=[("🎧", "Pronunciation, sound by sound", "Say a word and see every sound: what fits and what does not yet. Listen to yourself and to the model voice, slower if you like. The check runs on your device."),
              ("📅", "One unit a day", "Each unit brings new words, a grammar topic, a dialogue, a listening text and a reading text. 206 units per language lead from A1 to C1."),
              ("🔁", "Repetition at the right time", "Words come back when they are due: listen, choose, speak. A review takes about two minutes."),
              ("🧩", "Grammar by tapping", "93 grammar topics per language with more than 3,000 cards: hear the sentence, decide, tap. With translations and explanations in your language."),
              ("🗣️", "The sounds that are hard for you", "Sound topics such as German u and ü or ich and ach, English th, Persian q and kh, each with word pairs to listen to and repeat. In Free Speech you say a whole sentence and listen to every word again."),
              ("🏁", "Races and games", "Race against other learners on your level, or with family and friends in a room with a code. Without internet: practice rivals, the sound road and short word games. Nobody sees your real name."),
              ("🧒", "Kids mode", "From the age of five, for German and Persian: first sounds and words with pictures, stickers and games. The area for parents is behind a lock."),
              ("🔒", "Yours stays yours", "No account, no ads, no tracking. Recordings and your own words stay on your device. Once the language package is loaded, learning works without internet.")],
    shots_h2="Screenshots",
    shots={"lernen": "Learn: today's review and the next unit", "lektion-wort": "New words: hear, see the meaning, repeat",
           "sprechen-wort": "Every sound of a word at a glance", "grammatik": "Grammar cards: listen, decide, tap",
           "rennen": "A race: same track and same tasks for everyone", "kinder-karte": "Kids mode: the map with stations"},
    how_h2="How it works",
    steps=[("Choose your languages", "Pick the language you want to learn and the language for translations. The level test finds your level, and you can change it at any time."),
           ("Load the language package", "Voices, texts and the pronunciation check are loaded once. After that you can learn without internet."),
           ("One unit a day", "Start today's unit. The app remembers where you are and brings every word back at the right time.")],
    privacy_h3="Privacy in one sentence",
    privacy_text="No account, no ads, no tracking: what you say and write stays on your device, and our server is used only for races against others, for the check for a new version and for reports you send yourself.",
    privacy_link="Read the privacy policy",
    faq_h2="Frequently asked questions",
    faqs=[("Is Say On free?", "Yes. Say On is free, without ads, without an account and without a subscription."),
          ("Which languages can I learn?", "German, English and Persian, each from A1 to C1."),
          ("In which languages are the translations and explanations?", "In 13 languages: German, English, Turkish, Arabic, Ukrainian, Russian, Polish, Romanian, Persian, Kurdish, Albanian, Spanish and Italian. The app itself appears in the same language."),
          ("How does the pronunciation check work?", "A speech model on your device listens to your recording and compares every sound with the sound the word should have. You see which sounds fit, and you can listen to yourself and to the model voice. Nothing is uploaded for this."),
          ("Does Say On work without internet?", "Yes, once the language package is loaded. Only races against other people need internet."),
          ("How big is the download?", "The app itself is small. The language package with the pronunciation check, voices and texts for your level is about 0.7 to 0.9 GB. The recordings of higher levels are loaded when you get there."),
          ("Is Say On suitable for children?", "The kids mode is made for children from the age of five, for German and Persian. It has no ads, no chats and no races, and the area for parents is behind a lock."),
          ("What leaves my device?", "Your recordings, the pronunciation check and your own words never do. For online races the server receives a random identifier, your race points and a country flag. A problem report is sent only when you send it. The privacy policy has the details."),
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
              ("🔁", "Wiederholung zur richtigen Zeit", "Wörter kommen zurück, wenn sie fällig sind: hören, wählen, sprechen. Eine Wiederholung dauert etwa zwei Minuten."),
              ("🧩", "Grammatik durch Tippen", "93 Grammatik-Themen je Sprache mit über 3 000 Karten: Satz hören, entscheiden, antippen. Mit Übersetzungen und Erklärungen in deiner Sprache."),
              ("🗣️", "Die Laute, die dir schwerfallen", "Lautthemen wie u und ü oder ich und ach im Deutschen, th im Englischen, q und kh im Persischen, jeweils mit Wortpaaren zum Anhören und Nachsprechen. Bei „Frei sprechen“ sagst du einen ganzen Satz und hörst jedes Wort einzeln nach."),
              ("🏁", "Rennen und Spiele", "Fahr gegen andere Lernende auf deiner Stufe oder mit Familie und Freunden in einem Raum mit Code. Ohne Internet: Übungsgegner, die Lautstraße und kurze Wortspiele. Niemand sieht deinen echten Namen."),
              ("🧒", "Kindermodus", "Ab fünf Jahren, für Deutsch und Persisch: erste Laute und Wörter mit Bildern, Stickern und Spielen. Der Bereich für Eltern liegt hinter einer Sperre."),
              ("🔒", "Deins bleibt deins", "Kein Konto, keine Werbung, kein Tracking. Aufnahmen und eigene Wörter bleiben auf deinem Gerät. Ist das Sprachpaket geladen, geht das Lernen auch ohne Internet.")],
    shots_h2="Bildschirmfotos",
    shots={"lernen": "Lernen: die Wiederholung von heute und die nächste Einheit", "lektion-wort": "Neue Wörter: hören, Bedeutung sehen, nachsprechen",
           "sprechen-wort": "Jeder Laut eines Wortes auf einen Blick", "grammatik": "Grammatik-Karten: hören, entscheiden, antippen",
           "rennen": "Ein Rennen: dieselbe Strecke und dieselben Aufgaben für alle", "kinder-karte": "Kindermodus: die Karte mit den Stationen"},
    how_h2="So geht es",
    steps=[("Sprachen wählen", "Such dir aus, was du lernen willst und in welcher Sprache du die Übersetzungen brauchst. Der Einstufungstest findet deine Stufe, und du kannst sie jederzeit ändern."),
           ("Sprachpaket laden", "Stimmen, Texte und die Aussprache-Prüfung werden einmal geladen. Danach lernst du auch ohne Internet."),
           ("Jeden Tag eine Einheit", "Starte die Einheit von heute. Die App merkt sich, wo du stehst, und bringt jedes Wort zur richtigen Zeit zurück.")],
    privacy_h3="Datenschutz in einem Satz",
    privacy_text="Kein Konto, keine Werbung, kein Tracking: Was du sprichst und schreibst, bleibt auf deinem Gerät, und unser Server wird nur für Rennen gegen andere, für die Prüfung auf eine neue Version und für Berichte gebraucht, die du selbst abschickst.",
    privacy_link="Datenschutzerklärung lesen",
    faq_h2="Häufige Fragen",
    faqs=[("Ist Say On kostenlos?", "Ja. Say On ist kostenlos, ohne Werbung, ohne Konto und ohne Abo."),
          ("Welche Sprachen kann ich lernen?", "Deutsch, Englisch und Persisch, jeweils von A1 bis C1."),
          ("In welchen Sprachen sind die Übersetzungen und Erklärungen?", "In 13 Sprachen: Deutsch, Englisch, Türkisch, Arabisch, Ukrainisch, Russisch, Polnisch, Rumänisch, Persisch, Kurdisch, Albanisch, Spanisch und Italienisch. In derselben Sprache erscheint auch die App."),
          ("Wie funktioniert die Aussprache-Prüfung?", "Ein Sprachmodell auf deinem Gerät hört deine Aufnahme an und vergleicht jeden Laut mit dem Laut, den das Wort haben soll. Du siehst, welche Laute stimmen, und kannst dich selbst und das Vorbild anhören. Dafür wird nichts hochgeladen."),
          ("Geht Say On ohne Internet?", "Ja, sobald das Sprachpaket geladen ist. Nur Rennen gegen andere Menschen brauchen Internet."),
          ("Wie groß ist der Download?", "Die App selbst ist klein. Das Sprachpaket mit Aussprache-Prüfung, Stimmen und Texten für deine Stufe hat etwa 0,7 bis 0,9 GB. Die Aufnahmen höherer Stufen werden geladen, wenn du dort ankommst."),
          ("Ist Say On für Kinder geeignet?", "Der Kindermodus ist für Kinder ab fünf Jahren gemacht, für Deutsch und Persisch. Er hat keine Werbung, keine Chats und keine Rennen, und der Bereich für Eltern liegt hinter einer Sperre."),
          ("Was verlässt mein Gerät?", "Deine Aufnahmen, die Aussprache-Prüfung und deine eigenen Wörter nie. Für Rennen im Internet bekommt der Server eine zufällige Kennung, deine Rennpunkte und eine Länderflagge. Ein Problembericht geht nur raus, wenn du ihn sendest. Einzelheiten stehen in der Datenschutzerklärung."),
          ("Welche Geräte?", "iPhone und iPad mit iOS 26 oder iPadOS 26 oder neuer.")],
)

# ---------------------------------------------------------------- privacy policy ----------------------------------------------------
P = {}

P["de"] = dict(
    title="Datenschutzerklärung", date="Stand: 2. Dezember 2026",
    intro="Say On ist eine App für iPhone und iPad zum Sprachenlernen und zum Üben der Aussprache. Diese Erklärung sagt in einfachen Worten, was mit deinen Daten passiert. Kurz: Was du sprichst und schreibst, bleibt auf deinem Gerät. Unser Server wird nur für Rennen gegen andere, für die Prüfung auf eine neue Version und für Berichte gebraucht, die du selbst abschickst.",
    parts=[
        ("Was auf deinem Gerät bleibt", ["Deine Aufnahmen, die Prüfung deiner Aussprache, dein Lernstand und deine eigenen Wörter werden nur auf deinem Gerät gespeichert und verarbeitet. Die Aussprache-Prüfung rechnet ein Modell auf dem Gerät. Say On hat kein Benutzerkonto, keine Werbung, kein Tracking und keine Analyse-Werkzeuge."]),
        ("Sprachpakete", ["Stimmen, Texte und das Modell für die Aussprache-Prüfung lädt die App als Sprachpaket von GitHub (GitHub, Inc., ein Unternehmen von Microsoft). Dabei erfährt GitHub wie bei jedem Download deine IP-Adresse. Die App sieht dort auch nach, ob es ein neueres Sprachpaket gibt. Dafür gilt die Datenschutzerklärung von GitHub."]),
        ("Spracherkennung von Apple", ["Für „Frei sprechen“ und „Buchstabieren“ nutzt die App die Spracherkennung von iOS auf dem Gerät. Das Sprachpaket dafür lädt iOS einmal von Apple. Deine Aufnahmen gehen dabei nicht an uns."]),
        ("Rennen gegen andere", [
            "Nur wenn du ein öffentliches Rennen oder einen Raum mit Code nutzt, verbindet sich die App mit unserem Server.",
            ("Zufällige Kennung", "Die App erzeugt eine zufällige Kennung. Unter ihr speichert der Server deine Rennpunkte und deine Liga je Stufe. Sie ist mit keinem Namen, keiner E-Mail-Adresse und keinem Konto verbunden."),
            ("Was andere sehen", "Ein Tier und einen Namen aus einer festen Liste der App, zum Beispiel „Schlaue Katze“, und eine Flagge: die deiner Geräteregion oder eine, die du selbst wählst, auch eine neutrale. Freie Texte, Fotos oder Nachrichten gibt es nicht. Reaktionen sind feste Zeichen und eine Hupe."),
            ("Verlauf eines Rennens", "Stationen, Fehler und Reaktionen hält der Server nur für die Dauer des Rennens im Arbeitsspeicher."),
            ("Löschen", "Unter Spielen findest du „Rennpunkte löschen“. Damit entfernt der Server deine Punkte und Ligen."),
        ]),
        ("Neue Version", ["Die App fragt höchstens alle sechs Stunden bei unserem Server nach, ob es eine neuere Version gibt. Dabei wird außer der technisch nötigen IP-Adresse nichts über dich übertragen, und die IP-Adresse wird nicht gespeichert."]),
        ("Problem melden", [
            "Wenn du in der App „Problem melden“ benutzt und den Bericht sendest, geht eine Textdatei an unseren Server.",
            ("Was drinsteht", "Dein Hinweis, die Version der App, Gerätetyp und iOS-Version, die Sprachen und deine Stufe, ob das Mikrofon erlaubt ist, der Zustand der App, die letzten Fehler, der freie Speicher und das technische Protokoll der letzten Stunde."),
            ("Was nicht drinsteht", "Aufnahmen, deine eigenen Wörter und Sätze (sie werden im Protokoll unkenntlich gemacht) und die Kennung der Rennen."),
            ("Was damit passiert", "Der Bericht wird auf unserem Server gespeichert und dient nur dazu, den Fehler zu finden. Eine Kurzfassung (dein Hinweis, Version, Gerätetyp, Sprachen) erhält der Entwickler als Nachricht über den Messenger-Dienst Telegram. Damit niemand den Meldeweg missbraucht, merkt sich der Server die IP-Adresse eines Berichts bis zu 24 Stunden im Arbeitsspeicher."),
            ("Automatische Fehlerberichte", "Beim ersten Start fragt die App, ob sie Fehlerberichte automatisch senden darf. Nur wenn du zustimmst, sendet sie einen solchen Bericht, etwa wenn zu einem eingebauten Satz die Aufnahme fehlt. Du kannst das in den Einstellungen jederzeit ändern („Fehlerberichte automatisch senden“)."),
        ]),
        ("Unser Server", ["Der Server steht in der Europäischen Union (Spanien) beim Anbieter IONOS. Er führt kein Zugriffsprotokoll mit IP-Adressen. Der Dienst für die Rennen schreibt ein technisches Protokoll ohne IP-Adressen (Raumcode, Tiername, Platz, Punkte)."]),
        ("Kindermodus", ["Im Kindermodus gibt es keine Rennen, keine Verweise nach außen und keine Werbung. Der Bereich für Eltern liegt hinter einer Sperre. Von Kindern werden keine Daten erhoben."]),
        ("Berechtigungen", ["Mikrofon: zum Aufnehmen, wenn du sprichst. Spracherkennung: für „Frei sprechen“ und „Buchstabieren“."]),
        ("Sicherung durch iOS", ["Nutzt du die iCloud-Sicherung oder Backups deines Geräts, sichert Apple die Daten der App wie bei jeder anderen App. Die Sprachpakete sind davon ausgenommen. Dafür gilt die Datenschutzerklärung von Apple."]),
        ("Löschen", ["Lernstand, Aufnahmen und eigene Wörter liegen nur auf deinem Gerät. Entfernst du die App, sind sie weg. Rennpunkte löschst du in der App unter Spielen. Einen gesendeten Problembericht löschen wir auf Wunsch: Schreib uns über die Support-Seite, mit Datum und Uhrzeit des Berichts."]),
        ("Deine Rechte", ["Nach der Datenschutz-Grundverordnung hast du das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Widerspruch, und du kannst dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Die Daten zu Rennen und Problemberichten verarbeiten wir, um diese Funktionen bereitzustellen und Fehler zu beheben (Art. 6 Abs. 1 Buchstabe b und f DSGVO), automatische Fehlerberichte nur mit deiner Einwilligung (Buchstabe a)."]),
        ("Änderungen", ["Ändert sich diese Erklärung, wird die neue Fassung hier veröffentlicht. Das Datum oben zeigt den Stand."]),
        ("Kontakt", ["Abbas Hoseiny, Deutschland. Fragen zum Datenschutz über die Support-Seite."]),
    ])

P["en"] = dict(
    title="Privacy Policy", date="Last updated: 2 December 2026",
    intro="Say On is an app for iPhone and iPad for learning languages and practising pronunciation. This policy says in plain words what happens to your data. In short: what you say and write stays on your device. Our server is used only for races against others, for the check for a new version and for reports you send yourself.",
    parts=[
        ("What stays on your device", ["Your recordings, the check of your pronunciation, your learning progress and your own words are stored and processed only on your device. The pronunciation check is computed by a model on the device. Say On has no user account, no advertising, no tracking and no analytics tools."]),
        ("Language packages", ["The app loads voices, texts and the model for the pronunciation check as a language package from GitHub (GitHub, Inc., a Microsoft company). As with every download, GitHub learns your IP address. The app also checks there whether a newer language package exists. GitHub's privacy policy applies to that."]),
        ("Apple's speech recognition", ["For “Free Speech” and “Spelling” the app uses the speech recognition of iOS on the device. iOS downloads the language pack for it once from Apple. Your recordings are not sent to us."]),
        ("Races against others", [
            "Only when you use a public race or a room with a code does the app connect to our server.",
            ("Random identifier", "The app creates a random identifier. Under it the server stores your race points and your league per level. It is not linked to a name, an email address or an account."),
            ("What others see", "An animal and a name from a fixed list in the app, for example “Clever Cat”, and a flag: the one of your device region or one you choose yourself, including a neutral one. There are no free texts, photos or messages. Reactions are fixed symbols and a horn."),
            ("The course of a race", "The server keeps stations, mistakes and reactions in memory only for the duration of the race."),
            ("Deleting", "Under Play you find “Delete race points”. With it the server removes your points and leagues."),
        ]),
        ("New version", ["At most every six hours the app asks our server whether a newer version exists. Apart from the technically necessary IP address nothing about you is transmitted, and the IP address is not stored."]),
        ("Report a problem", [
            "When you use “Report a problem” in the app and send the report, a text file goes to our server.",
            ("What it contains", "Your note, the version of the app, device type and iOS version, the languages and your level, whether the microphone is allowed, the state of the app, the latest errors, free storage and the technical log of the last hour."),
            ("What it does not contain", "Recordings, your own words and sentences (they are made unreadable in the log) and the identifier of the races."),
            ("What happens to it", "The report is stored on our server and serves only to find the error. The developer receives a short version (your note, version, device type, languages) as a message through the messaging service Telegram. To keep the reporting channel from being abused, the server keeps the IP address of a report in memory for up to 24 hours."),
            ("Automatic error reports", "At the first start the app asks whether it may send error reports automatically. Only if you agree does it send such a report, for example when the recording for a built-in sentence is missing. You can change this in the settings at any time (“Send error reports automatically”)."),
        ]),
        ("Our server", ["The server is located in the European Union (Spain) with the provider IONOS. It keeps no access log with IP addresses. The service for the races writes a technical log without IP addresses (room code, animal name, place, points)."]),
        ("Kids mode", ["In kids mode there are no races, no links to the outside and no advertising. The area for parents is behind a lock. No data is collected from children."]),
        ("Permissions", ["Microphone: for recording when you speak. Speech recognition: for “Free Speech” and “Spelling”."]),
        ("Backups by iOS", ["If you use iCloud Backup or back up your device, Apple backs up the app's data like any other app's. The language packages are excluded. Apple's privacy policy applies to that."]),
        ("Deleting", ["Learning progress, recordings and your own words exist only on your device. If you remove the app, they are gone. You delete race points in the app under Play. We delete a problem report you sent on request: write to us through the support page, with the date and time of the report."]),
        ("Your rights", ["Under the General Data Protection Regulation you have the right of access, rectification, erasure, restriction of processing and objection, and you can lodge a complaint with a data protection authority. We process the data on races and problem reports to provide these functions and to fix errors (Art. 6(1)(b) and (f) GDPR), automatic error reports only with your consent (point (a))."]),
        ("Changes", ["If this policy changes, the new version is published here. The date at the top shows its status."]),
        ("Contact", ["Abbas Hoseiny, Germany. Questions about privacy through the support page."]),
    ])

# ---------------------------------------------------------------- helpers ------------------------------------------------------------
e = html.escape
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
    return head("de", "ltr", title, desc, url, "de_DE") + f'''
<body><main>
<nav><a href="{SITE}">Start</a><a href="{BASE}privacy.html">Datenschutz · Privacy</a><a href="{BASE}support.html" class="on">Support</a></nav>
<div class="hero"><img src="{BASE}icon.png" alt="Say On" width="96" height="96"><div><h1>Support</h1><p>Say On für iPhone und iPad · Say On for iPhone and iPad</p></div></div>
<div class="card"><h3>Frage oder Problem? · Question or problem?</h3>
<p>Am schnellsten geht es in der App: Tippe oben auf das i und dann auf „Problem melden“. · The fastest way is in the app: tap the i at the top, then “Report a problem”.</p>
<p>Oder schreib uns hier, wir antworten so schnell wie möglich. · Or write to us here, we answer as quickly as we can.</p>
<p><a href="{GITHUB}/issues/new">Nachricht senden · Send a message</a></p></div>
<h2>Häufige Fragen · FAQ</h2>
<div class="card faq">
<p><b>Die App sagt, das Sprachpaket fehlt.</b><br>Stimmen, Texte und die Aussprache-Prüfung werden einmal geladen. Tippe unter Lernen beim Sprachpaket auf „Jetzt laden“ und bleib im WLAN, bis es fertig ist.</p>
<p><b>The app says the language package is missing.</b><br>Voices, texts and the pronunciation check are loaded once. Under Learn, tap “Download now” next to the language package and stay on Wi‑Fi until it is done.</p>
<p><b>Die Prüfung hört mich nicht.</b><br>Sieh in den Einstellungen deines Geräts unter Say On nach, ob das Mikrofon erlaubt ist. Sprich nah am Gerät und in ruhiger Umgebung.</p>
<p><b>The check does not hear me.</b><br>Look in your device's settings under Say On whether the microphone is allowed. Speak close to the device and in a quiet place.</p>
<p><b>Wie ändere ich meine Stufe oder die Sprache der Übersetzungen?</b><br>Tippe oben auf das Zahnrad. Dort stehen deine Stufe, deine Muttersprache und die Sprache, die du lernst.</p>
<p><b>How do I change my level or the language of the translations?</b><br>Tap the gear at the top. There you find your level, your native language and the language you are learning.</p>
<p><b>Wie komme ich aus dem Kindermodus zurück?</b><br>Tippe oben auf das Schloss, löse die Aufgabe für Eltern und wähle „Zum Erwachsenen-Modus“.</p>
<p><b>How do I leave kids mode?</b><br>Tap the lock at the top, solve the task for parents and choose “Switch to adult mode”.</p>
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
             "- Privacy: recordings, the pronunciation check and the user's own words stay on the device; no tracking, no analytics; a server in the EU is used only for races "
             "(random identifier, points, flag), the version check and problem reports the user sends.",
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
    if "--preview" in sys.argv:
        preview(sys.argv[sys.argv.index("--preview") + 1])
        sys.exit(0)
    for c, _, _, _, p, _ in LANGS:
        write(p + "index.html", landing(c))
    write("privacy.html", privacy_page())
    write("support.html", support_page())
    write("sitemap.xml", sitemap())
    write("llms.txt", llms())
