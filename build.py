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
# E-Mail-Adresse für Support und Datenschutz, von Abbas am 02.12.2026 festgelegt. Mit None zeigen die Seiten einen
# Platzhalter und dürfen so NICHT veröffentlicht werden. Ein GitHub-Issue allein genügt nicht: Es ist öffentlich und
# braucht ein Konto; für Auskunft und Löschung braucht es einen privaten Weg.
KONTAKT_MAIL = "abbas@hoseiny.de"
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

L["tr"] = dict(
    title="Say On – Almanca, İngilizce ve Farsça konuşmayı her sesi ayrı ayrı çalışarak öğren",
    desc="iPhone ve iPad için ücretsiz dil ve telaffuz uygulaması. Dinle, tekrar et ve hangi sesleri doğru çıkardığını tek tek gör. A1’den C1’e Almanca, İngilizce ve Farsça, 13 dilde açıklama. Hesap, abonelik ve reklam yok.",
    nav=("Ana sayfa", "Gizlilik", "Destek"),
    tag="Dinle, tekrar et ve hangi sesleri şimdiden doğru çıkardığını duy.",
    store="App Store’dan indir",
    soon="Yakında App Store’da",
    store_note="Ücretsiz · iOS 26 veya üzeri · iPhone ve iPad · Hesap gerekmez",
    lead="Say On, iPhone ve iPad için ücretsiz bir dil ve telaffuz uygulaması. Bir kelimeyi dinleyip tekrar edersin. Uygulama, hangi sesleri doğru çıkardığını ve hangileri üzerinde biraz daha çalışman gerektiğini tek tek gösterir. A1’den C1’e kadar her gün bir ünitede yeni kelimeler, dil bilgisi, bir diyalog, bir dinleme metni ve bir okuma metniyle çalışırsın. Çeviriler ve açıklamalar 13 dilde sunulur, böylece yeni başlayanlar da her adımı anlayabilir. Telaffuz kontrolü cihazında yapılır ve ses kayıtların cihazında kalır.",
    problems_h2="Say On ne zaman işe yarar?",
    problems=[
        "Söylenenlerin büyük bir kısmını anlıyorsun ama insanlar hâlâ söylediklerini tekrarlamanı istiyor. Hangi sesi yanlış çıkardığını da kimse söylemiyor.",
        "İş, doktor randevuları veya resmî işlemler için Almanca öğreniyorsun ve günlük hayatta kullanılan kelime ve cümlelere ihtiyacın var.",
        "Kurslar sana çok hızlı ya da çok yavaş geliyor. Her gün birkaç dakika kendi seviyende çalışmak ve öğrendiklerini doğru zamanda tekrar etmek istiyorsun.",
        "Açıklamaları kendi dilinde, örneğin Türkçe, Arapça, Ukraynaca, Rusça, Lehçe, Rumence, Farsça, Kürtçe veya Arnavutça okumak istiyorsun.",
        "Çocuğunun ilk sesleri ve kelimeleri reklamsız, sohbet özelliği olmadan, rahatça öğrenmesini istiyorsun.",
    ],
    features_h2="Say On ile neler yapabilirsin?",
    features=[
        ("🎧", "Her ses için telaffuz alıştırması", "Bir kelime söyle ve hangi sesleri doğru çıkardığını, hangileri üzerinde biraz daha çalışman gerektiğini tek tek gör. Kendi sesini ve örnek okunuşu dinle. İstersen daha yavaş dinleyebilirsin. Kontrol cihazında yapılır."),
        ("📅", "Her gün bir ünite", "Her ünitede yeni kelimeler, bir dil bilgisi konusu, bir diyalog, bir dinleme metni ve bir okuma metni var. Her dilde 206 üniteyle A1’den C1’e ilerlersin."),
        ("🔁", "Doğru zamanda tekrar", "Tekrar zamanı gelen kelimeler yeniden karşına çıkar. Dinle, seç ve söyle. Her tekrarda en fazla on kelime var."),
        ("🧩", "Dokunarak dil bilgisi", "Her dilde 93 dil bilgisi konusu ve 3.000’den fazla kart var. Cümleyi dinle, karar ver ve dokun. B1 seviyesine kadar kendi dilinde çeviriler ve açıklamalar da var."),
        ("🗣️", "Zorlandığın sesler", "Almancada u ve ü ya da ich ve ach, İngilizcede th, Farsçada q ve kh gibi sesleri çalış. Her konu için dinleyip tekrar edebileceğin kelime çiftleri var. Serbest konuşma bölümünde bir cümlenin tamamını söyleyip her kelimeyi yeniden dinleyebilirsin."),
        ("🏁", "Yarışlar ve oyunlar", "Seninle aynı seviyede dil öğrenen kişilerle yarışabilir ya da ailenle ve arkadaşlarınla bir oda kodu kullanarak yarışabilirsin. İnternet bağlantısı olmadan da antrenman rakipleriyle yarışabilir, Ses Yolu’nda ilerleyebilir ve kısa kelime oyunları oynayabilirsin. Gerçek adını kimse görmez."),
        ("🧒", "Çocuk modu", "Beş yaş ve üzeri çocuklar, Almanca ve Farsça öğrenmeye resimler, çıkartmalar ve oyunlarla ilk ses ve kelimeleri çalışarak başlar. Ebeveynler için ayrı bir bölüm var."),
        ("🔒", "Sesin sende kalır", "Hesap, reklam ve takip yok. Ses kayıtların cihazında kalır ve telaffuz kontrolü cihazında yapılır. Seviyene uygun dil paketi indirildikten sonra internet olmadan öğrenebilirsin."),
    ],
    shots_h2="Ekran görüntüleri",
    shots={
        "lernen": "Öğren sekmesinde bugünkü tekrar ve sıradaki ünite",
        "lektion-wort": "Yeni kelimeleri dinle, anlamlarını gör ve tekrar et",
        "sprechen-wort": "Bir kelimenin tüm sesleri tek bakışta",
        "grammatik": "Dil bilgisi kartlarıyla çalışırken cümleyi dinle, karar ver ve dokun.",
        "rennen": "Yarışta herkes için aynı parkur ve aynı görevler",
        "kinder-karte": "Çocuk modu haritası ve durakları",
    },
    how_h2="Nasıl çalışır?",
    steps=[
        ("Dillerini seç", "Öğrenmek istediğin dili ve çevirileri görmek istediğin dili seç. Seviye testi seviyeni belirler. Seviyeni istediğin zaman değiştirebilirsin."),
        ("Dil paketini indir", "Seviyene ait sesler, metinler ve telaffuz kontrolü bir kez indirilir. Ardından internet olmadan öğrenebilirsin. Yeni bir seviyeye ulaştığında o seviyenin ses kayıtları Wi‑Fi üzerinden indirilir."),
        ("Her gün bir ünite", "Bugünkü üniteye başla. Uygulama nerede kaldığını hatırlar ve her kelimeyi tekrar zamanı geldiğinde yeniden karşına çıkarır."),
    ],
    privacy_h3="Kısaca gizlilik",
    privacy_text="Hesap, reklam ve takip yok. Ses kayıtların cihazında kalır ve telaffuz kontrolü cihazında yapılır. Sunucumuzu diğer oyuncularla yarışmak, yeni sürüm olup olmadığını kontrol etmek ve gönderdiğin sorun bildirimlerini almak için kullanıyoruz. Otomatik hata raporları da izin verdiysen sunucumuza gönderilir.",
    privacy_link="Gizlilik politikasını oku",
    faq_h2="Sık sorulan sorular",
    faqs=[
        ("Say On ücretsiz mi?", "Evet. Say On ücretsizdir. Reklam yoktur, hesap ve abonelik gerekmez."),
        ("Hangi dilleri öğrenebilirim?", "Almanca, İngilizce ve Farsça öğrenebilirsin. Üç dilde de A1’den C1’e kadar ilerleyebilirsin."),
        ("Çeviriler ve açıklamalar hangi dillerde?", "Çeviriler ve açıklamalar 13 dilde sunulur: Almanca, İngilizce, Türkçe, Arapça, Ukraynaca, Rusça, Lehçe, Rumence, Farsça, Kürtçe, Arnavutça, İspanyolca ve İtalyanca. Uygulamanın arayüzü de seçtiğin dilde görünür."),
        ("Telaffuz kontrolü nasıl çalışır?", "Cihazındaki bir konuşma modeli ses kaydını dinler ve çıkardığın her sesi kelimenin doğru okunuşundaki karşılığıyla karşılaştırır. Hangi sesleri doğru çıkardığını görebilir, kendi sesini ve örnek okunuşu dinleyebilirsin. Bu işlem için hiçbir veri yüklenmez."),
        ("Say On internet olmadan çalışır mı?", "Evet. Dil paketi indirildikten sonra kendi seviyende internet olmadan çalışabilirsin. Diğer kişilerle yarışmak, yeni bir seviyenin ses kayıtlarını indirmek ve Serbest konuşma ile Harf harf söyleme özelliklerini ilk kez kullanmak için internet gerekir."),
        ("İndirme boyutu ne kadar?", "Uygulamanın kendi boyutu küçüktür. Seviyene ait telaffuz kontrolünü, sesleri ve metinleri içeren dil paketi, dile ve seviyeye bağlı olarak yaklaşık 0,7 ila 1,1 GB boyutundadır. Sonraki seviyelerin ses kayıtları, o seviyelere ulaştığında Wi‑Fi üzerinden indirilir."),
        ("Say On çocuklar için uygun mu?", "Çocuk modu, beş yaş ve üzeri çocuklara Almanca ve Farsça öğretmek için tasarlandı. Bu modda reklam, sohbet ve yarış yok. Ebeveynler için ayrı bir bölüm var."),
        ("Cihazımdan hangi veriler gönderilir?", "Ses kayıtların ve telaffuz değerlendirmen hiçbir zaman cihazından dışarı gönderilmez. Çevrim içi yarışlarda sunucuya rastgele bir tanımlayıcı, hayvanın, bayrağın, dilin, seviyen ve yarıştaki ilerlemen iletilir. Bildirimi gönderdiğinde sunucuya ulaşır. İzin verdiysen hata raporları otomatik olarak da gönderilir. Bir yapay zekâ sohbetine kelime listesi hazırlatmak istersen uygulama seçtiğin sohbeti isteğinle birlikte açar. Ayrıntılar gizlilik politikasında yer alır."),
        ("Hangi cihazlarda çalışır?", "iOS 26 veya üzeri yüklü iPhone’larda ve iPadOS 26 veya üzeri yüklü iPad’lerde çalışır."),
    ],
)

L["ar"] = dict(
    title="Say On – تعلّم التحدث بالألمانية والإنجليزية والفارسية، صوتًا تلو الآخر",
    desc="تطبيق مجاني لتعلّم اللغات والتدرّب على النطق على iPhone وiPad. استمع وكرّر، وسترى لكل صوت ما إذا كنت تنطقه جيدًا. الألمانية والإنجليزية والفارسية من A1 إلى C1، مع شروح بـ13 لغة. بلا حساب أو اشتراك أو إعلانات.",
    nav=("الرئيسية", "الخصوصية", "الدعم"),
    tag="استمع وكرّر، واسمع ما تنطقه جيدًا.",
    store="نزّل من App Store",
    soon="قريبًا على App Store",
    store_note="مجاني · iOS 26 أو أحدث · iPhone وiPad · بلا حساب",
    lead="Say On تطبيق مجاني لتعلّم اللغات والتدرّب على النطق على iPhone وiPad. تسمع كلمة وتكرّرها، فيبيّن لك التطبيق، صوتًا تلو الآخر، ما تنطقه جيدًا وما يحتاج إلى مزيد من التدريب. تدرس وحدة واحدة يوميًا، فيها كلمات جديدة وقواعد وحوار ونص للاستماع وآخر للقراءة، من A1 إلى C1. تتوفر الترجمات والشروح بـ13 لغة حتى يفهم المبتدئون كل خطوة. يُفحص نطقك على جهازك وتبقى تسجيلاتك عليه.",
    problems_h2="متى يفيدك Say On؟",
    problems=[
        "تفهم الكثير، ومع ذلك يطلب منك الناس أن تكرّر ما قلته، ولا يخبرك أحد أيّ صوت في نطقك يسبّب المشكلة.",
        "تتعلّم الألمانية للعمل أو لزيارة الطبيب أو للتعامل مع الجهات الرسمية، وتحتاج إلى كلمات وجمل تُستخدم فعلًا في الحياة اليومية.",
        "تجد الدورات أسرع أو أبطأ مما يناسبك. تريد أن تتدرّب بضع دقائق يوميًا بما يناسب مستواك، وأن تراجع ما تعلّمته في الوقت المناسب.",
        "تريد شروحًا بلغتك، مثل التركية أو العربية أو الأوكرانية أو الروسية أو البولندية أو الرومانية أو الفارسية أو الكردية أو الألبانية.",
        "تريد أن يتعلّم طفلك نطق الأصوات والكلمات الأولى بهدوء، بلا إعلانات أو دردشات.",
    ],
    features_h2="ماذا يقدّم Say On؟",
    features=[
        ("🎧", "النطق صوتًا تلو الآخر", "انطق كلمة، وسترى لكل صوت فيها ما إذا كنت تنطقه جيدًا أو تحتاج إلى مزيد من التدريب عليه. استمع إلى تسجيلك وإلى النطق النموذجي، ويمكنك الاستماع بسرعة أبطأ إن شئت. يُفحص نطقك على جهازك."),
        ("📅", "وحدة واحدة يوميًا", "تضمّ كل وحدة كلمات جديدة وموضوعًا في القواعد وحوارًا ونصًا للاستماع وآخر للقراءة. في كل لغة، تأخذك 206 وحدات من مستوى A1 إلى مستوى C1."),
        ("🔁", "المراجعة في الوقت المناسب", "تظهر الكلمات مجددًا عندما يحين موعد مراجعتها. استمع واختر وانطق. تضمّ كل مراجعة عشر كلمات على الأكثر."),
        ("🧩", "تدرّب على القواعد باللمس", "93 موضوعًا في القواعد لكل لغة، مع أكثر من 3,000 بطاقة. استمع إلى الجملة وحدّد إجابتك واضغط عليها. تتوفر ترجمات وشروح بلغتك حتى مستوى B1."),
        ("🗣️", "الأصوات التي يصعب عليك نطقها", "تدرّب على أصوات مثل u وü أو ich وach في الألمانية، وth في الإنجليزية، وq وkh في الفارسية. لكل موضوع أزواج من الكلمات تستمع إليها وتكرّرها. في «التحدث الحر»، تنطق جملة كاملة ثم تستمع إلى كل كلمة منها مجددًا."),
        ("🏁", "سباقات وألعاب", "تسابق مع متعلّمين آخرين في مستواك، أو مع العائلة والأصدقاء في غرفة لها رمز دخول. وبدون إنترنت، يمكنك التدرّب مع منافسين واللعب في «طريق الأصوات» وتجربة ألعاب كلمات قصيرة. لا أحد يرى اسمك الحقيقي."),
        ("🧒", "وضع الأطفال", "للأطفال من سن الخامسة، لتعلّم الأصوات والكلمات الأولى بالألمانية والفارسية مع الصور والملصقات والألعاب. وللوالدين قسم خاص بهم."),
        ("🔒", "صوتك يبقى معك", "بلا حساب أو إعلانات أو تتبّع. تبقى تسجيلاتك وعملية فحص النطق على جهازك. بعد تنزيل حزمة اللغة لمستواك، يمكنك التعلّم دون إنترنت."),
    ],
    shots_h2="لقطات الشاشة",
    shots={
        "lernen": "تعلّم — مراجعة اليوم والوحدة التالية",
        "lektion-wort": "كلمات جديدة — استمع إليها، واطّلع على معناها، وكرّرها.",
        "sprechen-wort": "كل أصوات الكلمة في لمحة",
        "grammatik": "بطاقات القواعد — استمع وحدّد إجابتك واضغط عليها",
        "rennen": "سباق بالمسار نفسه والمهام نفسها للجميع",
        "kinder-karte": "وضع الأطفال — خريطة المحطات",
    },
    how_h2="كيف يعمل التطبيق؟",
    steps=[
        ("اختر لغاتك", "اختر اللغة التي تريد تعلّمها واللغة التي تريد الترجمات بها. يحدّد اختبار تحديد المستوى مستواك، ويمكنك تغييره في أي وقت."),
        ("نزّل حزمة اللغة", "تُنزّل التسجيلات الصوتية والنصوص وميزة فحص النطق الخاصة بمستواك مرة واحدة. بعدها يمكنك التعلّم دون إنترنت. وعندما تصل إلى مستوى جديد، تُنزّل تسجيلاته عبر Wi‑Fi."),
        ("وحدة واحدة يوميًا", "ابدأ وحدة اليوم. يتذكّر التطبيق أين توقّفت ويعرض لك كل كلمة من جديد في الوقت المناسب."),
    ],
    privacy_h3="الخصوصية في جملة واحدة",
    privacy_text="لا يتطلب التطبيق حسابًا، ولا يعرض إعلانات أو يتتبّعك، وتبقى تسجيلاتك وعملية فحص النطق على جهازك. يُستخدم خادمنا للسباقات مع الآخرين، وللتحقق من توفر إصدار جديد، ولاستلام تقارير المشكلات التي ترسلها وتقارير الأخطاء التلقائية إذا سمحت بإرسالها.",
    privacy_link="اقرأ سياسة الخصوصية",
    faq_h2="الأسئلة الشائعة",
    faqs=[
        ("هل Say On مجاني؟", "نعم. Say On مجاني، بلا إعلانات أو حساب أو اشتراك."),
        ("ما اللغات التي يمكنني تعلّمها؟", "الألمانية والإنجليزية والفارسية، وكلّ منها من A1 إلى C1."),
        ("ما اللغات التي تتوفر بها الترجمات والشروح؟", "تتوفر بـ13 لغة هي الألمانية والإنجليزية والتركية والعربية والأوكرانية والروسية والبولندية والرومانية والفارسية والكردية والألبانية والإسبانية والإيطالية. وتظهر واجهة التطبيق باللغة نفسها."),
        ("كيف يعمل فحص النطق؟", "يحلّل نموذج للكلام يعمل على جهازك تسجيلك ويقارن كل صوت فيه بالصوت المتوقّع في موضعه من الكلمة. ترى أيّ الأصوات تنطقها جيدًا، ويمكنك الاستماع إلى تسجيلك وإلى النطق النموذجي. لا يُرفع أيّ شيء من جهازك لإجراء هذا الفحص."),
        ("هل يعمل Say On دون إنترنت؟", "نعم، يمكنك استخدامه على مستواك بعد تنزيل حزمة اللغة. تحتاج إلى الإنترنت للسباق مع أشخاص آخرين، ولتنزيل تسجيلات مستوى جديد، ولأول استخدام لكل من «التحدث الحر» و«التهجئة»."),
        ("ما حجم التنزيل؟", "حجم التطبيق نفسه صغير. يبلغ حجم حزمة اللغة، التي تضمّ ميزة فحص النطق والتسجيلات الصوتية والنصوص الخاصة بمستواك، نحو 0.7 إلى 1.1 غيغابايت، بحسب اللغة والمستوى. تُنزّل تسجيلات المستويات التالية عبر Wi‑Fi عند الوصول إليها."),
        ("هل Say On مناسب للأطفال؟", "«وضع الأطفال» مصمّم للأطفال من سن الخامسة لتعلّم الألمانية والفارسية. لا يتضمن إعلانات أو دردشات أو سباقات، وللوالدين قسم خاص بهم."),
        ("ما البيانات التي تغادر جهازي؟", "لا تغادر تسجيلاتك جهازك مطلقًا، ويُجرى فحص النطق بالكامل عليه. في السباقات عبر الإنترنت، يتلقى الخادم معرّفًا عشوائيًا والحيوان والعلم الخاصين بك ولغتك ومستواك ومدى تقدّمك في السباق. تصلنا بلاغات المشكلات التي ترسلها بنفسك، ولا تُرسَل تقارير الأخطاء تلقائيًا إلا إذا سمحت بذلك. إذا طلبت إنشاء قائمة كلمات باستخدام محادثة مع الذكاء الاصطناعي، يفتح التطبيق خدمة المحادثة التي تختارها ويمرّر إليها طلبك. تجد التفاصيل في سياسة الخصوصية."),
        ("ما الأجهزة المدعومة؟", "أجهزة iPhone التي تعمل بنظام iOS 26 أو أحدث، وأجهزة iPad التي تعمل بنظام iPadOS 26 أو أحدث."),
    ],
)

L["uk"] = dict(
    title="Say On – вчіться говорити німецькою, англійською та перською, звук за звуком",
    desc="Безкоштовний застосунок для вивчення мов і тренування вимови на iPhone та iPad. Слухайте, повторюйте й перевіряйте вимову кожного звука. Німецька, англійська та перська від A1 до C1, пояснення 13 мовами. Без облікового запису, підписки й реклами.",
    nav=("Головна", "Конфіденційність", "Підтримка"),
    tag="Слухайте, повторюйте й прислухайтеся до того, що вже звучить правильно.",
    store="Завантажити в App Store",
    soon="Незабаром в App Store",
    store_note="Безкоштовно · iOS 26 або новіша версія · iPhone та iPad · Без облікового запису",
    lead="Say On — безкоштовний застосунок для вивчення мов і тренування вимови на iPhone та iPad. Ви слухаєте слово й повторюєте його, а застосунок показує, які звуки вже добре виходять, а над якими ще треба попрацювати. Ви проходите по одному уроку на день від A1 до C1. У кожному є нові слова, граматика, діалог, текст для аудіювання й текст для читання. Переклади й пояснення доступні 13 мовами, тож навіть початківці розуміють кожен крок. Застосунок перевіряє вимову на вашому пристрої, і записи голосу залишаються на ньому.",
    problems_h2="Коли допоможе Say On",
    problems=[
        "Ви багато розумієте, але співрозмовники все одно перепитують, і ніхто не каже, у якому звуці проблема.",
        "Ви вчите німецьку для роботи, візитів до лікаря чи звернень до державних установ і хочете знати слова та речення, які знадобляться в цих повсякденних ситуаціях.",
        "На курсах матеріал проходять надто швидко або надто повільно для вас. Ви хочете займатися кілька хвилин на день на своєму рівні й повторювати вивчене вчасно.",
        "Ви хочете отримувати пояснення своєю мовою, наприклад турецькою, арабською, українською, російською, польською, румунською, перською, курдською чи албанською.",
        "Ви хочете, щоб ваша дитина спокійно вчила перші звуки й слова, без реклами та чатів.",
    ],
    features_h2="Що вміє Say On",
    features=[
        ("🎧", "Вимова звук за звуком", "Вимовте слово, і застосунок покаже, які звуки вже виходять правильно, а над якими ще треба попрацювати. Ви побачите оцінку кожного звука. Послухайте свій запис і зразок вимови, за бажанням у повільнішому темпі. Перевірка відбувається на вашому пристрої."),
        ("📅", "Один урок на день", "У кожному уроці є нові слова, граматична тема, діалог, текст для аудіювання й текст для читання. Для кожної мови передбачено 206 уроків від A1 до C1."),
        ("🔁", "Повторення в потрібний момент", "Слова з’являються знову, коли настає час їх повторити. Слухайте, вибирайте й вимовляйте слова. За одне заняття з повторення — щонайбільше десять слів."),
        ("🧩", "Граматика одним дотиком", "Для кожної мови є 93 граматичні теми й понад 3 000 карток. Послухайте речення, виберіть відповідь і торкніться її. Переклади й пояснення вашою мовою доступні до рівня B1 включно."),
        ("🗣️", "Звуки, які вам даються важко", "Тренуйте, наприклад, німецькі u та ü або звуки в ich та ach, англійське th, перські q та kh. Для кожної теми є пари слів, які можна слухати й повторювати. У режимі «Вільне мовлення» ви вимовляєте ціле речення й можете окремо прослухати кожне слово ще раз."),
        ("🏁", "Перегони та ігри", "Змагайтеся з іншими, хто вчиться на вашому рівні, або з рідними й друзями в кімнаті з кодом. Без інтернету можна змагатися з тренувальними суперниками, проходити «Дорогу звуків» і грати в короткі ігри зі словами. Вашого справжнього імені ніхто не бачить."),
        ("🧒", "Дитячий режим", "Для дітей від п’яти років, які вчать німецьку або перську. Перші звуки й слова вивчають із картинками, наліпками та іграми. Для батьків є окремий розділ «Для батьків»."),
        ("🔒", "Ваш голос залишається з вами", "Без облікового запису, реклами й відстеження. Записи голосу залишаються на вашому пристрої, і там само перевіряється вимова. Після завантаження мовного пакета для вашого рівня можна вчитися без інтернету."),
    ],
    shots_h2="Знімки екрана",
    shots={
        "lernen": "«Вчити» — повторення на сьогодні й наступний урок",
        "lektion-wort": "Нові слова — послухайте слово, подивіться, що воно означає, і повторіть",
        "sprechen-wort": "Усі звуки слова з одного погляду",
        "grammatik": "Граматичні картки — послухайте, виберіть відповідь і торкніться її",
        "rennen": "Перегони – однакова траса й однакові завдання для всіх",
        "kinder-karte": "«Дитячий режим» – карта зі станціями",
    },
    how_h2="Як це працює",
    steps=[
        ("Виберіть мови", "Виберіть мову, яку хочете вивчати, і мову перекладу. Тест визначить ваш рівень, і ви можете змінити його будь-коли."),
        ("Завантажте мовний пакет", "Записи голосів, тексти й засіб перевірки вимови для вашого рівня завантажуються один раз. Після цього можна вчитися без інтернету. Коли ви переходите на новий рівень, його аудіозаписи завантажуються через Wi‑Fi."),
        ("Один урок на день", "Розпочніть сьогоднішній урок. Застосунок запам’ятає, де ви зупинилися, і в потрібний момент запропонує повторити кожне слово."),
    ],
    privacy_h3="Конфіденційність одним реченням",
    privacy_text="Застосунок не потребує облікового запису, не показує реклами й не відстежує вас, а записи голосу й перевірка вимови залишаються на вашому пристрої. Наш сервер використовується для перегонів з іншими учасниками, перевірки наявності нової версії та отримання повідомлень про проблеми, які ви надсилаєте самостійно, а також автоматичних звітів про помилки, якщо ви дозволили їх надсилати.",
    privacy_link="Читати політику конфіденційності",
    faq_h2="Поширені запитання",
    faqs=[
        ("Чи безкоштовний Say On?", "Так. Say On безкоштовний, без реклами, облікового запису й підписки."),
        ("Які мови можна вивчати?", "Німецьку, англійську та перську, кожну від A1 до C1."),
        ("Якими мовами доступні переклади й пояснення?", "13 мовами – німецькою, англійською, турецькою, арабською, українською, російською, польською, румунською, перською, курдською, албанською, іспанською та італійською. Інтерфейс застосунку відображається тією самою мовою."),
        ("Як перевіряється вимова?", "Мовленнєва модель на вашому пристрої аналізує запис і порівнює кожен звук із тим, як він має звучати в цьому слові. Ви бачите, які звуки вимовили правильно, і можете послухати свій запис та зразок вимови. Для цього нічого не передається з пристрою."),
        ("Чи працює Say On без інтернету?", "Так, на вашому рівні після завантаження мовного пакета. Інтернет потрібен для перегонів з іншими людьми, завантаження аудіозаписів нового рівня та першого використання функцій «Вільне мовлення» і «Диктування по літерах»."),
        ("Який обсяг завантаження?", "Сам застосунок невеликий. Обсяг мовного пакета із засобом перевірки вимови, записами голосів і текстами для вашого рівня становить приблизно від 0,7 до 1,1 ГБ залежно від мови й рівня. Аудіозаписи наступних рівнів завантажуються через Wi‑Fi, коли ви до них доходите."),
        ("Чи підходить Say On дітям?", "Дитячий режим створено для дітей від п’яти років, які вчать німецьку або перську. У ньому немає реклами, чатів і перегонів. Для батьків є окремий розділ «Для батьків»."),
        ("Які дані передаються з мого пристрою?", "Ваші записи й результати перевірки вимови ніколи не передаються з пристрою. Під час онлайн-перегонів сервер отримує випадковий ідентифікатор, вашу тваринку й прапор, вашу мову й рівень, а також дані про ваш прогрес у перегонах. Повідомлення про проблему надходить, коли ви його надсилаєте, а звіти про помилки можуть надсилатися автоматично, якщо ви це дозволили. Якщо ви доручаєте чату зі ШІ створити список слів, застосунок відкриває вибраний вами чат із вашим запитом. Докладніше про це йдеться в політиці конфіденційності."),
        ("Які пристрої підтримуються?", "iPhone з iOS 26 або новішою версією та iPad з iPadOS 26 або новішою версією."),
    ],
)

L["ru"] = dict(
    title="Say On — учитесь говорить по-немецки, по-английски и по-персидски, звук за звуком",
    desc="Бесплатный тренажёр для изучения языков и отработки произношения на iPhone и iPad. Слушайте, повторяйте и смотрите, как у вас получается каждый звук. Немецкий, английский и персидский от A1 до C1, объяснения на 13 языках. Без аккаунта, подписки и рекламы.",
    nav=("Главная", "Конфиденциальность", "Поддержка"),
    tag="Слушайте, повторяйте и услышите, что уже звучит правильно.",
    store="Загрузить в App Store",
    soon="Скоро в App Store",
    store_note="Бесплатно · iOS 26 или новее · iPhone и iPad · Без аккаунта",
    lead="Say On — бесплатный тренажёр для изучения языков и отработки произношения на iPhone и iPad. Вы слушаете слово, повторяете его, а приложение показывает по каждому звуку, что уже получается и над чем ещё нужно поработать. Занимайтесь по одному уроку в день, чтобы пройти путь от A1 до C1. В каждом уроке вас ждут новые слова, грамматика, диалог, текст для аудирования и текст для чтения. Переводы и объяснения доступны на 13 языках, чтобы начинающим был понятен каждый шаг. Произношение проверяется на вашем устройстве, и записи остаются там же.",
    problems_h2="Когда поможет Say On",
    problems=[
        "Вы многое понимаете, но вас всё ещё переспрашивают, и никто не говорит, какой звук вы произносите неправильно.",
        "Вы учите немецкий для работы, походов к врачу или обращений в госучреждения. Вам нужны слова и фразы, которые пригодятся в повседневной жизни.",
        "Курсы идут слишком быстро или слишком медленно. Вы хотите заниматься по несколько минут в день на своём уровне и повторять пройденное вовремя.",
        "Вам нужны объяснения на вашем языке, например на турецком, арабском, украинском, русском, польском, румынском, персидском, курдском или албанском.",
        "Вы хотите, чтобы ваш ребёнок спокойно осваивал первые звуки и слова без рекламы и чатов.",
    ],
    features_h2="Возможности Say On",
    features=[
        ("🎧", "Отработка произношения звук за звуком", "Произнесите слово и посмотрите, какие звуки уже получаются, а какие пока нет. Послушайте свою запись и образец произношения. Если хотите, замедлите воспроизведение. Проверка выполняется на вашем устройстве."),
        ("📅", "Один урок в день", "В каждом уроке есть новые слова, грамматическая тема, диалог, текст для аудирования и текст для чтения. Для каждого языка предусмотрено 206 уроков от A1 до C1."),
        ("🔁", "Повторение в нужный момент", "Приложение снова показывает слова, когда пора их повторить. Слушайте, выбирайте и произносите. За один сеанс повторения — не больше десяти слов."),
        ("🧩", "Грамматика в заданиях с выбором ответа", "Для каждого языка — 93 грамматические темы и более 3 000 карточек. Послушайте предложение, выберите ответ и нажмите на него. Переводы и объяснения на вашем языке доступны до уровня B1 включительно."),
        ("🗣️", "Звуки, которые даются трудно", "Отрабатывайте, например, немецкие u и ü или звуки в ich и ach, английское th, персидские q и kh. К каждой теме есть пары слов, которые можно послушать и повторить. В разделе «Свободная речь» можно произнести целое предложение, а затем снова прослушать каждое слово."),
        ("🏁", "Гонки и игры", "Соревнуйтесь с теми, кто учит язык на вашем уровне, или с родными и друзьями в комнате с кодом. Без интернета можно соревноваться с тренировочными соперниками, проходить «Дорогу звуков» и играть в короткие словесные игры. Ваше настоящее имя никто не видит."),
        ("🧒", "Детский режим", "Для детей от пяти лет, изучающих немецкий или персидский. Первые звуки и слова с картинками, наклейками и играми. У родителей есть свой раздел."),
        ("🔒", "Ваш голос остаётся у вас", "Без аккаунта, рекламы и отслеживания. Ваши записи остаются на устройстве, и там же проверяется произношение. После загрузки языкового пакета для вашего уровня можно заниматься без интернета."),
    ],
    shots_h2="Скриншоты",
    shots={
        "lernen": "На вкладке «Учиться» — повторение на сегодня и следующий урок",
        "lektion-wort": "Новые слова: послушайте, прочитайте значение и повторите",
        "sprechen-wort": "Все звуки слова сразу",
        "grammatik": "Карточки по грамматике: послушайте, выберите ответ и нажмите на него",
        "rennen": "Гонка с одинаковой трассой и заданиями для всех",
        "kinder-karte": "Карта со станциями в разделе «Детский режим»",
    },
    how_h2="Как это работает",
    steps=[
        ("Выберите языки", "Укажите, какой язык хотите учить и на каком языке вам нужны переводы. Тест определит ваш уровень. Его можно изменить в любой момент."),
        ("Загрузите языковой пакет", "Записи озвучки, тексты и средства проверки произношения для вашего уровня загружаются один раз. После этого можно заниматься без интернета. Когда вы перейдёте на новый уровень, записи для него загрузятся по Wi‑Fi."),
        ("Один урок в день", "Начните сегодняшний урок. Приложение запомнит, где вы остановились, и предложит повторить каждое слово в нужный момент."),
    ],
    privacy_h3="Коротко о конфиденциальности",
    privacy_text="Аккаунт не требуется. Рекламы и отслеживания нет. Записи хранятся на вашем устройстве, и произношение проверяется там же. Наш сервер используется для гонок с другими участниками, проверки наличия новой версии и получения сообщений о проблемах. На сервер поступают сообщения, которые вы отправляете сами, а также автоматические отчёты об ошибках, если вы разрешили их отправку.",
    privacy_link="Читать политику конфиденциальности",
    faq_h2="Частые вопросы",
    faqs=[
        ("Можно ли пользоваться Say On бесплатно?", "Да, Say On можно пользоваться бесплатно, без рекламы, аккаунта и подписки."),
        ("Какие языки можно изучать?", "Немецкий, английский и персидский — каждый на уровнях от A1 до C1."),
        ("На каких языках доступны переводы и объяснения?", "На 13 языках: немецком, английском, турецком, арабском, украинском, русском, польском, румынском, персидском, курдском, албанском, испанском и итальянском. Интерфейс приложения отображается на том же языке."),
        ("Как проверяется произношение?", "Речевая модель на вашем устройстве анализирует запись и сравнивает каждый произнесённый звук с тем, как он должен звучать в этом слове. Вы видите, какие звуки произнесли правильно, и можете послушать свою запись и образец произношения. Для этой проверки данные с устройства не отправляются."),
        ("Работает ли Say On без интернета?", "Да. После загрузки языкового пакета можно заниматься на своём уровне без интернета. Интернет нужен для гонок с другими людьми, загрузки записей для нового уровня и первого использования функций «Свободная речь» и «По буквам»."),
        ("Сколько нужно скачать?", "Само приложение занимает мало места. Языковой пакет со средствами проверки произношения, записями озвучки и текстами для вашего уровня занимает примерно от 0,7 до 1,1 ГБ в зависимости от языка и уровня. Записи следующих уровней загружаются по Wi‑Fi, когда вы до них доходите."),
        ("Подходит ли Say On детям?", "«Детский режим» предназначен для детей от пяти лет, изучающих немецкий или персидский. В нём нет рекламы, чатов и гонок. У родителей есть свой раздел."),
        ("Какие данные передаются с моего устройства?", "Ваши аудиозаписи никогда не передаются с устройства, и произношение всегда проверяется на самом устройстве. Для онлайн-гонок сервер получает случайный идентификатор, вашего зверька и флаг, изучаемый язык, ваш уровень и данные о вашем продвижении в гонке. Вы можете сами отправить сообщение о проблеме. Автоматические отчёты об ошибках отправляются только с вашего разрешения. Если вы поручаете чату с ИИ составить список слов, приложение открывает выбранный вами чат с вашим запросом. Подробности приведены в политике конфиденциальности."),
        ("Какие устройства поддерживаются?", "iPhone с iOS 26 или новее и iPad с iPadOS 26 или новее."),
    ],
)

L["pl"] = dict(
    title="Say On – ucz się mówić po niemiecku, angielsku i persku, dźwięk po dźwięku",
    desc="Bezpłatna aplikacja do nauki języków i ćwiczenia wymowy na iPhone’a i iPada. Słuchaj, powtarzaj i sprawdzaj wymowę każdego dźwięku. Niemiecki, angielski i perski od A1 do C1, z objaśnieniami w 13 językach. Bez konta, subskrypcji i reklam.",
    nav=("Strona główna", "Prywatność", "Pomoc"),
    tag="Słuchaj, powtarzaj i posłuchaj, co już brzmi dobrze.",
    store="Pobierz z App Store",
    soon="Wkrótce w App Store",
    store_note="Bezpłatnie · iOS 26 lub nowszy · iPhone i iPad · Bez konta",
    lead="Say On to bezpłatna aplikacja do nauki języków i ćwiczenia wymowy na iPhone’a i iPada. Słuchasz słowa, powtarzasz je, a aplikacja pokazuje dźwięk po dźwięku, co już brzmi dobrze, a nad czym warto jeszcze popracować. W jednej lekcji dziennie poznajesz nowe słowa i zagadnienie gramatyczne, ćwiczysz z dialogiem i pracujesz z tekstami do słuchania i czytania. Tak uczysz się od A1 do C1. Tłumaczenia i objaśnienia są dostępne w 13 językach, więc nawet na początku nauki rozumiesz każdy krok. Wymowa jest sprawdzana na Twoim urządzeniu i tam też zostają Twoje nagrania.",
    problems_h2="Kiedy przydaje się Say On",
    problems=[
        "Dużo rozumiesz, ale rozmówcy nadal proszą Cię o powtórzenie i nikt Ci nie mówi, który dźwięk sprawia trudność.",
        "Uczysz się niemieckiego, żeby porozumieć się w pracy, u lekarza lub w urzędzie, i potrzebujesz słów oraz zdań z codziennego życia.",
        "Na kursach tempo jest dla Ciebie za szybkie albo za wolne. Chcesz uczyć się po kilka minut dziennie na swoim poziomie i powtarzać materiał we właściwym momencie.",
        "Chcesz korzystać z objaśnień w swoim języku, na przykład po turecku, arabsku, ukraińsku, rosyjsku, polsku, rumuńsku, persku, kurdyjsku lub albańsku.",
        "Chcesz, żeby Twoje dziecko w spokoju poznawało pierwsze dźwięki i słowa, bez reklam i czatów.",
    ],
    features_h2="Co możesz robić w Say On",
    features=[
        ("🎧", "Wymowa dźwięk po dźwięku", "Powiedz słowo i sprawdź każdy dźwięk. Zobaczysz, co wymawiasz poprawnie, a co wymaga jeszcze ćwiczeń. Odsłuchaj swoje nagranie i wzorcową wymowę, także w wolniejszym tempie. Wymowa jest sprawdzana na Twoim urządzeniu."),
        ("📅", "Jedna lekcja dziennie", "W każdej lekcji znajdziesz nowe słowa, zagadnienie gramatyczne, dialog, jeden tekst do słuchania i jeden do czytania. W każdym języku 206 lekcji prowadzi od A1 do C1."),
        ("🔁", "Powtórki we właściwym momencie", "Słowa pojawiają się ponownie, gdy przychodzi pora na powtórkę. Słuchaj, wybieraj i mów. Jedna powtórka obejmuje najwyżej dziesięć słów."),
        ("🧩", "Ćwicz gramatykę, stukając w odpowiedzi", "W każdym języku znajdziesz 93 zagadnienia gramatyczne i ponad 3000 kart. Posłuchaj zdania, wybierz odpowiedź i stuknij w nią. Do poziomu B1 włącznie możesz korzystać z tłumaczeń i objaśnień w swoim języku."),
        ("🗣️", "Dźwięki, które sprawiają Ci trudność", "Ćwicz na przykład niemieckie u i ü, wymowę w słowach ich i ach, angielskie th oraz perskie q i kh. Do każdego zagadnienia znajdziesz pary słów do słuchania i powtarzania. W trybie „Swobodne mówienie” wypowiadasz całe zdanie i możesz ponownie odsłuchać każde słowo."),
        ("🏁", "Wyścigi i gry", "Ścigaj się z innymi osobami, które uczą się na tym samym poziomie co Ty, albo z rodziną i znajomymi w pokoju z kodem. Bez internetu możesz ćwiczyć z rywalami treningowymi, korzystać z trasy „Trasa dźwięków” i grać w krótkie gry słowne. Nikt nie widzi Twojego prawdziwego imienia."),
        ("🧒", "Tryb dziecięcy", "Dzieci od piątego roku życia uczą się pierwszych dźwięków i słów po niemiecku lub persku za pomocą obrazków, naklejek i gier. Rodzice mają własną sekcję."),
        ("🔒", "Twój głos zostaje u Ciebie", "Bez konta, reklam i śledzenia. Nagrania zostają na Twoim urządzeniu i na nim odbywa się sprawdzanie wymowy. Po pobraniu pakietu językowego dla swojego poziomu możesz uczyć się bez internetu."),
    ],
    shots_h2="Zrzuty ekranu",
    shots={
        "lernen": "Nauka — dzisiejsza powtórka i kolejna lekcja",
        "lektion-wort": "Nowe słowa — posłuchaj, sprawdź znaczenie i powtórz",
        "sprechen-wort": "Wymowa słowa dźwięk po dźwięku na pierwszy rzut oka",
        "grammatik": "Karty gramatyczne — posłuchaj, wybierz odpowiedź i stuknij w nią",
        "rennen": "Wyścig — ta sama trasa i te same zadania dla wszystkich",
        "kinder-karte": "Tryb dziecięcy — mapa z przystankami",
    },
    how_h2="Jak to działa",
    steps=[
        ("Wybierz języki", "Wybierz język, którego chcesz się uczyć, i język tłumaczeń. Test określi Twój poziom, a Ty możesz go zmienić w dowolnym momencie."),
        ("Pobierz pakiet językowy", "Nagrania głosowe, teksty i moduł sprawdzania wymowy dla Twojego poziomu pobierasz raz. Potem możesz uczyć się bez internetu. Gdy przejdziesz na nowy poziom, aplikacja pobierze jego nagrania przez Wi‑Fi."),
        ("Jedna lekcja dziennie", "Zacznij dzisiejszą lekcję. Aplikacja zapamięta, na czym skończysz, i przypomni Ci każde słowo we właściwym momencie."),
    ],
    privacy_h3="Prywatność w skrócie",
    privacy_text="Aplikacja nie wymaga konta, nie wyświetla reklam i nie śledzi użytkowników. Nagrania pozostają na Twoim urządzeniu i na nim odbywa się sprawdzanie wymowy. Nasz serwer obsługuje wyścigi z innymi użytkownikami, sprawdzanie dostępności nowej wersji, zgłoszenia problemów, które wysyłasz, oraz automatyczne raporty o błędach, jeśli wyrazisz na nie zgodę.",
    privacy_link="Przeczytaj politykę prywatności",
    faq_h2="Najczęstsze pytania",
    faqs=[
        ("Czy Say On jest bezpłatna?", "Tak. Say On jest bezpłatna, nie wyświetla reklam i nie wymaga konta ani subskrypcji."),
        ("Jakich języków mogę się uczyć?", "Możesz uczyć się niemieckiego, angielskiego i perskiego. Każdy z tych języków jest dostępny na poziomach od A1 do C1."),
        ("W jakich językach są dostępne tłumaczenia i objaśnienia?", "W 13 językach: niemieckim, angielskim, tureckim, arabskim, ukraińskim, rosyjskim, polskim, rumuńskim, perskim, kurdyjskim, albańskim, hiszpańskim i włoskim. Interfejs aplikacji wyświetla się w tym samym języku."),
        ("Jak działa sprawdzanie wymowy?", "Model mowy na Twoim urządzeniu analizuje Twoje nagranie i porównuje każdy wypowiedziany dźwięk z dźwiękiem, który powinien wystąpić w danym słowie. Widzisz, które dźwięki wymawiasz poprawnie, i możesz odsłuchać swoje nagranie oraz wzorcową wymowę. W tym celu aplikacja nie wysyła żadnych danych poza urządzenie."),
        ("Czy Say On działa bez internetu?", "Tak. Gdy pobierzesz pakiet językowy, możesz uczyć się na swoim poziomie bez internetu. Połączenie jest potrzebne do wyścigów z innymi osobami, pobrania nagrań dla nowego poziomu oraz pierwszego użycia funkcji „Swobodne mówienie” i „Literowanie”."),
        ("Ile danych trzeba pobrać?", "Sama aplikacja zajmuje niewiele miejsca. Pakiet językowy z modułem sprawdzania wymowy, nagraniami głosowymi i tekstami dla Twojego poziomu ma około 0,7–1,1 GB, zależnie od języka i poziomu. Po przejściu na kolejny poziom aplikacja pobiera nagrania dla tego poziomu przez Wi‑Fi."),
        ("Czy Say On jest odpowiednia dla dzieci?", "Tryb dziecięcy jest przeznaczony dla dzieci od piątego roku życia uczących się niemieckiego lub perskiego. W tym trybie nie ma reklam, czatów ani wyścigów, a rodzice mają własną sekcję."),
        ("Jakie dane opuszczają moje urządzenie?", "Twoje nagrania nigdy nie opuszczają urządzenia, a sprawdzanie wymowy zawsze odbywa się na nim. Podczas wyścigów online serwer otrzymuje losowy identyfikator, Twoje zwierzę i flagę, Twój język i poziom oraz informacje o Twoich postępach w wyścigu. Możesz samodzielnie wysłać zgłoszenie problemu. Aplikacja wysyła automatyczne raporty o błędach za Twoją zgodą. Jeśli poprosisz czat AI o utworzenie listy słów, aplikacja otworzy wybrany przez Ciebie czat z Twoją prośbą. Szczegóły znajdziesz w polityce prywatności."),
        ("Na jakich urządzeniach działa aplikacja?", "Na iPhonie z iOS 26 lub nowszym oraz na iPadzie z iPadOS 26 lub nowszym."),
    ],
)

L["ro"] = dict(
    title="Say On – Învață să vorbești germană, engleză și persană, sunet cu sunet",
    desc="Aplicație gratuită pentru învățarea limbilor și exersarea pronunției pe iPhone și iPad. Asculți, repeți și vezi, pentru fiecare sunet, dacă îl pronunți deja bine. Germană, engleză și persană de la A1 la C1, cu explicații în 13 limbi. Fără cont, fără abonament, fără reclame.",
    nav=("Acasă", "Confidențialitate", "Asistență"),
    tag="Ascultă, repetă și auzi ce sună deja bine.",
    store="Descarcă din App Store",
    soon="În curând în App Store",
    store_note="Gratuit · iOS 26 sau mai recent · iPhone și iPad · Fără cont",
    lead="Say On este o aplicație gratuită pentru învățarea limbilor și exersarea pronunției pe iPhone și iPad. Auzi un cuvânt, îl repeți, iar aplicația îți arată, sunet cu sunet, ce pronunți deja bine și ce mai ai de exersat. Cu o unitate pe zi, parcurgi cuvinte noi, gramatică, un dialog, un text de ascultat și unul de citit, de la A1 la C1. Traducerile și explicațiile sunt disponibile în 13 limbi, astfel încât începătorii să înțeleagă fiecare pas. Pronunția se verifică pe dispozitivul tău, iar înregistrările tale rămân acolo.",
    problems_h2="Când te ajută Say On",
    problems=[
        "Înțelegi multe, dar oamenii încă te roagă să repeți ce ai spus și nimeni nu îți spune ce sunet le face greu de înțeles ce spui.",
        "Înveți germana pentru muncă, pentru vizitele la medic sau pentru discuțiile cu autoritățile și ai nevoie de cuvinte și propoziții folosite în viața de zi cu zi.",
        "Cursurile merg prea repede sau prea încet pentru tine. Vrei să înveți câteva minute pe zi, la nivelul tău, și să repeți la momentul potrivit.",
        "Vrei explicații în limba ta, de exemplu în turcă, arabă, ucraineană, rusă, polonă, română, persană, kurdă sau albaneză.",
        "Vrei ca micuțul tău să învețe în liniște primele sunete și cuvinte, fără reclame și fără chat-uri.",
    ],
    features_h2="Ce poți face cu Say On",
    features=[
        ("🎧", "Pronunție, sunet cu sunet", "Spune un cuvânt și vezi, pentru fiecare sunet, dacă îl pronunți deja bine sau mai ai de exersat. Ascultă-ți pronunția și vocea-model, mai lent dacă vrei. Pronunția se verifică pe dispozitivul tău."),
        ("📅", "O unitate pe zi", "Fiecare unitate include cuvinte noi, un subiect de gramatică, un dialog, un text de ascultat și unul de citit. Ai 206 unități pentru fiecare limbă, de la A1 la C1."),
        ("🔁", "Repetare la momentul potrivit", "Cuvintele reapar când e timpul să le repeți. Asculți, alegi și pronunți. O recapitulare are cel mult zece cuvinte."),
        ("🧩", "Gramatică prin exerciții interactive", "Ai 93 de teme de gramatică pentru fiecare limbă și peste 3.000 de fișe. Asculți propoziția, alegi un răspuns și apeși pe el. Traducerile și explicațiile sunt disponibile în limba ta până la nivelul B1."),
        ("🗣️", "Sunetele care îți dau de furcă", "Exersezi, de exemplu, u și ü sau sunetele din ich și ach în germană, th în engleză și q și kh în persană. Pentru fiecare ai perechi de cuvinte pe care le asculți și le repeți. În „Vorbire liberă” spui o propoziție întreagă și asculți din nou fiecare cuvânt."),
        ("🏁", "Curse și jocuri", "Întrece-te cu alți cursanți de nivelul tău sau cu familia și prietenii într-o sală cu cod. Fără internet, te poți întrece cu adversari de antrenament, poți parcurge „Drumul sunetelor” și poți juca jocuri scurte de cuvinte. Nimeni nu îți vede numele real."),
        ("🧒", "Modul pentru copii", "Copiii de la cinci ani pot învăța primele sunete și cuvinte în germană și persană cu ajutorul imaginilor, al autocolantelor și al jocurilor. Părinții au o secțiune dedicată."),
        ("🔒", "Vocea ta rămâne la tine", "Fără cont, fără reclame, fără urmărire. Înregistrările tale rămân pe dispozitiv, iar pronunția se verifică tot acolo. După descărcarea pachetului de limbă pentru nivelul tău, poți învăța fără internet."),
    ],
    shots_h2="Capturi de ecran",
    shots={
        "lernen": "Învață – recapitularea de azi și următoarea unitate",
        "lektion-wort": "Cuvinte noi – ascultă, vezi ce înseamnă și repetă",
        "sprechen-wort": "Toate sunetele unui cuvânt, dintr-o privire",
        "grammatik": "Fișe de gramatică – ascultă, alege un răspuns și apasă pe el",
        "rennen": "O cursă cu același traseu și aceleași sarcini pentru toți",
        "kinder-karte": "Modul pentru copii – harta cu stații",
    },
    how_h2="Cum funcționează",
    steps=[
        ("Alege limbile", "Alege limba pe care vrei să o înveți și limba în care vrei să vezi traducerile. Testul de nivel stabilește de unde începi, iar tu poți schimba nivelul oricând."),
        ("Descarcă pachetul de limbă", "Vocile, textele și instrumentul de verificare a pronunției pentru nivelul tău se descarcă o singură dată. Apoi poți învăța fără internet. Când ajungi la un nivel nou, înregistrările lui se descarcă prin Wi‑Fi."),
        ("O unitate pe zi", "Începe unitatea de azi. Aplicația reține unde ai rămas și îți arată din nou fiecare cuvânt la momentul potrivit."),
    ],
    privacy_h3="Confidențialitatea într-o propoziție",
    privacy_text="Aplicația nu necesită cont, nu afișează reclame și nu îți urmărește activitatea. Înregistrările tale rămân pe dispozitiv, iar pronunția se verifică tot acolo. Serverul nostru este folosit pentru cursele cu alți participanți, pentru a verifica dacă există o versiune nouă și pentru raportarea problemelor. Acesta primește atât rapoartele pe care le trimiți, cât și rapoartele de eroare trimise automat, dacă ai permis acest lucru.",
    privacy_link="Citește politica de confidențialitate",
    faq_h2="Întrebări frecvente",
    faqs=[
        ("Say On este gratuită?", "Da. Say On este o aplicație gratuită, fără reclame, fără cont și fără abonament."),
        ("Ce limbi pot învăța?", "Germană, engleză și persană, fiecare de la A1 la C1."),
        ("În ce limbi sunt disponibile traducerile și explicațiile?", "În 13 limbi: germană, engleză, turcă, arabă, ucraineană, rusă, polonă, română, persană, kurdă, albaneză, spaniolă și italiană. Interfața aplicației este afișată în aceeași limbă."),
        ("Cum se verifică pronunția?", "Un model analizează înregistrarea pe dispozitivul tău și compară fiecare sunet cu sunetul corespunzător din pronunția corectă a cuvântului. Vezi ce sunete ai pronunțat bine și poți asculta înregistrarea ta și vocea-model. Pentru această verificare nu se încarcă nimic pe server."),
        ("Say On funcționează fără internet?", "Da, la nivelul tău, după ce ai descărcat pachetul de limbă. Ai nevoie de internet pentru curse cu alte persoane, pentru înregistrările unui nivel nou și la prima utilizare a funcțiilor „Vorbire liberă” și „Pe litere”."),
        ("Cât trebuie să descarc?", "Aplicația în sine ocupă puțin spațiu. Pachetul de limbă conține instrumentul de verificare a pronunției, vocile și textele pentru nivelul tău și are aproximativ 0,7–1,1 GB, în funcție de limbă și de nivel. Înregistrările nivelurilor următoare se descarcă prin Wi‑Fi când ajungi la ele."),
        ("Say On este potrivită pentru copii?", "„Modul pentru copii” este destinat copiilor de la cinci ani și este disponibil pentru germană și persană. Nu are reclame, chat-uri sau curse, iar părinții au o secțiune dedicată."),
        ("Ce date sunt transmise de pe dispozitivul meu?", "Înregistrările tale rămân întotdeauna pe dispozitiv, iar pronunția se verifică tot acolo. Pentru cursele online, serverul primește un identificator aleatoriu, animalul și steagul tău, limba și nivelul tău, precum și progresul tău în cursă. Poți trimite un raport dacă întâmpini o problemă. Aplicația trimite automat rapoarte de eroare numai dacă ai permis acest lucru. Dacă îi ceri unui chat cu AI să creeze o listă de cuvinte, aplicația deschide chatul ales de tine cu solicitarea ta. Detaliile se găsesc în politica de confidențialitate."),
        ("Pe ce dispozitive funcționează?", "Pe iPhone și iPad cu iOS 26 sau iPadOS 26 ori cu o versiune mai recentă."),
    ],
)

L["fa"] = dict(
    title="Say On – آوا به آوا یاد بگیرید به آلمانی، انگلیسی و فارسی صحبت کنید",
    desc="ابزار رایگان یادگیری زبان و تمرین تلفظ برای iPhone و iPad. گوش کنید، تکرار کنید و تلفظ هر آوا را جداگانه بررسی کنید تا ببینید کدام‌ها را درست گفته‌اید. آلمانی، انگلیسی و فارسی از A1 تا C1، با توضیح به ۱۳ زبان. بدون حساب کاربری، اشتراک یا تبلیغات.",
    nav=("خانه", "حریم خصوصی", "پشتیبانی"),
    tag="گوش کنید، تکرار کنید و بشنوید کدام بخش از تلفظتان از همین حالا خوب به گوش می‌رسد.",
    store="دانلود از App Store",
    soon="به‌زودی در App Store",
    store_note="رایگان · iOS ۲۶ یا بالاتر · iPhone و iPad · بدون حساب کاربری",
    lead="Say On ابزار رایگان یادگیری زبان و تمرین تلفظ برای iPhone و iPad است. کلمه‌ای را می‌شنوید و تکرار می‌کنید. برنامه آوا به آوا نشان می‌دهد کدام بخش را درست تلفظ می‌کنید و کدام بخش هنوز به تمرین نیاز دارد. با روزی یک درس، از A1 تا C1 پیش می‌روید و در هر درس با کلمه‌های تازه، دستور زبان، یک گفت‌وگو، یک متن شنیداری و یک متن خواندنی کار می‌کنید. ترجمه‌ها و توضیح‌ها به ۱۳ زبان ارائه می‌شوند تا زبان‌آموزان مبتدی هر مرحله را بفهمند. تلفظ روی دستگاه خودتان بررسی می‌شود و صدای ضبط‌شده‌تان همان‌جا می‌ماند.",
    problems_h2="Say On چه زمانی به کارتان می‌آید؟",
    problems=[
        "خیلی چیزها را می‌فهمید، اما دیگران هنوز از شما می‌خواهند حرفتان را تکرار کنید و کسی نمی‌گوید تلفظ کدام آوا مشکل دارد.",
        "برای کار، مراجعه به پزشک یا کارهای اداری آلمانی یاد می‌گیرید و به کلمه‌ها و جمله‌هایی نیاز دارید که در زندگی روزمره واقعاً به کار می‌روند.",
        "دوره‌ها برایتان زیادی تند یا زیادی کند پیش می‌روند. می‌خواهید روزی چند دقیقه در سطح خودتان تمرین کنید و مطالب را به‌موقع مرور کنید.",
        "می‌خواهید توضیح‌ها را به زبان خودتان بخوانید، مثلاً به ترکی، عربی، اوکراینی، روسی، لهستانی، رومانیایی، فارسی، کردی یا آلبانیایی.",
        "می‌خواهید فرزندتان نخستین آواها و کلمه‌ها را با آرامش، بدون تبلیغات و بدون چت یاد بگیرد.",
    ],
    features_h2="امکانات Say On",
    features=[
        ("🎧", "تلفظ، آوا به آوا", "کلمه‌ای بگویید و ببینید کدام آواهای آن را درست تلفظ کرده‌اید و کدام‌ها هنوز به تمرین نیاز دارند. به صدای خودتان و صدای نمونه گوش کنید. اگر خواستید، صدا را آهسته‌تر پخش کنید. تلفظ روی دستگاه خودتان بررسی می‌شود."),
        ("📅", "روزی یک درس", "هر درس شامل کلمه‌های تازه، یک مبحث دستور زبان، یک گفت‌وگو، یک متن شنیداری و یک متن خواندنی است. هر زبان ۲۰۶ درس دارد که شما را از A1 به C1 می‌رسانند."),
        ("🔁", "مرور به‌موقع", "وقتی وقت مرور کلمه‌ها برسد، دوباره آن‌ها را می‌بینید. گوش کنید، انتخاب کنید و کلمه را بگویید. در هر نوبت حداکثر ده کلمه مرور می‌شود."),
        ("🧩", "تمرین دستور زبان با انتخاب گزینه", "برای هر زبان، ۹۳ مبحث دستور زبان و بیش از ۳٬۰۰۰ کارت در دسترس است. جمله را بشنوید، تصمیم بگیرید و روی گزینه‌تان بزنید. تا سطح B1، ترجمه و توضیح به زبان خودتان ارائه می‌شود."),
        ("🗣️", "آواهایی که تلفظشان برایتان سخت است", "برای تمرین آواها، موضوع‌هایی مثل u و ü یا ich و ach در آلمانی، th در انگلیسی و q و kh در فارسی در دسترس‌اند. هر موضوع جفت‌کلمه‌هایی برای گوش دادن و تکرار دارد. در «صحبت آزاد» یک جملهٔ کامل می‌گویید و دوباره به تک‌تک کلمه‌هایش گوش می‌کنید."),
        ("🏁", "مسابقه و بازی", "با زبان‌آموزان هم‌سطح خودتان مسابقه بدهید یا با خانواده و دوستان در اتاقی که ورود به آن با کد است رقابت کنید. بدون اینترنت هم می‌توانید با حریفان تمرینی مسابقه بدهید، «جادهٔ آواها» را طی کنید و بازی‌های کوتاه با کلمه‌ها انجام دهید. هیچ‌کس نام واقعی‌تان را نمی‌بیند."),
        ("🧒", "حالت کودک", "در «حالت کودک»، بچه‌های پنج‌ساله و بزرگ‌تر می‌توانند اولین آواها و کلمه‌ها را در آلمانی و فارسی با تصویر، برچسب و بازی یاد بگیرند. والدین بخش مخصوص خودشان را دارند."),
        ("🔒", "صدایتان پیش خودتان می‌ماند", "بدون حساب کاربری، تبلیغات یا ردیابی. صدای ضبط‌شده‌تان روی دستگاه خودتان می‌ماند و تلفظ هم همان‌جا بررسی می‌شود. پس از دانلود «بستهٔ زبان» سطح خودتان، می‌توانید بدون اینترنت یاد بگیرید."),
    ],
    shots_h2="تصاویر برنامه",
    shots={
        "lernen": "«یادگیری»؛ مرور امروز و درس بعدی",
        "lektion-wort": "کلمه‌های تازه؛ بشنوید، معنی را ببینید و تکرار کنید",
        "sprechen-wort": "همهٔ آواهای یک کلمه در یک نگاه",
        "grammatik": "کارت‌های دستور زبان؛ گوش کنید، تصمیم بگیرید و روی گزینه‌تان بزنید",
        "rennen": "مسابقه با مسیر و تمرین‌های یکسان برای همه",
        "kinder-karte": "نقشهٔ ایستگاه‌های «حالت کودک»",
    },
    how_h2="چطور کار می‌کند؟",
    steps=[
        ("زبان‌هایتان را انتخاب کنید", "زبانی را که می‌خواهید یاد بگیرید و زبان ترجمه‌ها را انتخاب کنید. آزمون تعیین سطح مشخص می‌کند در چه سطحی هستید. هر وقت بخواهید، می‌توانید سطح خود را تغییر دهید."),
        ("«بستهٔ زبان» را دانلود کنید", "صداها، متن‌ها و ابزار بررسی تلفظ سطح شما یک بار دانلود می‌شوند. بعد از آن می‌توانید بدون اینترنت یاد بگیرید. وقتی به سطح تازه‌ای برسید، فایل‌های صوتی آن از طریق وای‌فای دانلود می‌شوند."),
        ("روزی یک درس", "درس امروز را شروع کنید. برنامه به خاطر می‌سپارد تا کجا پیش رفته‌اید و هر کلمه را به‌موقع برای مرور دوباره نشان می‌دهد."),
    ],
    privacy_h3="حریم خصوصی در یک جمله",
    privacy_text="برنامه حساب کاربری، تبلیغات یا ردیابی ندارد. فایل‌های صوتی ضبط‌شده و فرایند بررسی تلفظ روی دستگاه شما باقی می‌مانند. سرور ما برای مسابقه با دیگران، بررسی وجود نسخهٔ جدید و دریافت گزارش مشکلات استفاده می‌شود، از جمله گزارش‌هایی که خودتان می‌فرستید و گزارش‌های خطایی که در صورت اجازهٔ شما به‌طور خودکار ارسال می‌شوند.",
    privacy_link="سیاست حریم خصوصی را بخوانید",
    faq_h2="پرسش‌های متداول",
    faqs=[
        ("آیا Say On رایگان است؟", "بله. Say On رایگان است و تبلیغات، حساب کاربری یا اشتراک ندارد."),
        ("چه زبان‌هایی می‌توانم یاد بگیرم؟", "آلمانی، انگلیسی و فارسی، هرکدام از A1 تا C1."),
        ("ترجمه‌ها و توضیح‌ها به چه زبان‌هایی هستند؟", "به ۱۳ زبان شامل آلمانی، انگلیسی، ترکی، عربی، اوکراینی، روسی، لهستانی، رومانیایی، فارسی، کردی، آلبانیایی، اسپانیایی و ایتالیایی. خود برنامه هم به همان زبانی نمایش داده می‌شود که برای ترجمه‌ها و توضیح‌ها انتخاب می‌کنید."),
        ("تلفظ چطور بررسی می‌شود؟", "یک مدل گفتار روی دستگاهتان صدای ضبط‌شدهٔ شما را بررسی می‌کند و هر آوایی را که گفته‌اید با آوای مورد انتظار در آن کلمه مقایسه می‌کند. می‌بینید کدام آواها را درست تلفظ کرده‌اید و می‌توانید به صدای خودتان و صدای نمونه گوش کنید. برای این بررسی هیچ داده‌ای به خارج از دستگاه فرستاده نمی‌شود."),
        ("آیا Say On بدون اینترنت کار می‌کند؟", "بله، پس از دانلود «بستهٔ زبان»، می‌توانید در سطح خودتان بدون اینترنت یاد بگیرید. برای مسابقه با افراد دیگر، دریافت فایل‌های صوتی سطح جدید و نخستین استفاده از «صحبت آزاد» و «هجی کردن» به اینترنت نیاز دارید."),
        ("حجم دانلود چقدر است؟", "خود برنامه کم‌حجم است. حجم «بستهٔ زبان» سطح شما که ابزار بررسی تلفظ، صداها و متن‌ها را در بر می‌گیرد، بسته به زبان و سطح، حدود ۰٫۷ تا ۱٫۱ گیگابایت است. وقتی به سطح‌های بعدی برسید، فایل‌های صوتی آن‌ها از طریق وای‌فای دانلود می‌شوند."),
        ("آیا Say On برای کودکان مناسب است؟", "«حالت کودک» برای کودکان پنج‌ساله و بزرگ‌تر طراحی شده و برای آلمانی و فارسی در دسترس است. در این حالت تبلیغات، چت و مسابقه وجود ندارد و والدین بخش مخصوص خودشان را دارند."),
        ("چه داده‌هایی از دستگاه من خارج می‌شوند؟", "صداهای ضبط‌شدهٔ شما هرگز از دستگاه خارج نمی‌شوند و بررسی تلفظ هم همیشه روی خود دستگاه انجام می‌شود. در مسابقه‌های آنلاین، سرور یک شناسهٔ تصادفی، حیوان و پرچم شما، زبان و سطح یادگیری‌تان و میزان پیشرفتتان در مسابقه را دریافت می‌کند. گزارش مشکل را می‌توانید خودتان بفرستید. گزارش خطا فقط با اجازهٔ شما به‌طور خودکار ارسال می‌شود. اگر بخواهید یک سرویس گفت‌وگو با هوش مصنوعی برایتان فهرستی از کلمه‌ها بسازد، برنامه سرویس انتخابی‌تان را همراه با درخواست شما باز می‌کند. جزئیات در سیاست حریم خصوصی آمده است."),
        ("برنامه روی چه دستگاه‌هایی کار می‌کند؟", "روی iPhone با iOS ۲۶ یا بالاتر و روی iPad با iPadOS ۲۶ یا بالاتر کار می‌کند."),
    ],
)

L["ku"] = dict(
    title="Say On – Fêr bibe ku bi almanî, îngilîzî û farisî biaxivî, deng bi deng",
    desc="Sepaneke belaş ji bo fêrbûna zimên û temrîna bilêvkirinê li ser iPhone û iPad. Guh bide, dubare bike û ji bo her dengî bibîne ka jixwe rast derdikeve yan na. Almanî, îngilîzî û farisî ji A1 heta C1, bi ravekirinan bi 13 zimanan. Bê hesab, bê abonîtî û bê reklam.",
    nav=("Destpêk", "Nepenî", "Piştgirî"),
    tag="Guh bide, dubare bike û bibihîze ka çi jixwe rast derdikeve.",
    store="Ji App Store daxîne",
    soon="Di demeke nêz de dê li App Store peyda bibe",
    store_note="Belaş · iOS 26 an guhertoyeke nûtir · iPhone û iPad · Bê hesab",
    lead="Say On sepaneke belaş ji bo fêrbûna zimên û temrîna bilêvkirinê li ser iPhone û iPad e. Tu guh didî peyvekê û wê dubare dikî. Sepan deng bi deng nîşanî te dide ka kîjan dengan jixwe baş dibêjî û li ser kîjan dengan hîn divê bixebitî. Tu rojê yek beşê dixebitî, ji A1 heta C1. Di her beşê de peyvên nû, rêziman, diyalogek, metneke ji bo guhdarîkirinê û metneke ji bo xwendinê hene. Werger û ravekirin bi 13 zimanan hene, da ku kesên ku nû dest pê dikin her gavê fam bikin. Sepan bilêvkirina te li ser amûra te kontrol dike û tomarên dengê te li wir dimînin.",
    problems_h2="Say On kengî alîkariya te dike?",
    problems=[
        "Tu ji gelek tiştan fam dikî, lê mirov hîn jî ji te dixwazin ku tu gotina xwe dubare bikî û kes ji te re nabêje ku pirsgirêk di kîjan dengî de ye.",
        "Tu ji bo kar, çûna cem bijîşk an karên xwe li saziyên fermî almanî fêr dibî û ji te re peyv û hevokên ku di jiyana rojane de tên bikaranîn lazim in.",
        "Kurs ji bo te pir bi lez an pir hêdî dimeşin. Tu dixwazî rojê çend deqeyan li gorî asta xwe bixebitî û di dema guncaw de dubare bikî.",
        "Tu ravekirinan bi zimanê xwe dixwazî, wek tirkî, erebî, ûkraynî, rûsî, polonî, romanî, farisî, kurdî an albanî.",
        "Tu dixwazî ku zarokê te bi aramî, bê reklam û bê danûstandina peyaman, deng û peyvên pêşîn fêr bibe.",
    ],
    features_h2="Bi Say On tu dikarî çi bikî?",
    features=[
        ("🎧", "Bilêvkirin, deng bi deng", "Peyvekê bibêje. Tu yê bibînî ka kîjan dengan rast dibêjî û kîjan deng hîn rast dernakevin. Guh bide dengê xwe û dengê nimûneyê. Heke bixwazî, dikarî deng hêdîtir bibihîzî. Sepan bilêvkirina te li ser amûra te kontrol dike."),
        ("📅", "Rojê yek beş", "Di her beşê de peyvên nû, mijareke rêzimanê, diyalogek, metneke ji bo guhdarîkirinê û metneke ji bo xwendinê hene. Ji bo her zimanî 206 beş hene ku te ji A1 digihînin C1."),
        ("🔁", "Dubarekirin di dema guncaw de", "Dema ku wextê dubarekirinê tê, peyv dîsa derdikevin pêşiya te. Guh bide, hilbijêre û bibêje. Di her dubarekirinê de herî zêde deh peyv hene."),
        ("🧩", "Rêziman bi pêlêkirinê", "Ji bo her zimanî 93 mijarên rêzimanê û zêdetir ji 3.000 kart hene. Guh bide hevokê, biryar bide û pê li vebijarka xwe bike. Heta asta B1 werger û ravekirin bi zimanê te hene."),
        ("🗣️", "Dengên ku ji bo te zehmet in", "Mijarên dengan wek u û ü an ich û ach di almanî de, th di îngilîzî de û q û kh di farisî de. Ji bo her mijarê cotên peyvan hene ku tu dikarî guh bidî wan û wan dubare bikî. Di «Axaftina azad» de tu hevokeke tam dibêjî û dîsa guh didî her peyvê."),
        ("🏁", "Pêşbazî û yarî", "Li dijî fêrxwazên din ên di asta te de beşdarî pêşbaziyê bibe, an jî bi malbat û hevalên xwe re di odeyeke bi kod de bilîze. Bê înternet tu dikarî li dijî dijberên temrînê pêşbaziyê bikî, Rêya dengan bişopînî û yariyên kurt ên peyvan bilîzî. Tu kes navê te yê rastîn nabîne."),
        ("🧒", "Moda zarokan", "Ji pênc salî pê ve, ji bo almanî û farisî. Zarok bi wêne, stîker û yariyan deng û peyvên pêşîn fêr dibin. Beşeke taybet ji bo dêûbavan heye."),
        ("🔒", "Dengê te li cem te dimîne", "Bê hesab, bê reklam û bê şopandin. Tomarên dengê te û kontrola bilêvkirinê li ser amûra te dimînin. Piştî ku pakêta zimên a asta te tê daxistin, tu dikarî bê înternet fêr bibî."),
    ],
    shots_h2="Wêneyên ekranê",
    shots={
        "lernen": "Fêrbûn – Dubarekirina îro û beşa din",
        "lektion-wort": "Peyvên nû – Guh bide, wateyê bibîne û dubare bike",
        "sprechen-wort": "Hemû dengên peyvekê di yek nihêrînê de",
        "grammatik": "Kartên rêzimanê – Guh bide, biryar bide û pê li vebijarka xwe bike",
        "rennen": "Pêşbazî – Heman rê û heman erk ji bo her kesî",
        "kinder-karte": "Moda zarokan – Nexşeya bi rawestgehan",
    },
    how_h2="Çawa dixebite?",
    steps=[
        ("Zimanên xwe hilbijêre", "Zimanê ku dixwazî fêr bibî û zimanê wergeran hilbijêre. Testa astê asta te diyar dike. Tu dikarî her dem asta xwe biguherînî."),
        ("Pakêta zimên daxîne", "Deng, metn û kontrola bilêvkirinê ji bo asta te carekê tên daxistin. Piştî wê tu dikarî bê înternet fêr bibî. Gava tu digihîjî asteke nû, tomarên dengî yên wê bi Wi‑Fi tên daxistin."),
        ("Rojê yek beş", "Bi beşa îro dest pê bike. Sepan cihê ku tu lê mayî bi bîr tîne û her peyvê di dema guncaw de dîsa nîşanî te dide."),
    ],
    privacy_h3="Nepenî di yek hevokê de",
    privacy_text="Hesab, reklam û şopandin tune ne. Tomarên dengê te û kontrola bilêvkirinê li ser amûra te dimînin. Em servera xwe ji bo pêşbaziyên bi kesên din re, kontrola hebûna guhertoyeke nû û raporên pirsgirêkan bi kar tînin. Ev rapor raporên ku tu dişînî û, tenê heke te destûr daye, raporên xeletiyan ên bixweber in.",
    privacy_link="Siyaseta parastina daneyan bixwîne",
    faq_h2="Pirsên ku gelek caran tên pirsîn",
    faqs=[
        ("Say On belaş e?", "Erê. Say On belaş e û reklam, hesab û abonîtî tê de tune ne."),
        ("Ez dikarim kîjan zimanan fêr bibim?", "Almanî, îngilîzî û farisî, her yek ji A1 heta C1."),
        ("Werger û ravekirin bi kîjan zimanan hene?", "Bi 13 zimanan hene. Almanî, îngilîzî, tirkî, erebî, ûkraynî, rûsî, polonî, romanî, farisî, kurdî, albanî, spanî û îtalî. Sepan bixwe jî bi heman zimanî xuya dike."),
        ("Kontrola bilêvkirinê çawa dixebite?", "Modeleke axaftinê li ser amûra te li tomara dengê te guhdarî dike û her dengî bi dengê ku divê di wê peyvê de bê bilêvkirin berawird dike. Tu dibînî ka kîjan deng rast in û dikarî li dengê xwe û dengê nimûneyê guhdarî bikî. Ji bo vê kontrolê tiştek ji amûra te nayê şandin."),
        ("Say On bê înternet dixebite?", "Erê, ji bo asta te, piştî ku pakêta zimên tê daxistin. Ji bo pêşbaziyên bi kesên din re, ji bo tomarên dengî yên asteke nû û ji bo bikaranîna yekem a Axaftina azad û Herf bi herf, înternet lazim e."),
        ("Ji bo daxistinê çiqas cih lazim e?", "Sepan bixwe biçûk e. Pakêta zimên, ku kontrola bilêvkirinê, deng û metnên asta te dihewîne, li gorî ziman û astê bi qasî 0.7 heta 1.1 GB e. Gava tu digihîjî astên din, tomarên dengî yên wan bi Wi‑Fi tên daxistin."),
        ("Say On ji bo zarokan guncaw e?", "Moda zarokan ji bo zarokên pênc salî û mezintir hatiye çêkirin û ji bo almanî û farisî heye. Reklam, danûstandina peyaman û pêşbazî tê de tune ne. Beşeke taybet ji bo dêûbavan heye."),
        ("Ji amûra min çi tê şandin?", "Tomarên dengê te û kontrola bilêvkirinê qet ji amûra te dernakevin. Ji bo pêşbaziyên serhêl, server naskereke tesadufî, heywan û ala te, ziman û asta te û pêşveçûna te di pêşbaziyê de distîne. Dema ku tu raporeke pirsgirêkê dişînî, rapor digihîje serverê. Raporên bixweber tenê heke te destûr daye tên şandin. Heke tu bixwazî ku sohbeteke AI ji bo te lîsteyeke peyvan çêbike, sepan sohbeta ku te hilbijartiye bi daxwaza te vedike. Hûrgulî di siyaseta parastina daneyan de hene."),
        ("Li ser kîjan amûran dixebite?", "Li ser iPhone bi iOS 26 an guhertoyeke nûtir û li ser iPad bi iPadOS 26 an guhertoyeke nûtir."),
    ],
)

L["sq"] = dict(
    title="Say On – Mëso të flasësh gjermanisht, anglisht dhe persisht, tingull pas tingulli",
    desc="Aplikacion falas për të mësuar gjuhë dhe për të ushtruar shqiptimin në iPhone dhe iPad. Dëgjo, përsërit dhe shih cilët tinguj i shqipton tashmë saktë. Gjermanisht, anglisht dhe persisht nga A1 në C1, me shpjegime në 13 gjuhë. Pa llogari, pa abonim, pa reklama.",
    nav=("Kryefaqja", "Privatësia", "Ndihmë"),
    tag="Dëgjo, përsërit dhe dëgjo cilët tinguj të dalin mirë që tani.",
    store="Shkarko nga App Store",
    soon="Së shpejti në App Store",
    store_note="Falas · iOS 26 ose më i ri · iPhone dhe iPad · Pa llogari",
    lead="Say On është një aplikacion falas për të mësuar gjuhë dhe për të ushtruar shqiptimin në iPhone dhe iPad. Dëgjon një fjalë, e përsërit dhe aplikacioni të tregon, tingull pas tingulli, çfarë shqipton tashmë mirë dhe ku të duhet ende praktikë. Me nga një njësi në ditë, nga A1 në C1, punon me fjalë të reja, gramatikë, një dialog, një tekst për të dëgjuar dhe një tekst për të lexuar. Përkthimet dhe shpjegimet ofrohen në 13 gjuhë, që edhe fillestarët të kuptojnë çdo hap. Shqiptimi kontrollohet në pajisjen tënde dhe regjistrimet e tua mbeten aty.",
    problems_h2="Kur të ndihmon Say On",
    problems=[
        "Kupton shumë, por të tjerët ende të kërkojnë ta përsëritësh atë që sapo the. Askush nuk të tregon se cili tingull të krijon vështirësi.",
        "Po mëson gjermanisht për punë, për vizitat te mjeku ose për të komunikuar me autoritetet dhe të duhen fjalë e fjali që përdoren në jetën e përditshme.",
        "Kurset ecin tepër shpejt ose tepër ngadalë për ty. Do të ushtrohesh disa minuta në ditë në nivelin tënd, me përsëritje në kohën e duhur.",
        "Do shpjegime në gjuhën tënde, për shembull në turqisht, arabisht, ukrainisht, rusisht, polonisht, rumanisht, persisht, kurdisht ose shqip.",
        "Do që fëmija yt të mësojë me qetësi tingujt dhe fjalët e para, pa reklama dhe pa biseda në aplikacion.",
    ],
    features_h2="Çfarë ofron Say On",
    features=[
        ("🎧", "Shqiptimi, tingull pas tingulli", "Thuaj një fjalë dhe shih, për çdo tingull, nëse e shqipton saktë apo nëse duhet ta ushtrosh ende. Dëgjo regjistrimin tënd dhe zërin që të jep shembullin e shqiptimit, më ngadalë nëse do. Shqiptimi kontrollohet në pajisjen tënde."),
        ("📅", "Një njësi në ditë", "Çdo njësi përmban fjalë të reja, një temë gramatikore, një dialog, një tekst për të dëgjuar dhe një tekst për të lexuar. Me 206 njësi për secilën gjuhë, kalon nga A1 në C1."),
        ("🔁", "Përsëritje në kohën e duhur", "Fjalët dalin sërish kur vjen koha për t’i përsëritur. Dëgjo, zgjidh dhe fol. Çdo përsëritje përfshin jo më shumë se dhjetë fjalë."),
        ("🧩", "Ushtro gramatikën duke prekur përgjigjet", "93 tema gramatikore për secilën gjuhë, me më shumë se 3 000 karta. Dëgjo fjalinë, vendos si do të përgjigjesh dhe prek përgjigjen. Përkthimet dhe shpjegimet në gjuhën tënde ofrohen deri në nivelin B1."),
        ("🗣️", "Tingujt që e ke të vështirë t’i shqiptosh", "Ushtrime shqiptimi, për shembull për u dhe ü ose ich dhe ach në gjermanisht, th në anglisht dhe q e kh në persisht. Për çdo temë ka çifte fjalësh për t’i dëgjuar e përsëritur. Te «Fol lirshëm» thua një fjali të plotë dhe dëgjon sërish çdo fjalë të saj."),
        ("🏁", "Gara dhe lojëra", "Garo me të tjerë që po mësojnë në të njëjtin nivel si ti, ose me familjarë e miq në një dhomë me kod. Pa internet mund të garosh me kundërshtarë për t’u stërvitur, të ndjekësh «Rruga e tingujve» ose të luash lojëra të shkurtra me fjalë. Askush nuk e sheh emrin tënd të vërtetë."),
        ("🧒", "Modaliteti për fëmijë", "Për fëmijë nga pesë vjeç, për të mësuar gjermanisht dhe persisht. Tingujt dhe fjalët e para mësohen me figura, ngjitëse dhe lojëra. Prindërit kanë një seksion të posaçëm."),
        ("🔒", "Zëri yt mbetet në pajisjen tënde", "Pa llogari, pa reklama dhe pa gjurmim. Regjistrimet e tua mbeten në pajisjen tënde, ku kryhet edhe kontrolli i shqiptimit. Pasi të shkarkohet paketa e gjuhës për nivelin tënd, mund të mësosh pa internet."),
    ],
    shots_h2="Pamje nga aplikacioni",
    shots={
        "lernen": "Mëso – përsëritja e sotme dhe njësia e radhës",
        "lektion-wort": "Fjalë të reja – dëgjo, shih kuptimin dhe përsërit",
        "sprechen-wort": "Të gjithë tingujt e një fjale me një vështrim",
        "grammatik": "Kartat e gramatikës – dëgjo, zgjidh përgjigjen dhe preke",
        "rennen": "Gara – e njëjta pistë dhe të njëjtat detyra për të gjithë",
        "kinder-karte": "Modaliteti për fëmijë – harta me stacione",
    },
    how_h2="Si funksionon",
    steps=[
        ("Zgjidh gjuhët", "Zgjidh gjuhën që do të mësosh dhe gjuhën e përkthimeve. Një test të ndihmon të gjesh nivelin e duhur. Nivelin mund ta ndryshosh në çdo kohë."),
        ("Shkarko paketën e gjuhës", "Zërat, tekstet dhe mjeti i kontrollit të shqiptimit për nivelin tënd shkarkohen një herë. Më pas mund të mësosh pa internet. Kur arrin në një nivel të ri, regjistrimet e tij shkarkohen përmes Wi‑Fi."),
        ("Një njësi në ditë", "Fillo njësinë e sotme. Aplikacioni mban mend ku ke mbetur dhe ta rikthen çdo fjalë në kohën e duhur."),
    ],
    privacy_h3="Privatësia me një fjali",
    privacy_text="Aplikacioni nuk kërkon llogari, nuk shfaq reklama dhe nuk të gjurmon. Regjistrimet mbeten në pajisjen tënde, ku kryhet edhe kontrolli i shqiptimit. Serveri ynë përdoret për garat me të tjerët, për të kontrolluar nëse ka një version të ri dhe për raportimin e problemeve. Këtu përfshihen raportet që dërgon vetë dhe raportet e gabimeve që dërgohen automatikisht, nëse e ke lejuar këtë.",
    privacy_link="Lexo politikën e privatësisë",
    faq_h2="Pyetje të shpeshta",
    faqs=[
        ("A është Say On falas?", "Po. Say On është falas, pa reklama, pa llogari dhe pa abonim."),
        ("Cilat gjuhë mund të mësoj?", "Gjermanisht, anglisht dhe persisht, secilën nga A1 në C1."),
        ("Në cilat gjuhë ofrohen përkthimet dhe shpjegimet?", "Në 13 gjuhë: gjermanisht, anglisht, turqisht, arabisht, ukrainisht, rusisht, polonisht, rumanisht, persisht, kurdisht, shqip, spanjisht dhe italisht. Edhe ndërfaqja e aplikacionit shfaqet në të njëjtën gjuhë."),
        ("Si kontrollohet shqiptimi?", "Një model për përpunimin e të folurit në pajisjen tënde analizon regjistrimin dhe krahason çdo tingull me tingullin përkatës në shqiptimin e saktë të fjalës. Sheh cilët tinguj i ke shqiptuar saktë dhe mund të dëgjosh si regjistrimin tënd, ashtu edhe zërin që të jep shembullin e shqiptimit. Për këtë kontroll nuk dërgohet asgjë nga pajisja."),
        ("A funksionon Say On pa internet?", "Po, për nivelin tënd, pasi të jetë shkarkuar paketa e gjuhës. Interneti të duhet për garat me lojtarë të tjerë, për të shkarkuar regjistrimet e një niveli të ri dhe për përdorimin e parë të secilit prej funksioneve «Fol lirshëm» dhe «Gërmëzim»."),
        ("Sa hapësirë zë shkarkimi?", "Vetë aplikacioni zë pak hapësirë. Paketa e gjuhës, që përfshin mjetin e kontrollit të shqiptimit, zërat dhe tekstet për nivelin tënd, zë afërsisht nga 0,7 deri në 1,1 GB, në varësi të gjuhës dhe nivelit. Regjistrimet e niveleve të mëtejshme shkarkohen përmes Wi‑Fi kur arrin në ato nivele."),
        ("A është Say On i përshtatshëm për fëmijët?", "«Modaliteti për fëmijë» është krijuar për fëmijë nga pesë vjeç, për të mësuar gjermanisht dhe persisht. Nuk ka reklama, biseda apo gara. Prindërit kanë një seksion të posaçëm."),
        ("Cilat të dhëna dërgohen nga pajisja ime?", "Regjistrimet e tua nuk largohen kurrë nga pajisja dhe kontrolli i shqiptimit kryhet gjithmonë në pajisje. Për garat në internet, serveri merr një identifikues të rastësishëm, kafshën dhe flamurin tënd, gjuhën dhe nivelin tënd, si edhe ecurinë tënde në garë. Raportet e problemeve dërgohen kur i dërgon vetë ose automatikisht, nëse e ke lejuar këtë. Nëse përdor një shërbim bisede me AI për të krijuar një listë fjalësh, aplikacioni hap shërbimin që ke zgjedhur dhe ia përcjell kërkesën tënde. Hollësitë jepen në politikën e privatësisë."),
        ("Në cilat pajisje funksionon?", "Në iPhone dhe iPad me iOS 26 ose iPadOS 26, ose me një version më të ri të sistemit përkatës."),
    ],
)

L["es"] = dict(
    title="Say On – Aprende a hablar alemán, inglés y persa, sonido a sonido",
    desc="App gratuita para aprender idiomas y practicar la pronunciación en iPhone y iPad. Escucha, repite y comprueba, sonido a sonido, qué pronuncias bien. Alemán, inglés y persa de A1 a C1, con explicaciones en 13 idiomas. Sin cuenta, sin suscripción y sin anuncios.",
    nav=("Inicio", "Privacidad", "Ayuda"),
    tag="Escucha, repite y fíjate en qué suena bien ya.",
    store="Descargar en el App Store",
    soon="Próximamente en el App Store",
    store_note="Gratis · iOS 26 o posterior · iPhone y iPad · Sin cuenta",
    lead="Say On es una app gratuita para aprender idiomas y practicar la pronunciación en iPhone y iPad. Escuchas una palabra, la repites y la app te muestra, sonido a sonido, qué pronuncias bien y qué necesitas seguir practicando. Con una unidad al día, aprendes palabras nuevas, trabajas un tema de gramática, practicas con un diálogo, escuchas un texto y lees otro, desde A1 hasta C1. Hay traducciones y explicaciones en 13 idiomas para que entiendas cada paso aunque estés empezando. La pronunciación se comprueba en tu dispositivo y tus grabaciones se quedan ahí.",
    problems_h2="Cuándo te ayuda Say On",
    problems=[
        "Entiendes mucho, pero aún te piden que repitas lo que dices y nadie te dice qué sonido causa el problema.",
        "Estás aprendiendo alemán para el trabajo, para ir al médico o para hacer trámites, y necesitas palabras y frases que se usan en el día a día.",
        "Los cursos van demasiado rápido o demasiado despacio para ti. Quieres dedicar unos minutos al día a practicar a tu nivel y repasar en el momento adecuado.",
        "Quieres explicaciones en tu idioma, por ejemplo, en turco, árabe, ucraniano, ruso, polaco, rumano, persa, kurdo o albanés.",
        "Quieres que tu hijo aprenda sus primeros sonidos y palabras con calma, sin anuncios ni chats.",
    ],
    features_h2="Qué puedes hacer con Say On",
    features=[
        ("🎧", "Pronunciación sonido a sonido", "Di una palabra y comprueba qué sonidos pronuncias bien y cuáles te falta pulir. Escúchate y escucha la voz de referencia, más despacio si quieres. La pronunciación se comprueba en tu dispositivo."),
        ("📅", "Una unidad al día", "Cada unidad incluye palabras nuevas, un tema de gramática, un diálogo, un texto para escuchar y otro para leer. Hay 206 unidades por idioma, de A1 a C1."),
        ("🔁", "Repasa cuando toca", "Las palabras vuelven a aparecer cuando toca repasarlas. Escucha, elige y pronuncia. Cada repaso tiene un máximo de diez palabras."),
        ("🧩", "Practica la gramática con toques en la pantalla", "93 temas de gramática por idioma y más de 3.000 tarjetas. Escucha la frase, decide y toca para responder. Con traducciones y explicaciones en tu idioma hasta el nivel B1."),
        ("🗣️", "Los sonidos que te cuestan", "Practica sonidos como la u y la ü o los de ich y ach en alemán, el sonido th del inglés o los sonidos q y kh del persa. Cada tema incluye pares de palabras para escuchar y repetir. En Habla libre dices una frase completa y puedes volver a escuchar cada palabra."),
        ("🏁", "Carreras y juegos", "Compite en carreras contra otras personas de tu nivel o con familiares y amigos en una sala con código. Sin conexión a internet puedes entrenar con rivales, recorrer la Ruta de sonidos y jugar partidas cortas de juegos de palabras. Nadie ve tu nombre real."),
        ("🧒", "Modo infantil", "Para aprender alemán y persa a partir de los cinco años. Los niños practican sus primeros sonidos y palabras con imágenes, pegatinas y juegos. Los padres tienen su propia sección."),
        ("🔒", "Tu voz se queda contigo", "Sin cuenta, sin anuncios y sin seguimiento. Tus grabaciones y la comprobación de la pronunciación se quedan en tu dispositivo. Una vez descargado el paquete de idioma de tu nivel, puedes aprender sin conexión a internet."),
    ],
    shots_h2="Capturas de pantalla",
    shots={
        "lernen": "Aprender: el repaso de hoy y la siguiente unidad",
        "lektion-wort": "Palabras nuevas: escúchalas, mira qué significan y repítelas",
        "sprechen-wort": "Todos los sonidos de una palabra de un vistazo",
        "grammatik": "Tarjetas de gramática: escucha, decide y toca para responder",
        "rennen": "Una carrera: el mismo recorrido y las mismas tareas para todos",
        "kinder-karte": "Modo infantil: el mapa con las estaciones",
    },
    how_h2="Cómo funciona",
    steps=[
        ("Elige tus idiomas", "Elige el idioma que quieres aprender y el de las traducciones. La prueba de nivel determina tu nivel y puedes cambiarlo en cualquier momento."),
        ("Descarga el paquete de idioma", "Las voces, los textos y lo necesario para comprobar la pronunciación en tu nivel se descargan una sola vez. Después puedes aprender sin conexión a internet. Al llegar a un nivel nuevo, sus grabaciones se descargan por Wi‑Fi."),
        ("Una unidad al día", "Empieza la unidad de hoy. La app recuerda por dónde vas y te vuelve a mostrar cada palabra cuando toca repasarla."),
    ],
    privacy_h3="La privacidad en una frase",
    privacy_text="Sin cuenta, sin anuncios y sin seguimiento: tus grabaciones y la comprobación de la pronunciación se quedan en tu dispositivo. Nuestro servidor se utiliza para las carreras contra otras personas, para comprobar si hay una versión nueva y para recibir los avisos de problemas que envíes y los informes de error automáticos si has autorizado su envío.",
    privacy_link="Leer la política de privacidad",
    faq_h2="Preguntas frecuentes",
    faqs=[
        ("¿Say On es gratis?", "Sí. Say On es gratis, sin anuncios, sin cuenta y sin suscripción."),
        ("¿Qué idiomas puedo aprender?", "Alemán, inglés y persa, los tres de A1 a C1."),
        ("¿En qué idiomas están disponibles las traducciones y las explicaciones?", "En 13 idiomas: alemán, inglés, turco, árabe, ucraniano, ruso, polaco, rumano, persa, kurdo, albanés, español e italiano. La interfaz de la app se muestra en el mismo idioma."),
        ("¿Cómo se comprueba la pronunciación?", "Un modelo de reconocimiento del habla que se ejecuta en tu dispositivo analiza tu grabación y compara cada sonido con el que corresponde a la palabra. Puedes ver qué sonidos has pronunciado bien y escuchar tanto tu grabación como la voz de referencia. Para esta comprobación no se envía ningún dato."),
        ("¿Say On funciona sin conexión a internet?", "Sí, puedes practicar en tu nivel una vez descargado el paquete de idioma. Necesitas conexión a internet para competir en carreras contra otras personas, descargar las grabaciones de un nivel nuevo y usar Habla libre y Deletreo por primera vez."),
        ("¿Cuánto ocupa la descarga?", "La app en sí ocupa poco espacio. El paquete de idioma con la comprobación de la pronunciación, las voces y los textos de tu nivel ocupa entre 0,7 y 1,1 GB aproximadamente, según el idioma y el nivel. Las grabaciones de los demás niveles se descargan por Wi‑Fi cuando llegas a ellos."),
        ("¿Say On es adecuado para niños?", "El Modo infantil está pensado para niños a partir de los cinco años que aprenden alemán o persa. No tiene anuncios, chats ni carreras, y los padres tienen su propia sección."),
        ("¿Qué datos salen de mi dispositivo?", "Tus grabaciones y la comprobación de la pronunciación nunca salen de tu dispositivo. En las carreras en línea, el servidor recibe un identificador aleatorio, tu animal y tu bandera, el idioma que estás aprendiendo, tu nivel y tu avance en la carrera. Los avisos de problemas se envían cuando tú los mandas. Los informes de error se envían automáticamente si has autorizado su envío. Si pides a un chat de IA que cree una lista de palabras, la app abre el chat que elijas con tu petición. Los detalles figuran en la política de privacidad."),
        ("¿En qué dispositivos funciona?", "En iPhone con iOS 26 o posterior y en iPad con iPadOS 26 o posterior."),
    ],
)

L["it"] = dict(
    title="Say On – Impara a parlare tedesco, inglese e persiano, un suono alla volta",
    desc="App gratuita per imparare le lingue e allenare la pronuncia su iPhone e iPad. Ascolta, ripeti e vedi, suono per suono, cosa pronunci già bene. Tedesco, inglese e persiano da A1 a C1, con spiegazioni in 13 lingue. Senza account, abbonamenti o pubblicità.",
    nav=("Home", "Privacy", "Assistenza"),
    tag="Ascolta, ripeti e senti quali suoni pronunci già bene.",
    store="Scarica dall’App Store",
    soon="Presto sull’App Store",
    store_note="Gratis · iOS 26 o versioni successive · iPhone e iPad · Nessun account",
    lead="Say On è un’app gratuita per imparare le lingue e allenare la pronuncia su iPhone e iPad. Ascolti una parola, la ripeti e l’app ti mostra, suono per suono, cosa pronunci già bene e su cosa devi ancora lavorare. Con un’unità al giorno, da A1 a C1, impari parole nuove, fai pratica con la grammatica, segui un dialogo, ascolti un testo e ne leggi un altro. Le traduzioni e le spiegazioni sono disponibili in 13 lingue, così anche chi comincia capisce ogni passaggio. La verifica della pronuncia avviene sul tuo dispositivo e le tue registrazioni restano lì.",
    problems_h2="Quando ti aiuta Say On",
    problems=[
        "Capisci molto, ma ti chiedono ancora di ripetere e nessuno ti dice quale suono della tua pronuncia rende difficile capirti.",
        "Stai imparando il tedesco per il lavoro, per andare dal medico o per sbrigare pratiche con gli uffici pubblici e ti servono parole e frasi che si usano davvero nella vita di tutti i giorni.",
        "I corsi vanno troppo in fretta o troppo a rilento per te. Vuoi esercitarti pochi minuti al giorno al tuo livello e ripassare al momento giusto.",
        "Vuoi spiegazioni nella tua lingua, per esempio in turco, arabo, ucraino, russo, polacco, rumeno, persiano, curdo o albanese.",
        "Vuoi che tuo figlio impari con calma i primi suoni e le prime parole, senza pubblicità né chat.",
    ],
    features_h2="Cosa puoi fare con Say On",
    features=[
        ("🎧", "La pronuncia, suono per suono", "Pronuncia una parola e vedi, suono per suono, quali pronunci già bene e quali devi ancora esercitare. Riascolta la tua pronuncia e ascolta la voce di riferimento, anche più lentamente se vuoi. La verifica avviene sul tuo dispositivo."),
        ("📅", "Un’unità al giorno", "In ogni unità trovi parole nuove, un argomento di grammatica, un dialogo, un testo da ascoltare e uno da leggere. Con 206 unità per lingua passi da A1 a C1."),
        ("🔁", "Ripasso al momento giusto", "Le parole ricompaiono quando è il momento di ripassarle. Ascolta, scegli e pronuncia. Ogni ripasso comprende al massimo dieci parole."),
        ("🧩", "Grammatica con un tocco", "93 argomenti di grammatica per lingua e più di 3.000 schede. Ascolta la frase, decidi e tocca la risposta. Traduzioni e spiegazioni nella tua lingua fino al livello B1."),
        ("🗣️", "I suoni che ti mettono in difficoltà", "Esercitati con suoni come u e ü o ich e ach in tedesco, th in inglese e q e kh in persiano. Per ogni argomento trovi coppie di parole da ascoltare e ripetere. In Parlato libero pronunci una frase intera e riascolti ogni parola."),
        ("🏁", "Gare e giochi", "Gareggia con altre persone del tuo livello oppure con familiari e amici in una stanza con un codice. Senza internet puoi sfidare avversari d’allenamento, percorrere la Strada dei suoni e fare brevi giochi di parole. Nessuno vede il tuo vero nome."),
        ("🧒", "Modalità bambini", "Dai cinque anni, per il tedesco e il persiano. I bambini imparano i primi suoni e le prime parole con immagini, adesivi e giochi. I genitori hanno un’area dedicata."),
        ("🔒", "La tua voce resta con te", "Nessun account, nessuna pubblicità, nessun tracciamento. Le tue registrazioni e la verifica della pronuncia restano sul tuo dispositivo. Una volta scaricato il pacchetto lingua del tuo livello, puoi imparare senza internet."),
    ],
    shots_h2="Schermate",
    shots={
        "lernen": "Impara, con il ripasso di oggi e la prossima unità",
        "lektion-wort": "Parole nuove: ascolta, leggi il significato e ripeti",
        "sprechen-wort": "Tutti i suoni di una parola a colpo d’occhio",
        "grammatik": "Schede di grammatica: ascolta la frase, scegli e tocca la risposta",
        "rennen": "In gara, stesso percorso e stessi esercizi per tutti",
        "kinder-karte": "La mappa con le tappe della Modalità bambini",
    },
    how_h2="Come funziona",
    steps=[
        ("Scegli le tue lingue", "Scegli la lingua che vuoi imparare e quella in cui vuoi leggere le traduzioni. Il test di livello individua il tuo livello e puoi cambiarlo in qualsiasi momento."),
        ("Scarica il pacchetto lingua", "L’app scarica una sola volta le voci, i testi e ciò che serve per verificare la pronuncia al tuo livello. Da quel momento puoi imparare senza internet. Quando raggiungi un nuovo livello, l’app ne scarica le registrazioni tramite Wi‑Fi."),
        ("Un’unità al giorno", "Inizia l’unità di oggi. L’app ricorda dove sei arrivato e ti ripropone ogni parola al momento giusto."),
    ],
    privacy_h3="La privacy in una frase",
    privacy_text="Senza account, pubblicità o tracciamento, le tue registrazioni e la verifica della pronuncia restano sul tuo dispositivo, mentre il nostro server serve per le gare con altri giocatori, per verificare se è disponibile una nuova versione e per ricevere le segnalazioni di problemi che invii e, se hai dato il tuo consenso, le segnalazioni automatiche di errore.",
    privacy_link="Leggi l’informativa sulla privacy",
    faq_h2="Domande frequenti",
    faqs=[
        ("Say On è gratis?", "Sì. Say On è gratis, senza pubblicità, account o abbonamento."),
        ("Quali lingue posso imparare?", "Tedesco, inglese e persiano, ciascuno da A1 a C1."),
        ("In quali lingue sono disponibili le traduzioni e le spiegazioni?", "In 13 lingue, ossia tedesco, inglese, turco, arabo, ucraino, russo, polacco, rumeno, persiano, curdo, albanese, spagnolo e italiano. Anche l’interfaccia dell’app è nella stessa lingua."),
        ("Come funziona la verifica della pronuncia?", "Un modello vocale sul tuo dispositivo ascolta la registrazione e confronta ogni suono con quello previsto per la parola. Vedi quali suoni pronunci bene e puoi riascoltarti e ascoltare la voce di riferimento. Per questa verifica non viene caricato nulla online."),
        ("Say On funziona senza internet?", "Sì, per il tuo livello, dopo aver scaricato il pacchetto lingua. Ti serve internet per gareggiare contro altre persone, scaricare le registrazioni di un nuovo livello e usare per la prima volta Parlato libero e Spelling."),
        ("Quanto pesa il download?", "L’app in sé occupa poco spazio. Il pacchetto lingua con la verifica della pronuncia, le voci e i testi del tuo livello occupa tra 0,7 e 1,1 GB circa, a seconda della lingua e del livello. Le registrazioni dei livelli successivi vengono scaricate tramite Wi‑Fi quando li raggiungi."),
        ("Say On è adatto ai bambini?", "La Modalità bambini è pensata per i bambini dai cinque anni, per il tedesco e il persiano. Non ci sono pubblicità, chat o gare e i genitori hanno un’area dedicata."),
        ("Quali dati escono dal mio dispositivo?", "Le tue registrazioni e la verifica della pronuncia non escono mai dal tuo dispositivo. Per le gare online, il server riceve un identificativo casuale, il tuo animale e la tua bandiera, la lingua che stai imparando, il tuo livello e i tuoi progressi nella gara. Una segnalazione di problemi viene trasmessa quando la invii oppure automaticamente, se hai autorizzato l’invio automatico. Se fai creare un elenco di parole a una chat con l’AI, l’app apre la chat che hai scelto con la tua richiesta. Trovi i dettagli nell’informativa sulla privacy."),
        ("Su quali dispositivi funziona?", "Su iPhone con iOS 26 o versioni successive e su iPad con iPadOS 26 o versioni successive."),
    ],
)

# ---------------------------------------------------------------- privacy policy ----------------------------------------------------
P = {}

P["de"] = dict(
    title="Datenschutzerklärung", date="Stand: 2. Dezember 2026",
    intro="Say On ist eine App für iPhone und iPad zum Sprachenlernen und zum Üben der Aussprache. Diese Erklärung sagt in einfachen Worten, was mit deinen Daten passiert. Kurz: Deine Aufnahmen und die Prüfung deiner Aussprache bleiben auf deinem Gerät. Unser Server wird für Rennen gegen andere, für die Prüfung auf eine neue Version und für Problemberichte gebraucht.",
    parts=[
        ("Was auf deinem Gerät bleibt", ["Deine Aufnahmen und die Prüfung deiner Aussprache werden nur auf deinem Gerät verarbeitet und nie an uns gesendet. Die Prüfung rechnet ein Modell auf dem Gerät. Dein Lernstand und deine eigenen Wörter werden auf deinem Gerät gespeichert. Wann etwas davon das Gerät verlässt, steht in den Abschnitten unten (Import aus einem AI-Chat, Rennen, Sicherung durch iOS). Say On hat kein Benutzerkonto, keine Werbung, kein Tracking und keine Analyse-Werkzeuge."]),
        ("Sprachpakete", ["Stimmen, Texte, das Modell für die Aussprache-Prüfung, das Kinderpaket und die Anleitungsvideos lädt die App von GitHub (GitHub, Inc., USA, ein Unternehmen von Microsoft). Dabei erfährt GitHub wie bei jedem Download deine IP-Adresse. Solange eine Sammlung von Aufnahmen noch nicht ganz auf deinem Gerät liegt, holt die App einzelne Aufnahmen bei Bedarf von dort. GitHub kann dabei erkennen, welche Teile einer Datei abgerufen werden. Die App sieht dort beim Start und danach höchstens einmal in der Stunde nach, ob es ein neueres Sprachpaket gibt. Dafür gilt die Datenschutzerklärung von GitHub."]),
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
            ("Was damit passiert", "Der Bericht wird auf unserem Server gespeichert und dient nur dazu, den Fehler zu finden. Er bleibt dort 90 Tage, danach löscht der Server ihn von selbst. Die ersten 16 Zeilen des Berichts (dein Hinweis, Datum, Version, Gerät, Sprachen, Stufe, Zustand, letzte Fehler, freier Speicher und, wenn Platz bleibt, der Anfang des Protokolls) erhält der Entwickler als Nachricht über den Messenger-Dienst Telegram, dessen Betreiber außerhalb der Europäischen Union sitzt. Damit niemand den Meldeweg missbraucht, merkt sich der Server die IP-Adresse eines Berichts für etwa einen Tag im Arbeitsspeicher."),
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
        ("Language packages", ["The app loads voices, texts, the model for the pronunciation check, the kids package and the tutorial videos from GitHub (GitHub, Inc., USA, a Microsoft company). As with every download, GitHub learns your IP address. As long as a collection of recordings is not yet fully on your device, the app fetches individual recordings from there as needed. In the process, GitHub can tell which parts of a file are retrieved. At start and then at most once an hour the app checks there whether a newer language package exists. GitHub's privacy policy applies to that."]),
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
            ("What happens to it", "The report is stored on our server and serves only to find the error. It stays there for 90 days, after which the server deletes it automatically. The developer receives the first 16 lines of the report (your note, date, version, device, languages, level, state, latest errors, free storage and, if there is room, the beginning of the log) as a message through the messaging service Telegram, whose operator is based outside the European Union. To keep the reporting channel from being abused, the server keeps the IP address of a report in memory for about a day."),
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

P["tr"] = dict(
    title="Gizlilik Politikası",
    date="Son güncelleme: 2 Aralık 2026",
    intro="Say On, iPhone ve iPad’de dil öğrenmek ve telaffuz alıştırması yapmak için kullanabileceğiniz bir uygulamadır. Bu politika, verilerinizin nasıl işlendiğini sade bir dille açıklar. Kısacası, ses kayıtlarınız ve telaffuz değerlendirmeniz cihazınızda kalır. Sunucumuz, diğer oyuncularla yarışmak, yeni bir sürüm olup olmadığını kontrol etmek ve sorun bildirimlerini almak için kullanılır.",
    parts=[
        ("Cihazınızda kalan veriler", [
            "Ses kayıtlarınız ve telaffuz değerlendirmeniz yalnızca cihazınızda işlenir ve bize hiçbir zaman gönderilmez. Telaffuzunuzu cihazınızda çalışan bir model değerlendirir. Dil öğrenirken kaydettiğiniz ilerleme ve kendi eklediğiniz kelimeler cihazınızda saklanır. Aşağıdaki bölümlerde bu verilerden herhangi birinin hangi durumlarda cihazınızın dışına çıktığı açıklanır (yapay zekâ sohbetinden içe aktarma, yarışlar ve iOS yedeklemeleri). Say On’da kullanıcı hesabı, reklam, izleme veya analiz araçları yoktur.",
        ]),
        ("Dil paketleri", [
            "Uygulama sesleri, metinleri, telaffuz değerlendirme modelini, çocuk paketini ve eğitim videolarını GitHub’dan (GitHub, Inc., ABD, bir Microsoft şirketi) indirir. Her indirme işleminde olduğu gibi IP adresiniz GitHub’a iletilir. Bir ses kaydı koleksiyonunun tamamı henüz cihazınızda bulunmadığı sürece uygulama, gerektiğinde ses kayıtlarını oradan tek tek indirir. GitHub bu sırada bir dosyanın hangi bölümlerinin indirildiğini görebilir. Uygulama, açıldığında GitHub’da daha yeni bir dil paketi olup olmadığını kontrol eder. Sonraki kontroller arasında en az bir saat geçer. Bu işlemler için GitHub’ın gizlilik politikası geçerlidir.",
        ]),
        ("Cihazdaki Apple hizmetleri", [
            "Uygulama, “Serbest konuşma” ve “Harf harf söyleme” için iOS’un cihazda çalışan konuşma tanıma özelliğini, kendi kelimelerinizi eklediğinizde ise iOS’un çeviri özelliğini kullanır. iOS, bu özellikler için gereken dil verilerini Apple’dan indirir. Ses kayıtlarınız bize gönderilmez.",
        ]),
        ("Diğer oyuncularla yarışlar", [
            "Oyna sekmesini açtığınızda uygulama, sunucumuza kaç oyuncunun çevrim içi olduğunu sorar. Bu sorguda herhangi bir tanımlayıcı gönderilmez. Uygulama tanımlayıcınızı yalnızca herkese açık bir yarış aradığınızda, oda koduyla bir odayı kullandığınızda veya yarış puanlarınızı sildiğinizde sunucuya gönderir.",
            ("Uygulamanın gönderdiği veriler", "Uygulama kendi oluşturduğu rastgele bir tanımlayıcıyı, sabit bir listeden seçilen hayvanınızı ve özelliğini, bayrağınızı, öğrendiğiniz dili, seviyenizi, yarış türünü ve uygulama sürümünü gönderir. Gönderilen bayrak, cihazınızın bölgesine ait bayrak veya sizin seçtiğiniz bayraktır. Tarafsız bir bayrak da seçebilirsiniz. Yarış sırasında ilerlemeniz, hatalarınız, süreniz ve tepkileriniz de gönderilir. Odayı kuran oyuncunun veya herkese açık bir yarışın ilk oyuncusunun uygulaması yarış görevlerini de gönderir."),
            ("Sunucuda saklanan veriler", "Sunucu, rastgele tanımlayıcı altında kalıcı olarak yalnızca her bir dil ve seviye için yarış puanlarınızı saklar. Bu tanımlayıcı bir adla, e-posta adresiyle veya hesapla ilişkilendirilmez. Diğer tüm veriler yalnızca oda kapanana kadar bellekte tutulur. Oda, herkes ayrıldıktan on dakika sonra ve her durumda sekiz saatin sonunda kapanır. Sunucu, bağlantı sürdüğü müddetçe IP adresinizi bellekte tutar. Oda oluşturduğunuzda, saat başına oda sayısını sınırlamak için tanımlayıcınızı en fazla bir saat bellekte tutar."),
            ("Diğer oyuncuların gördükleri", "Diğer oyuncular hayvanınızı, uygulamadaki sabit listeden bir adla birlikte görür. Bu ad örneğin “Zeki Kedi” olabilir. Bayrağınızı, yarıştaki ilerlemenizi, hatalarınızı ve sürenizi de görürler. Herkese açık bir yarış oluşturulurken liginizi de görürler. Bir odadayken uygulama sürümünüz farklıysa bunu belirten bir not görürler. Serbest metin yazma, fotoğraf paylaşma veya mesaj gönderme özelliği yoktur. Tepki olarak önceden belirlenmiş simgeler ve bir korna sesi kullanılabilir."),
            ("Puanları silme", "Oyna sekmesinde “Yarış puanlarını sil” seçeneğini bulabilirsiniz. Bu seçeneği kullandığınızda sunucu puanlarınızı siler."),
        ]),
        ("Yeni sürüm", [
            "Uygulama açıldığında sunucumuza daha yeni bir sürüm olup olmadığını sorar. Sonraki sorgular arasında en az altı saat geçer. Bu işlem için teknik olarak gerekli olan IP adresi dışında hakkınızda hiçbir bilgi gönderilmez. IP adresi saklanmaz.",
        ]),
        ("Sorun bildir", [
            "Uygulamada “Sorun bildir” seçeneğini kullanıp raporu gönderdiğinizde sunucumuza bir metin dosyası iletilir.",
            ("Raporda yer alan bilgiler", "Notunuz, tarih ve saat, uygulama sürümü, cihazınızın modeli ve iOS sürümü, diller ve seviyeniz, mikrofon izninin verilip verilmediği, dil paketinin ve hizmetlerin durumu, en son hatalar, boş depolama alanı ve son bir saatin teknik günlüğü. Günlükte oda kodları ve yarışlarda kullandığınız hayvanın adı bulunabilir."),
            ("Raporda yer almayan bilgiler", "Ses kayıtları, kendi eklediğiniz kelime ve cümleler (bunlar günlükte okunamaz hâle getirilir) ve yarışlarda kullanılan tanımlayıcı."),
            ("Raporun kullanımı ve saklanması", "Rapor sunucumuzda saklanır ve yalnızca hatanın kaynağını bulmak için kullanılır. Orada 90 gün kalır, ardından sunucu onu otomatik olarak siler. Raporun ilk 16 satırı (notunuz, tarih, sürüm, cihaz, diller, seviye, durum, en son hatalar, boş depolama alanı ve yer kalırsa günlüğün başlangıcı), işletmecisi Avrupa Birliği dışında bulunan mesajlaşma hizmeti Telegram üzerinden geliştiriciye mesaj olarak iletilir. Bildirim kanalının kötüye kullanılmasını önlemek için sunucu, raporun gönderildiği IP adresini yaklaşık bir gün bellekte tutar."),
            ("Dosya olarak paylaşma", "Gönderim başarısız olursa raporu dosya olarak paylaşabilirsiniz. Dosya yalnızca sizin gönderdiğiniz yere gider."),
            ("Otomatik hata raporları", "Uygulama ilk açılışta hata raporlarını otomatik olarak göndermek için izin ister. Yalnızca izin verirseniz, bir cümlenin ses kaydı veya bir görsel gibi uygulamaya dâhil bir içerik eksik olduğunda otomatik olarak rapor gönderir. Bu rapor yukarıda belirtilen bilgileri içerir. Otomatik raporda kullanıcı notu yer almaz. Bu kural Çocuk modu için de geçerlidir. Ayarlardaki “Hata raporlarını otomatik gönder” seçeneğini istediğiniz zaman değiştirebilirsiniz."),
        ]),
        ("Yapay zekâ sohbetinden içe aktarma", [
            "Kelimeler sekmesinde “AI ile oluştur” seçeneğiyle bir yapay zekâ sohbetine kelime listesi hazırlatabilirsiniz. Uygulama, seçtiğiniz sohbet hizmetini isteğinizle birlikte açar ve isteği panoya kopyalar. İsteğiniz seçtiğiniz konuyu ya da kelimelerinizi, ayrıca seviyenizi ve ana dilinizi içerir. Sohbet hizmeti, oraya girdiğiniz bilgileri kendi gizlilik politikasına göre işler. Bu işlem yalnızca seçeneğe dokunduğunuzda gerçekleşir.",
        ]),
        ("Sunucumuz", [
            "Sunucumuz Avrupa Birliği’nde (İspanya) bulunur ve IONOS tarafından barındırılır. Sunucu, IP adreslerini içeren bir erişim günlüğü tutmaz. Yarış hizmeti, IP adreslerini ve tanımlayıcıyı içermeyen bir teknik günlük tutar (oda kodu, oyuncu numarası, seviye, sıralama, puanlar).",
        ]),
        ("Çocuk modu", [
            "Çocuk modunda yarış, sohbet ve reklam yoktur. Uygulama bu mod için çocuk paketini GitHub’dan indirir. Ebeveynler, üstteki kilide dokunarak kendilerine ayrılan bölüme ulaşır. Bu bölümde ilerleme, “Sorun bildir” seçeneği ve yeni bir sürüm varsa App Store bağlantısı gösterilir. Çocuk modunda uygulama, izin verdiyseniz gönderilen otomatik hata raporları dışında bize hiçbir veri göndermez.",
        ]),
        ("İzinler", [
            "Mikrofon izni, konuştuğunuzda sesinizi kaydetmek için kullanılır. Konuşma tanıma izni, “Serbest konuşma” ve “Harf harf söyleme” için kullanılır.",
        ]),
        ("iOS yedeklemeleri", [
            "iCloud Yedekleme’yi kullanırsanız veya cihazınızı yedeklerseniz Apple, diğer uygulamalarda olduğu gibi Say On’un verilerini de yedekler. Dil paketleri yedeklemeye dahil edilmez. Bu işlem için Apple’ın gizlilik politikası geçerlidir.",
        ]),
        ("Verileri silme", [
            "Dil öğrenirken kaydettiğiniz ilerleme, ses kayıtlarınız ve kendi eklediğiniz kelimeler cihazınızda bulunur. Yedekleme kullanıyorsanız bu veriler Apple’daki yedeğinizde de bulunur. Uygulamayı kaldırdığınızda bu veriler cihazınızdan silinir. Yarış puanlarınızı uygulamadaki Oyna sekmesinden silebilirsiniz. Gönderdiğiniz bir sorun bildirimini talebiniz üzerine sileriz. Bunun için bize bildirimin tarihini ve saatini yazın.",
        ]),
        ("Haklarınız", [
            "Genel Veri Koruma Tüzüğü (GDPR) uyarınca kişisel verilerinize erişme, verilerinizin düzeltilmesini ve silinmesini isteme, veri işlemenin kısıtlanmasını talep etme ve veri işlemeye itiraz etme haklarınız vardır. Ayrıca bir veri koruma denetim makamına şikâyette bulunabilirsiniz. Yarışlara ve sorun bildirimlerine ilişkin verileri bu işlevleri sunmak ve hataları gidermek için işleriz (GDPR m. 6(1)(b) ve (f)). Otomatik hata raporlarını yalnızca rızanız varsa işleriz (GDPR m. 6(1)(a)).",
        ]),
        ("Değişiklikler", [
            "Bu politika değişirse yeni sürümü burada yayımlanır. Üstteki tarih, son güncellemenin ne zaman yapıldığını gösterir.",
        ]),
        ("İletişim", [
            "Abbas Hoseiny, Almanya. " + (f"Gizlilik ve uygulamayla ilgili sorularınızı {KONTAKT_MAIL} adresine gönderebilirsiniz." if KONTAKT_MAIL else "[E-posta adresi yayımlanmadan önce eklenecek]"),
        ]),
    ],
)

P["ar"] = dict(
    title="سياسة الخصوصية",
    date="آخر تحديث: 2 ديسمبر 2026",
    intro="Say On تطبيق لأجهزة iPhone وiPad لتعلّم اللغات والتدرّب على النطق. توضّح هذه السياسة بلغة بسيطة ما يحدث لبياناتك. باختصار، تبقى تسجيلاتك وعملية تقييم نطقك على جهازك. نستخدم خادمنا للسباقات مع لاعبين آخرين، والتحقّق من توفر إصدار جديد، وتلقّي بلاغات المشكلات.",
    parts=[
        ("ما يبقى على جهازك", [
            "تُعالَج تسجيلاتك ويُفحص نطقك على جهازك وحده، ولا تُرسَل تسجيلاتك أو بيانات فحص النطق إلينا مطلقًا. ويُجرى الفحص باستخدام نموذج يعمل على جهازك. يُحفَظ تقدّمك في التعلّم والكلمات التي تضيفها على جهازك. توضّح الأقسام التالية متى يمكن أن تغادر بعض هذه البيانات جهازك، مثلما يحدث عند الاستيراد من محادثة مع الذكاء الاصطناعي، أو في السباقات، أو عند إجراء نسخ احتياطية بواسطة iOS. لا يتضمن Say On حسابات مستخدمين أو إعلانات أو تتبّعًا أو أدوات تحليل.",
        ]),
        ("حزم اللغة", [
            "ينزّل التطبيق التسجيلات الصوتية والنصوص ونموذج فحص النطق وحزمة الأطفال ومقاطع الفيديو التعليمية من GitHub ‏(GitHub, Inc.، وهي شركة تابعة لمايكروسوفت ومقرها الولايات المتحدة). وكما يحدث عند أي تنزيل، يحصل GitHub على عنوان IP الخاص بك. ما دامت مجموعة من التسجيلات الصوتية لم تكتمل بعد على جهازك، ينزّل التطبيق تسجيلات صوتية منفردة من هناك عند الحاجة. وعندئذٍ يستطيع GitHub معرفة أجزاء الملف التي يجري تنزيلها. عند بدء التشغيل، ثم مرة واحدة كل ساعة على الأكثر، يتحقّق التطبيق عبر GitHub من توفر إصدار أحدث من حزمة اللغة. وتنطبق على ذلك سياسة خصوصية GitHub.",
        ]),
        ("خدمات Apple على الجهاز", [
            "يستخدم التطبيق ميزة التعرّف على الكلام في iOS على جهازك في «التحدث الحر» و«التهجئة»، ويستخدم ميزة الترجمة في iOS عند إضافة كلماتك الخاصة. ينزّل iOS بيانات اللغة اللازمة لهذه الميزات من Apple. لا تُرسَل تسجيلاتك إلينا.",
        ]),
        ("السباقات مع لاعبين آخرين", [
            "عندما تفتح تبويب «لعب»، يستعلم التطبيق من خادمنا عن عدد اللاعبين المتصلين. لا يُرسَل أي معرّف عند هذا الاستعلام. ولا يتصل التطبيق بالخادم مستخدمًا معرّفك إلا عند البحث عن سباق عام، أو استخدام غرفة برمز، أو حذف نقاط السباق.",
            ("ما يرسله التطبيق", "يرسل التطبيق معرّفًا عشوائيًا ينشئه بنفسه، وحيوانك وصفته من قائمة ثابتة، وعلمًا (علم المنطقة المضبوطة على جهازك أو علمًا تختاره بنفسك، ومن الخيارات علم محايد)، واللغة التي تتعلّمها، ومستواك، ونوع السباق، وإصدار التطبيق. وأثناء السباق يرسل أيضًا تقدّمك وأخطاءك والوقت الذي تستغرقه وردود فعلك. ويرسل مضيف الغرفة أو أول لاعب في سباق عام مهامّ السباق أيضًا."),
            ("ما يخزّنه الخادم", "يحتفظ الخادم بصورة دائمة بنقاط سباقك فقط، بحسب اللغة التي تتعلّمها ومستواك فيها، تحت المعرّف العشوائي. لا يرتبط هذا المعرّف باسم أو عنوان بريد إلكتروني أو حساب. تبقى سائر البيانات في الذاكرة فقط إلى أن تُغلَق الغرفة. وتُغلَق بعد عشر دقائق من مغادرة الجميع، وفي جميع الأحوال بعد ثماني ساعات. يحتفظ الخادم بعنوان IP الخاص بك في الذاكرة طوال مدة الاتصال. وعندما تنشئ غرفة، يحتفظ بمعرّفك لمدة تصل إلى ساعة واحدة للحد من عدد الغرف التي يمكن إنشاؤها في الساعة."),
            ("ما يراه الآخرون", "يرى الآخرون حيوانك واسمه من القائمة الثابتة في التطبيق، مثل «قطة ذكية»، ويرون علمك وتقدّمك وأخطاءك والوقت الذي تستغرقه في السباق. وعند الإعداد لسباق عام، يرون الدوري الذي تنتمي إليه. وفي الغرفة يظهر لهم تنبيه إذا كان إصدار تطبيقك مختلفًا. ولا يمكن كتابة نصوص من عندك أو مشاركة صور أو إرسال رسائل. وتقتصر ردود الفعل على رموز ثابتة وصوت بوق."),
            ("الحذف", "في تبويب «لعب»، ستجد خيار «حذف نقاط السباق». عند استخدامه يحذف الخادم نقاطك."),
        ]),
        ("التحقّق من توفر إصدار جديد", [
            "عند بدء التشغيل، ثم مرة واحدة كل ست ساعات على الأكثر، يستعلم التطبيق من خادمنا عمّا إذا كان هناك إصدار أحدث. لا يُرسَل أي شيء عنك سوى عنوان IP اللازم تقنيًا، ولا يُخزَّن هذا العنوان.",
        ]),
        ("الإبلاغ عن مشكلة", [
            "عندما تستخدم «الإبلاغ عن مشكلة» في التطبيق وترسل البلاغ، يصل ملف نصي إلى خادمنا.",
            ("محتوى البلاغ", "يتضمن البلاغ ملاحظتك، والتاريخ والوقت، وإصدار التطبيق، وطراز جهازك وإصدار iOS، واللغات ومستواك، وما إذا كان التطبيق يملك إذن استخدام الميكروفون، وحالة حزمة اللغة والخدمات، وأحدث الأخطاء، ومساحة التخزين المتاحة، والسجل التقني للساعة الأخيرة. قد يتضمن السجل رموز الغرف واسم حيوانك في السباقات."),
            ("ما لا يتضمنه البلاغ", "لا يتضمن البلاغ تسجيلاتك أو كلماتك وجملك الخاصة (تُجعَل الكلمات والجمل غير مقروءة في السجل) أو المعرّف المستخدم في السباقات."),
            ("كيف يُستخدم البلاغ", "يُحفَظ البلاغ على خادمنا ويُستخدم فقط لتحديد الخطأ. ويبقى هناك 90 يومًا، ثم يحذفه الخادم تلقائيًا. يتلقّى المطوّر أول 16 سطرًا من البلاغ (ملاحظتك، والتاريخ، والإصدار، والجهاز، واللغات، والمستوى، والحالة، وأحدث الأخطاء، ومساحة التخزين المتاحة، وبداية السجل إذا اتّسع لها النص) في رسالة عبر خدمة المراسلة Telegram، التي يقع مقر الجهة المشغّلة لها خارج الاتحاد الأوروبي. ولمنع إساءة استخدام قناة الإبلاغ، يحتفظ الخادم بعنوان IP الذي أُرسِل منه البلاغ في الذاكرة لمدة يوم واحد تقريبًا."),
            ("المشاركة كملف", "إذا تعذّر الإرسال، يمكنك مشاركة البلاغ كملف. وعندئذٍ يصل إلى الوجهة التي ترسله إليها تحديدًا."),
            ("تقارير الأخطاء التلقائية", "عند تشغيل التطبيق للمرة الأولى، يسألك عمّا إذا كنت تسمح له بإرسال تقارير الأخطاء تلقائيًا. ولا يرسل تقريرًا من تلقاء نفسه إلا إذا وافقت، وذلك عند غياب جزء من المحتوى المدمج، مثل تسجيل صوتي لجملة أو صورة. يتضمن التقرير البيانات المذكورة أعلاه، باستثناء ملاحظتك. ويسري ذلك أيضًا في «وضع الأطفال». يمكنك تغيير هذا الخيار في أي وقت من الإعدادات («إرسال تقارير الأخطاء تلقائيًا»)."),
        ]),
        ("الاستيراد من محادثة مع الذكاء الاصطناعي", [
            "في «الكلمات»، يمكنك إنشاء قائمة كلمات عبر محادثة مع الذكاء الاصطناعي («إنشاء بالذكاء الاصطناعي»). يفتح التطبيق خدمة المحادثة التي تختارها، ويمرّر إليها طلبك الذي يتضمّن موضوعًا أو كلمات من عندك، ومستواك ولغتك الأم. وينسخ الطلب أيضًا إلى الحافظة. تعالج خدمة المحادثة ما تدخله فيها وفق سياسة الخصوصية الخاصة بها. لا يحدث ذلك إلا عندما تضغط على الخيار.",
        ]),
        ("خادمنا", [
            "يقع الخادم لدى مزوّد الخدمة IONOS في إسبانيا، داخل الاتحاد الأوروبي. ولا يحتفظ بسجلّ لطلبات الوصول يتضمن عناوين IP. وتحتفظ خدمة السباقات بسجلّ تقني يتضمن رمز الغرفة ورقم اللاعب والمستوى والترتيب والنقاط، من دون تسجيل عناوين IP أو معرّف السباقات.",
        ]),
        ("وضع الأطفال", [
            "لا توجد سباقات أو محادثات أو إعلانات في «وضع الأطفال». وينزّل التطبيق حزمة الأطفال لهذا الوضع من GitHub. يمكن للوالدين الوصول إلى القسم المخصّص لهما من خلال القفل في أعلى الشاشة. ويعرض القسم التقدّم، وخيار «الإبلاغ عن مشكلة»، ورابطًا إلى App Store عند توفر إصدار جديد. لا يرسل التطبيق إلينا أي شيء من «وضع الأطفال»، باستثناء تقارير الأخطاء التلقائية إذا سمحت بإرسالها.",
        ]),
        ("الأذونات", [
            "يُستخدم الميكروفون للتسجيل عندما تتحدث. ويُستخدم التعرّف على الكلام في «التحدث الحر» و«التهجئة».",
        ]),
        ("النسخ الاحتياطي في iOS", [
            "إذا كنت تستخدم النسخ الاحتياطي على iCloud أو تُنشئ نسخة احتياطية من جهازك، تُدرِج Apple بيانات التطبيق في النسخة الاحتياطية كما تفعل مع بيانات أي تطبيق آخر. تُستثنى حزم اللغة من النسخ الاحتياطي. وتنطبق على ذلك سياسة خصوصية Apple.",
        ]),
        ("حذف البيانات", [
            "يُحفَظ تقدّمك في التعلّم وتسجيلاتك وكلماتك الخاصة على جهازك، وكذلك في نسختك الاحتياطية لدى Apple إذا كنت تستخدمها. إذا أزلت التطبيق، تُحذَف هذه البيانات من الجهاز. يمكنك حذف نقاط السباق من تبويب «لعب» في التطبيق. ونحذف بلاغ المشكلة الذي أرسلته إذا طلبت ذلك. راسلنا واذكر تاريخ البلاغ ووقت إرساله.",
        ]),
        ("حقوقك", [
            "بموجب اللائحة العامة لحماية البيانات، يحق لك الوصول إلى بياناتك وتصحيحها ومحوها وتقييد معالجتها والاعتراض على معالجتها. ويحق لك أيضًا تقديم شكوى إلى إحدى السلطات الرقابية المعنيّة بحماية البيانات. نعالج بيانات السباقات وبلاغات المشكلات لإتاحة هذه الوظائف وإصلاح الأخطاء، استنادًا إلى الفقرة (1) من المادة 6، البندين (b) و(f)، من اللائحة العامة لحماية البيانات. ولا نعالج تقارير الأخطاء التلقائية إلا بموافقتك، وفقًا للبند (a) من الفقرة نفسها.",
        ]),
        ("التغييرات", [
            "إذا تغيّرت هذه السياسة، تُنشَر النسخة الجديدة هنا. ويبيّن التاريخ في أعلى الصفحة متى حُدّثت النسخة المعروضة آخر مرة.",
        ]),
        ("التواصل", [
            "Abbas Hoseiny، ألمانيا. " + (f"للاستفسار عن الخصوصية أو التطبيق، راسلنا على {KONTAKT_MAIL}." if KONTAKT_MAIL else "[سيُضاف عنوان البريد الإلكتروني قبل النشر]"),
        ]),
    ],
)

P["uk"] = dict(
    title="Політика конфіденційності",
    date="Останнє оновлення: 2 грудня 2026 року",
    intro="Say On — застосунок для iPhone та iPad, у якому можна вчити мови й тренувати вимову. У цій політиці ми простими словами пояснюємо, що відбувається з вашими даними. Ваші записи й результати перевірки вимови залишаються на вашому пристрої. Наш сервер потрібен для перегонів з іншими гравцями, перевірки наявності нової версії та отримання повідомлень про проблеми.",
    parts=[
        ("Що залишається на пристрої", [
            "Ваші записи обробляються, а вимова перевіряється лише на вашому пристрої. Ми ніколи не отримуємо ні записів, ні результатів перевірки. Вимову оцінює модель, яка працює на пристрої. Ваш прогрес у навчанні й додані вами слова зберігаються на пристрої. Нижче пояснюємо, коли ці дані можуть передаватися за межі пристрою: під час імпорту з чату зі ШІ, у перегонах і під час резервного копіювання в iOS. У Say On немає облікових записів користувачів, реклами, відстеження й інструментів аналітики.",
        ]),
        ("Мовні пакети", [
            "Застосунок завантажує записи голосів, тексти, модель для перевірки вимови, дитячий пакет і навчальні відео з GitHub (GitHub, Inc., США, компанія групи Microsoft). Як і під час будь-якого завантаження, GitHub отримує вашу IP-адресу. Поки набір аудіозаписів ще не повністю збережено на вашому пристрої, застосунок за потреби завантажує звідти окремі аудіозаписи. При цьому GitHub може визначити, які частини файлу завантажуються. Під час запуску, а потім не частіше ніж раз на годину застосунок перевіряє на GitHub, чи є новіша версія мовного пакета. До цих звернень застосовується політика конфіденційності GitHub.",
        ]),
        ("Сервіси Apple на пристрої", [
            "Для функцій «Вільне мовлення» та «Диктування по літерах» застосунок використовує розпізнавання мовлення в iOS на пристрої. Коли ви додаєте власні слова, застосунок використовує функцію перекладу в iOS. Мовні дані для цих функцій iOS завантажує з Apple. Ваші записи нам не надсилаються.",
        ]),
        ("Перегони з іншими гравцями", [
            "Коли ви відкриваєте вкладку «Грати», застосунок запитує в нашого сервера, скільки гравців зараз онлайн. Під час цього запиту ідентифікатор не передається. Застосунок передає ваш ідентифікатор серверу лише тоді, коли ви шукаєте публічні перегони, користуєтеся кімнатою з кодом або видаляєте свої очки перегонів.",
            ("Що надсилає застосунок", "Випадковий ідентифікатор, який застосунок створює сам, вашу тваринку та її рису з фіксованого списку, прапор (за регіоном пристрою або за вашим вибором, зокрема нейтральний), мову, яку ви вивчаєте, ваш рівень, тип перегонів і версію застосунку. Під час перегонів застосунок також надсилає дані про ваш прогрес, помилки, час і реакції. Застосунок організатора кімнати або першого гравця в публічних перегонах також надсилає завдання для перегонів."),
            ("Що зберігає сервер", "Сервер постійно зберігає лише ваші очки перегонів для кожної мови, яку ви вивчаєте, і кожного рівня під випадковим ідентифікатором. Цей ідентифікатор не пов’язаний з іменем, електронною адресою чи обліковим записом. Усе інше зберігається лише в оперативній пам’яті до закриття кімнати. Кімната закривається через десять хвилин після того, як усі вийдуть, і в будь-якому разі через вісім годин. Сервер зберігає вашу IP-адресу в оперативній пам’яті, поки триває з’єднання. Коли ви створюєте кімнату, сервер запам’ятовує ваш ідентифікатор щонайбільше на одну годину, щоб обмежити кількість кімнат, які можна створити за годину."),
            ("Що бачать інші", "Інші гравці бачать вашу тварину з іменем із фіксованого списку в застосунку, наприклад «Розумна Кішка», ваш прапор, прогрес, помилки й час у перегонах. Під час підготовки публічних перегонів вони також бачать вашу лігу, а в кімнаті — примітку, якщо у вас інша версія застосунку. Довільних текстів, фотографій і повідомлень немає. Для реакцій доступні лише задані символи та звуковий сигнал клаксона."),
            ("Видалення очок", "На вкладці «Грати» є пункт «Видалити очки перегонів». Коли ви ним користуєтеся, сервер видаляє ваші очки."),
        ]),
        ("Нова версія", [
            "Під час запуску, а потім не частіше ніж раз на шість годин застосунок запитує в нашого сервера, чи є новіша версія. Передається лише IP-адреса, технічно необхідна для запиту. Вона не зберігається.",
        ]),
        ("Повідомити про проблему", [
            "Коли ви користуєтеся пунктом «Повідомити про проблему» в застосунку й надсилаєте звіт, на наш сервер надходить текстовий файл.",
            ("Що містить звіт", "Ваш коментар, дату й час, версію застосунку, модель пристрою й версію iOS, мови й ваш рівень, інформацію про дозвіл на доступ до мікрофона, стан мовного пакета й сервісів, останні помилки, обсяг вільного місця в сховищі й технічний журнал за останню годину. Журнал може містити коди кімнат та ім’я вашої тварини в перегонах."),
            ("Чого немає у звіті", "Записів, доданих вами слів і речень (у журналі їх неможливо прочитати), а також вашого ідентифікатора для перегонів."),
            ("Що відбувається зі звітом", "Звіт зберігається на нашому сервері й використовується лише для пошуку помилки. Він залишається там 90 днів, після чого сервер автоматично його видаляє. Розробник отримує перші 16 рядків звіту (ваш коментар, дату, версію, дані про пристрій, мови, рівень, стан, останні помилки, обсяг вільного місця в сховищі та, якщо вистачає місця, початок журналу) у повідомленні через сервіс обміну повідомленнями Telegram, оператор якого має місцезнаходження за межами Європейського Союзу. Щоб запобігти зловживанню каналом надсилання звітів, сервер зберігає IP-адресу, з якої надійшов звіт, в оперативній пам’яті приблизно добу."),
            ("Поділитися файлом", "Якщо надіслати звіт не вдалося, ви можете поділитися ним як файлом. Тоді він надійде саме туди, куди ви його надішлете."),
            ("Автоматичні звіти про помилки", "Під час першого запуску застосунок запитує, чи можна автоматично надсилати звіти про помилки. Лише за вашою згодою він сам надсилає звіт, коли бракує вбудованого матеріалу, наприклад аудіозапису речення чи зображення. Такий звіт містить ті самі дані, що й описаний вище, за винятком вашого коментаря. Це також стосується дитячого режиму. Ви можете будь-коли змінити свій вибір у налаштуваннях («Надсилати звіти про помилки автоматично»)."),
        ]),
        ("Імпорт із чату зі ШІ", [
            "На вкладці «Слова» можна доручити чату зі ШІ створити список слів («Створити зі ШІ»). Для цього застосунок відкриває вибраний вами чат із вашим запитом (тема або ваші слова, рівень, рідна мова) й копіює запит у буфер обміну. Дані, які ви вводите в чаті, обробляє цей сервіс за власною політикою конфіденційності. Застосунок відкриває чат і копіює запит лише після того, як ви натиснете «Створити зі ШІ».",
        ]),
        ("Наш сервер", [
            "Сервер розміщено в Іспанії, на території Європейського Союзу, у хостинг-провайдера IONOS. Сервер не веде журналу доступу з IP-адресами. Сервіс перегонів веде технічний журнал без IP-адрес і без випадкового ідентифікатора гравця. До журналу потрапляють код кімнати, номер гравця, рівень, місце й очки.",
        ]),
        ("Дитячий режим", [
            "У дитячому режимі немає перегонів, чатів і реклами. Для цього режиму застосунок завантажує дитячий пакет із GitHub. Батьки можуть відкрити свій розділ, натиснувши значок замка вгорі. У цьому розділі видно прогрес, пункт «Повідомити про проблему» та, якщо є нова версія, посилання на App Store. З дитячого режиму застосунок нічого нам не надсилає, крім автоматичних звітів про помилки, якщо ви дозволили їх надсилати.",
        ]),
        ("Дозволи", [
            "Доступ до мікрофона потрібен, щоб записувати ваше мовлення. Дозвіл на розпізнавання мовлення потрібен для функцій «Вільне мовлення» та «Диктування по літерах».",
        ]),
        ("Резервні копії в iOS", [
            "Якщо ви користуєтеся резервним копіюванням в iCloud або створюєте резервну копію пристрою, Apple включає дані Say On до резервної копії так само, як дані будь-якого іншого застосунку. Мовні пакети до резервної копії не включаються. До резервного копіювання застосовується політика конфіденційності Apple.",
        ]),
        ("Видалення даних", [
            "Прогрес у навчанні, записи та додані вами слова зберігаються на вашому пристрої. Якщо ви користуєтеся резервним копіюванням Apple, ці дані також є у вашій резервній копії. Якщо ви видалите застосунок, ці дані буде видалено з пристрою. Очки перегонів можна видалити в застосунку на вкладці «Грати». Ми видалимо надісланий вами звіт про проблему на ваш запит. Для цього напишіть нам і вкажіть дату й час звіту.",
        ]),
        ("Ваші права", [
            "Відповідно до Загального регламенту про захист даних (GDPR) ви маєте право на доступ до своїх персональних даних, їх виправлення й видалення, обмеження їх обробки та заперечення проти такої обробки. Ви також можете подати скаргу до наглядового органу із захисту персональних даних. Ми обробляємо дані про перегони та звіти про проблеми, щоб забезпечити роботу цих функцій і виправляти помилки (підпункти (b) і (f) пункту 1 статті 6 GDPR). Автоматичні звіти про помилки ми обробляємо лише за вашою згодою (підпункт (a) пункту 1 статті 6 GDPR).",
        ]),
        ("Зміни", [
            "Якщо ця політика зміниться, її нову версію буде опубліковано тут. Дата вгорі показує, коли опубліковану версію востаннє оновлено.",
        ]),
        ("Зв’язок із нами", [
            "Abbas Hoseiny, Німеччина. " + (f"Якщо маєте запитання про конфіденційність або застосунок, напишіть нам на {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Електронну адресу буде додано до публікації]"),
        ]),
    ],
)

P["ru"] = dict(
    title="Политика конфиденциальности",
    date="Последнее обновление: 2 декабря 2026 года",
    intro="Say On — приложение для iPhone и iPad, в котором можно изучать языки и тренировать произношение. В этой политике конфиденциальности мы простыми словами объясняем, что происходит с вашими данными. Если коротко, ваши аудиозаписи остаются на устройстве, и произношение проверяется там же. Наш сервер используется для гонок с другими игроками, проверки наличия новой версии и приёма сообщений о проблемах.",
    parts=[
        ("Что остаётся на устройстве", [
            "Ваши аудиозаписи обрабатываются и произношение проверяется только на вашем устройстве. Ни записи, ни данные проверки произношения нам никогда не отправляются. Произношение проверяет модель, которая работает на устройстве. Данные о ходе обучения и добавленные вами слова хранятся на устройстве. Ниже описано, когда данные могут передаваться за его пределы: при импорте из чата с ИИ, во время гонок и при резервном копировании средствами iOS. В Say On нет учётных записей, рекламы, отслеживания и инструментов аналитики.",
        ]),
        ("Языковые пакеты", [
            "Приложение загружает с GitHub записи озвучки, тексты, модель для проверки произношения, пакет для детского режима и обучающие видео. Сервис GitHub принадлежит компании GitHub, Inc. (США), входящей в состав Microsoft. Как и при любой загрузке с GitHub, сервис получает ваш IP-адрес. Пока набор записей ещё не полностью сохранён на вашем устройстве, приложение при необходимости загружает оттуда отдельные записи. В этом случае GitHub может определить, какие части файла загружаются. При запуске, а затем не чаще одного раза в час приложение проверяет на GitHub, есть ли более новая версия языкового пакета. При этом действует политика конфиденциальности GitHub.",
        ]),
        ("Сервисы Apple на устройстве", [
            "Для функций «Свободная речь» и «По буквам» приложение использует распознавание речи iOS на устройстве. Когда вы добавляете свои слова, приложение использует перевод средствами iOS. Необходимые для этого языковые данные iOS загружает с серверов Apple. Ваши аудиозаписи нам не отправляются.",
        ]),
        ("Гонки с другими игроками", [
            "Когда вы открываете вкладку «Играть», приложение запрашивает у нашего сервера количество игроков в сети. При этом идентификатор не передаётся. Приложение передаёт серверу ваш идентификатор только тогда, когда вы ищете открытую гонку, пользуетесь комнатой с кодом или удаляете свои очки гонок.",
            ("Что отправляет приложение", "Приложение отправляет случайный идентификатор, который создаёт само, сведения о вашем зверьке и его особенности из заданного списка, флаг (по региону устройства или выбранный вами, в том числе нейтральный), изучаемый язык, ваш уровень, тип гонки и версию приложения. Во время гонки также передаются данные о вашем продвижении, ошибках, времени и реакциях. Из приложения создателя комнаты или первого участника открытой гонки также передаются задания для гонки."),
            ("Что хранит сервер", "На постоянной основе сервер хранит только очки гонок отдельно для каждого изучаемого языка и уровня. Они записываются под случайным идентификатором, который не связан с именем, адресом электронной почты или учётной записью. Остальные данные хранятся только в оперативной памяти до закрытия комнаты. Комната закрывается через десять минут после того, как из неё вышли все игроки, и в любом случае не позднее чем через восемь часов с момента создания. Сервер хранит ваш IP-адрес в оперативной памяти, пока открыто соединение. Когда вы создаёте комнату, сервер запоминает ваш идентификатор на срок до одного часа, чтобы ограничить количество комнат, которые можно создать за час."),
            ("Что видят другие игроки", "Другие игроки видят вашего зверька с именем из заданного списка в приложении, например «Умная Кошка», ваш флаг, прогресс, ошибки и время в гонке, а при подборе игроков для открытой гонки — вашу лигу. В комнате также отображается уведомление, если у вас другая версия приложения. Возможности вводить произвольный текст, отправлять фотографии или обмениваться сообщениями нет. Для реакций предусмотрены заданные значки и звуковой сигнал клаксона."),
            ("Удаление очков", "На вкладке «Играть» есть команда «Удалить очки гонок». По этой команде сервер удаляет ваши очки."),
        ]),
        ("Проверка обновлений", [
            "При запуске, а затем не чаще одного раза в шесть часов приложение запрашивает у нашего сервера, есть ли более новая версия. Передаётся только IP-адрес, необходимый для соединения. Сервер его не сохраняет.",
        ]),
        ("Сообщить о проблеме", [
            "Когда вы выбираете в приложении «Сообщить о проблеме» и отправляете отчёт, на наш сервер поступает текстовый файл.",
            ("Что входит в отчёт", "Ваш комментарий, дата и время, версия приложения, модель устройства и версия iOS, языки и ваш уровень, наличие разрешения на доступ к микрофону, состояние языкового пакета и сервисов, последние ошибки, свободное место на устройстве и технический журнал за последний час. В журнале могут быть коды комнат и имя вашего зверька из гонок."),
            ("Каких данных нет в отчёте", "В отчёт не входят аудиозаписи, добавленные вами слова и предложения (в журнале они приведены в нечитаемом виде), а также ваш идентификатор для гонок."),
            ("Как используется отчёт", "Отчёт хранится на нашем сервере и используется только для поиска ошибки. Он остаётся там 90 дней, после чего сервер автоматически его удаляет. Первые 16 строк отчёта (ваш комментарий, дата, версия, устройство, языки, уровень, состояние, последние ошибки, свободное место и, если хватает места, начало журнала) разработчик получает в сообщении через мессенджер Telegram, оператор которого находится за пределами Европейского союза. Чтобы предотвратить злоупотребления отправкой отчётов, сервер хранит IP-адрес, с которого отправлен отчёт, в оперативной памяти около суток."),
            ("Отправить отчёт в виде файла", "Если отправить отчёт не удаётся, вы можете поделиться им как файлом. Он поступит только туда, куда вы его отправите."),
            ("Автоматические отчёты об ошибках", "При первом запуске приложение спрашивает, можно ли автоматически отправлять отчёты об ошибках. Только если вы согласитесь, приложение само отправит отчёт при отсутствии встроенных материалов, например аудиозаписи к предложению или изображения. Такой отчёт содержит те же сведения, что и описанный выше, без вашего комментария. Это действует и в детском режиме. Вы можете в любой момент изменить свой выбор в настройках («Отправлять отчёты об ошибках автоматически»)."),
        ]),
        ("Импорт из чата с ИИ", [
            "На вкладке «Слова» можно попросить чат с ИИ составить список слов («Создать с AI»). Приложение открывает выбранный вами чат с запросом, в котором указаны тема или ваши слова, ваш уровень и родной язык. Этот же запрос приложение копирует в буфер обмена. Всё, что вы вводите в чате, обрабатывается этим сервисом в соответствии с его политикой конфиденциальности. Чат открывается и запрос копируется только после того, как вы нажмёте «Создать с AI».",
        ]),
        ("Наш сервер", [
            "Сервер размещён у провайдера IONOS в Европейском союзе (Испания). Сервер не ведёт журнал доступа с IP-адресами. Сервис гонок ведёт технический журнал, в котором фиксируются код комнаты, номер игрока, уровень, занятое место и очки. IP-адреса и случайный идентификатор в этот журнал не записываются.",
        ]),
        ("Детский режим", [
            "В детском режиме нет гонок, чатов и рекламы. Для этого режима приложение загружает пакет с GitHub. Чтобы открыть раздел «Для родителей», нужно нажать на значок замка вверху. В этом разделе можно посмотреть данные о ходе обучения, выбрать «Сообщить о проблеме» и, если доступна новая версия, перейти по ссылке в App Store. Из детского режима приложение отправляет нам только автоматические отчёты об ошибках и только с вашего разрешения.",
        ]),
        ("Разрешения", [
            "Доступ к микрофону нужен для записи вашей речи. Распознавание речи нужно для функций «Свободная речь» и «По буквам».",
        ]),
        ("Резервное копирование в iOS", [
            "Если вы пользуетесь функцией резервного копирования iCloud или создаёте резервную копию устройства, Apple включает в неё данные Say On так же, как данные других приложений. Языковые пакеты в резервную копию не входят. При этом действует политика конфиденциальности Apple.",
        ]),
        ("Удаление данных", [
            "Данные о ходе обучения, аудиозаписи и добавленные вами слова хранятся на устройстве, а если вы пользуетесь резервным копированием Apple, то и в резервной копии. При удалении приложения эти данные удаляются с устройства. Удалить очки гонок можно в приложении на вкладке «Играть». По вашему запросу мы удалим отправленный вами отчёт о проблеме. Напишите нам и укажите дату и время отправки отчёта.",
        ]),
        ("Ваши права", [
            "В соответствии с Общим регламентом по защите данных (GDPR) вы вправе получить доступ к своим персональным данным, потребовать их исправления или удаления, потребовать ограничения их обработки, возражать против их обработки и подать жалобу в надзорный орган по защите данных. Мы обрабатываем данные о гонках и данные из отчётов о проблемах, чтобы обеспечить работу этих функций и устранять ошибки (подпункты (b) и (f) пункта 1 статьи 6 GDPR). Автоматические отчёты об ошибках мы обрабатываем только с вашего согласия (подпункт (a) пункта 1 статьи 6 GDPR).",
        ]),
        ("Изменения", [
            "Если политика изменится, мы опубликуем здесь новую версию. Дата последнего обновления указана вверху.",
        ]),
        ("Контакты", [
            "Abbas Hoseiny, Германия. " + (f"По вопросам о конфиденциальности и приложении пишите на {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Адрес электронной почты будет указан до публикации]"),
        ]),
    ],
)

P["pl"] = dict(
    title="Polityka prywatności",
    date="Ostatnia aktualizacja: 2 grudnia 2026 r.",
    intro="Say On to aplikacja na iPhone’a i iPada do nauki języków i ćwiczenia wymowy. Ta polityka w prosty sposób wyjaśnia, co dzieje się z Twoimi danymi. W skrócie: nagrania i ocena wymowy pozostają na Twoim urządzeniu. Nasz serwer obsługuje wyścigi z innymi graczami, sprawdzanie dostępności nowej wersji aplikacji i zgłoszenia problemów.",
    parts=[
        ("Co zostaje na urządzeniu", [
            "Twoje nagrania są przetwarzane wyłącznie na Twoim urządzeniu i nigdy do nas nie trafiają. Wymowę sprawdza model działający na urządzeniu, a wyniki sprawdzania również nie są nam przesyłane. Postępy w nauce i Twoje własne słowa są zapisywane na urządzeniu. W kolejnych częściach wyjaśniamy, kiedy niektóre z tych danych opuszczają urządzenie (import z czatu AI, wyścigi, kopie zapasowe iOS). Say On nie ma kont użytkowników, reklam, mechanizmów śledzenia ani narzędzi analitycznych.",
        ]),
        ("Pakiety językowe", [
            "Aplikacja pobiera głosy, teksty, model do oceny wymowy, pakiet dla dzieci i filmy instruktażowe z GitHub (GitHub, Inc., USA, spółka należąca do Microsoft). Jak przy każdym pobieraniu, GitHub otrzymuje Twój adres IP. Dopóki zbiór nagrań nie znajduje się jeszcze w całości na Twoim urządzeniu, aplikacja w razie potrzeby pobiera stamtąd pojedyncze nagrania. GitHub może wtedy rozpoznać, które części pliku są pobierane. Przy uruchomieniu, a potem najwyżej raz na godzinę, aplikacja sprawdza w GitHub, czy jest dostępna nowsza wersja pakietu językowego. W tym zakresie obowiązuje polityka prywatności GitHub.",
        ]),
        ("Usługi Apple na urządzeniu", [
            "W funkcjach „Swobodne mówienie” i „Literowanie” aplikacja korzysta z rozpoznawania mowy przez iOS na urządzeniu, a gdy dodajesz własne słowa, korzysta z tłumaczenia w iOS. Dane językowe potrzebne do tych funkcji iOS pobiera od Apple. Twoje nagrania do nas nie trafiają.",
        ]),
        ("Wyścigi z innymi graczami", [
            "Gdy otwierasz kartę „Graj”, aplikacja pyta nasz serwer, ilu graczy jest online. Przy tym zapytaniu nie jest przesyłany żaden identyfikator. Aplikacja przesyła Twój identyfikator przy połączeniu z serwerem tylko wtedy, gdy szukasz publicznego wyścigu, korzystasz z pokoju z kodem lub usuwasz punkty wyścigowe.",
            ("Co wysyła aplikacja", "Aplikacja wysyła losowy identyfikator, który sama tworzy, Twoje zwierzę i jego cechę ze stałej listy, flagę (flagę regionu ustawionego na urządzeniu lub flagę wybraną przez Ciebie, w tym neutralną), język, którego się uczysz, Twój poziom, rodzaj wyścigu i wersję aplikacji. W trakcie wyścigu aplikacja przesyła również dane o Twoich postępach i błędach, a także Twój czas i reakcje. Osoba prowadząca pokój lub pierwszy gracz w publicznym wyścigu przesyła również zadania wyścigu."),
            ("Co przechowuje serwer", "Serwer przechowuje na stałe wyłącznie Twoje punkty wyścigowe przypisane do losowego identyfikatora, osobno dla każdego języka, którego się uczysz, i każdego poziomu. Identyfikator nie jest powiązany z imieniem ani nazwiskiem, adresem e-mail ani kontem. Pozostałe dane są przechowywane wyłącznie w pamięci do zamknięcia pokoju. Pokój zamyka się dziesięć minut po wyjściu wszystkich graczy, najpóźniej jednak po ośmiu godzinach. Serwer przechowuje Twój adres IP w pamięci przez czas trwania połączenia. Gdy tworzysz pokój, serwer zachowuje Twój identyfikator przez maksymalnie godzinę, aby ograniczyć liczbę pokoi tworzonych w ciągu godziny."),
            ("Co widzą inni", "Inni gracze widzą Twoje zwierzę z nazwą ze stałej listy w aplikacji, na przykład „Mądry Kot”, Twoją flagę, postępy, błędy i czas w wyścigu. Podczas tworzenia publicznego wyścigu widzą też Twoją ligę, a w pokoju pojawia się informacja, jeśli masz inną wersję aplikacji. Nie można wpisywać własnych tekstów, udostępniać zdjęć ani wysyłać wiadomości. Do reagowania służą gotowe symbole i klakson."),
            ("Usuwanie punktów", "Na karcie „Graj” znajdziesz opcję „Usuń punkty wyścigowe”. Po jej użyciu serwer usuwa Twoje punkty."),
        ]),
        ("Nowa wersja", [
            "Przy uruchomieniu, a potem nie częściej niż co sześć godzin, aplikacja pyta nasz serwer, czy jest dostępna nowsza wersja. Jedyną przesyłaną informacją o Tobie jest adres IP, niezbędny ze względów technicznych. Adres IP nie jest zapisywany.",
        ]),
        ("Zgłoś problem", [
            "Gdy skorzystasz w aplikacji z opcji „Zgłoś problem” i wyślesz zgłoszenie, na nasz serwer trafia plik tekstowy.",
            ("Co zawiera zgłoszenie", "Twój opis problemu, datę i godzinę, wersję aplikacji, model urządzenia i wersję iOS, języki i Twój poziom, informację o tym, czy aplikacja ma dostęp do mikrofonu, stan pakietu językowego i usług, ostatnie błędy, ilość wolnego miejsca na urządzeniu oraz dziennik techniczny z ostatniej godziny. Dziennik może zawierać kody pokoi i nazwę Twojego zwierzęcia z wyścigów."),
            ("Czego zgłoszenie nie zawiera", "Nagrania, Twoje własne słowa i zdania oraz Twój identyfikator używany w wyścigach nie trafiają do zgłoszenia. Twoje własne słowa i zdania mają w dzienniku nieczytelną postać."),
            ("Co dzieje się ze zgłoszeniem", "Zgłoszenie jest przechowywane na naszym serwerze i służy wyłącznie do ustalenia przyczyny błędu. Pozostaje tam przez 90 dni, po czym serwer automatycznie je usuwa. Twórca aplikacji otrzymuje pierwszych 16 wierszy zgłoszenia (Twój opis problemu, datę, wersję, urządzenie, języki, poziom, stan pakietu i usług, ostatnie błędy, ilość wolnego miejsca oraz, jeśli jest na to miejsce, początek dziennika) w wiadomości w komunikatorze Telegram, którego operator ma siedzibę poza Unią Europejską. Aby zapobiegać nadużyciom przy przesyłaniu zgłoszeń, serwer przechowuje w pamięci adres IP, z którego wysłano zgłoszenie, przez około dobę."),
            ("Udostępnianie pliku", "Jeśli wysłanie zgłoszenia się nie powiedzie, możesz je udostępnić jako plik. Plik trafi dokładnie tam, dokąd go wyślesz."),
            ("Automatyczne raporty o błędach", "Przy pierwszym uruchomieniu aplikacja pyta, czy może automatycznie wysyłać raporty o błędach. Tylko za Twoją zgodą wysyła taki raport samodzielnie, gdy brakuje któregoś z wbudowanych materiałów, na przykład nagrania zdania lub obrazka. Raport zawiera te same dane co zgłoszenie opisane powyżej, z wyjątkiem Twojego opisu problemu. Dotyczy to również trybu dziecięcego. Możesz w każdej chwili zmienić ustawienie „Wysyłaj raporty o błędach automatycznie”."),
        ]),
        ("Import z czatu AI", [
            "Na karcie „Słowa” możesz poprosić czat AI o utworzenie listy słów („Utwórz z AI”). W tym celu aplikacja otwiera wybrany przez Ciebie czat z Twoją prośbą (tematem lub Twoimi słowami, poziomem i językiem ojczystym) i kopiuje prośbę do schowka. Wybrana usługa przetwarza to, co tam wpisujesz, zgodnie ze swoją polityką prywatności. Aplikacja otwiera czat i kopiuje prośbę dopiero wtedy, gdy dotkniesz tej opcji.",
        ]),
        ("Nasz serwer", [
            "Serwer znajduje się w Unii Europejskiej (w Hiszpanii) i jest hostowany przez IONOS. Serwer nie prowadzi dziennika dostępu zawierającego adresy IP. Usługa obsługująca wyścigi zapisuje w dzienniku technicznym kod pokoju, numer gracza, poziom, zajęte miejsce i punkty. Dziennik nie zawiera adresów IP ani losowego identyfikatora gracza.",
        ]),
        ("Tryb dziecięcy", [
            "W trybie dziecięcym nie ma wyścigów, czatów ani reklam. Na potrzeby tego trybu aplikacja pobiera pakiet dla dzieci z GitHub. Rodzice mogą przejść do swojej sekcji, stukając ikonę kłódki u góry ekranu. Znajdą tam postępy w nauce, opcję „Zgłoś problem”, a gdy dostępna jest nowa wersja, także odnośnik do App Store. W trybie dziecięcym aplikacja przesyła nam wyłącznie automatyczne raporty o błędach i tylko za Twoją zgodą.",
        ]),
        ("Uprawnienia", [
            "Dostęp do mikrofonu pozwala nagrywać Twój głos, gdy mówisz. Rozpoznawanie mowy jest potrzebne do działania funkcji „Swobodne mówienie” i „Literowanie”.",
        ]),
        ("Kopie zapasowe iOS", [
            "Jeśli korzystasz z funkcji Backup w iCloud lub tworzysz kopię zapasową urządzenia, Apple uwzględnia w kopii dane Say On tak samo jak dane innych aplikacji. Kopia nie obejmuje pakietów językowych. W tym zakresie obowiązuje polityka prywatności Apple.",
        ]),
        ("Usuwanie danych", [
            "Postępy w nauce, nagrania i Twoje własne słowa znajdują się na urządzeniu oraz w kopii zapasowej w usłudze Apple, jeśli z niej korzystasz. Po usunięciu aplikacji te dane znikną z urządzenia. Punkty wyścigowe możesz usunąć w aplikacji na karcie „Graj”. Na Twoje żądanie usuniemy wysłane przez Ciebie zgłoszenie. Napisz do nas i podaj datę oraz godzinę zgłoszenia.",
        ]),
        ("Twoje prawa", [
            "Na podstawie ogólnego rozporządzenia o ochronie danych (RODO) masz prawo dostępu do danych, ich sprostowania i usunięcia, ograniczenia przetwarzania oraz wniesienia sprzeciwu. Możesz również wnieść skargę do organu nadzorczego ds. ochrony danych osobowych. Dane dotyczące wyścigów i zgłoszeń problemów przetwarzamy, aby udostępniać te funkcje i usuwać błędy (art. 6 ust. 1 lit. b i f RODO). Automatyczne raporty o błędach przetwarzamy wyłącznie za Twoją zgodą (art. 6 ust. 1 lit. a RODO).",
        ]),
        ("Zmiany", [
            "Jeśli polityka prywatności się zmieni, opublikujemy tutaj nową wersję. Data u góry wskazuje, kiedy ostatnio ją zaktualizowano.",
        ]),
        ("Kontakt", [
            "Abbas Hoseiny, Niemcy. " + (f"Pytania dotyczące prywatności i aplikacji można wysłać na adres {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Adres e-mail zostanie podany przed publikacją]"),
        ]),
    ],
)

P["ro"] = dict(
    title="Politica de confidențialitate",
    date="Ultima actualizare: 2 decembrie 2026",
    intro="Say On este o aplicație pentru iPhone și iPad cu care poți învăța limbi și exersa pronunția. Această politică explică în termeni simpli ce se întâmplă cu datele tale. Pe scurt, înregistrările tale și evaluarea pronunției rămân pe dispozitivul tău. Serverul nostru este folosit pentru cursele cu alți jucători, pentru a verifica dacă există o versiune nouă și pentru raportarea problemelor.",
    parts=[
        ("Ce rămâne pe dispozitivul tău", [
            "Înregistrările tale sunt prelucrate, iar pronunția este evaluată exclusiv pe dispozitivul tău. Nici înregistrările, nici evaluarea nu ne sunt trimise vreodată. Evaluarea este efectuată de un model care rulează pe dispozitiv. Progresul la învățare și cuvintele adăugate de tine sunt stocate pe dispozitivul tău. Secțiunile de mai jos explică în ce situații datele respective părăsesc dispozitivul (importul dintr-un chat cu AI, cursele și copiile de siguranță realizate de iOS). Say On nu folosește conturi de utilizator, nu afișează reclame și nu folosește instrumente de urmărire sau de analiză.",
        ]),
        ("Pachete de limbă", [
            "Aplicația descarcă de pe GitHub (GitHub, Inc., SUA, companie din grupul Microsoft) vocile, textele, modelul de evaluare a pronunției, pachetul pentru copii și ghidurile video. Ca la orice descărcare, GitHub primește adresa ta IP. Cât timp o colecție de înregistrări nu se află încă în întregime pe dispozitivul tău, aplicația descarcă de acolo, la nevoie, înregistrări individuale. În acest caz, GitHub poate vedea ce părți ale unui fișier sunt descărcate. La pornire și apoi cel mult o dată pe oră, aplicația verifică pe GitHub dacă există o versiune mai nouă a pachetului de limbă. Pentru aceste operațiuni se aplică politica de confidențialitate a GitHub.",
        ]),
        ("Servicii Apple pe dispozitiv", [
            "Pentru „Vorbire liberă” și „Pe litere”, aplicația folosește recunoașterea vocală oferită de iOS pe dispozitiv. Când adaugi propriile cuvinte, aplicația folosește funcția de traducere din iOS. iOS descarcă de la Apple datele lingvistice necesare acestor funcții. Înregistrările tale nu ne sunt trimise.",
        ]),
        ("Curse cu alți jucători", [
            "Când deschizi secțiunea „Joacă”, aplicația întreabă serverul nostru câți jucători sunt online. Pentru această verificare nu se transmite niciun identificator. Aplicația folosește identificatorul tău pentru a se conecta la server numai când cauți o cursă publică, folosești o sală cu cod sau îți ștergi punctele de cursă.",
            ("Ce trimite aplicația", "Aplicația trimite un identificator aleatoriu pe care îl generează singură, animalul tău și trăsătura acestuia, ambele dintr-o listă prestabilită, un steag (cel al regiunii configurate pe dispozitiv sau unul ales de tine, inclusiv un steag neutru), limba pe care o înveți, nivelul tău, tipul cursei și versiunea aplicației. În timpul cursei, aplicația trimite și progresul tău, greșelile, timpul și reacțiile tale. Gazda unei săli sau primul jucător dintr-o cursă publică trimite și exercițiile din cursă."),
            ("Ce păstrează serverul", "Serverul păstrează permanent doar punctele tale de cursă, pentru fiecare limbă pe care o înveți și pentru fiecare nivel, sub identificatorul aleatoriu. Identificatorul nu este asociat cu un nume, cu o adresă de e-mail sau cu un cont. Toate celelalte date sunt păstrate doar în memorie până la închiderea sălii. Sala se închide la zece minute după ce au ieșit toți jucătorii și, în orice caz, după cel mult opt ore. Serverul păstrează adresa ta IP în memorie cât timp conexiunea este activă. Când creezi o sală, serverul păstrează identificatorul tău timp de cel mult o oră pentru a limita numărul de săli create într-o oră."),
            ("Ce văd ceilalți jucători", "Ceilalți jucători văd animalul tău, cu un nume din lista prestabilită a aplicației, de exemplu „Pisică Isteață”, steagul tău, precum și progresul, greșelile și timpul tău în cursă. La pregătirea unei curse publice văd și liga ta, iar într-o sală văd o notificare dacă ai o altă versiune a aplicației. Nu există texte introduse liber, fotografii sau mesaje. Poți reacționa folosind simboluri prestabilite sau un claxon."),
            ("Ștergerea punctelor", "În secțiunea „Joacă” găsești opțiunea „Șterge punctele de cursă”. Când o folosești, serverul îți șterge punctele."),
        ]),
        ("Versiune nouă", [
            "La pornire și apoi cel mult o dată la șase ore, aplicația întreabă serverul nostru dacă există o versiune mai nouă. Singura informație despre tine care se transmite este adresa IP, necesară din motive tehnice. Adresa IP nu este stocată.",
        ]),
        ("Raportează o problemă", [
            "Când folosești opțiunea „Raportează o problemă” din aplicație și trimiți raportul, pe serverul nostru ajunge un fișier text.",
            ("Ce conține raportul", "Mesajul tău, data și ora, versiunea aplicației, modelul dispozitivului și versiunea iOS, limbile și nivelul tău, informația dacă aplicația are permisiunea de a folosi microfonul, starea pachetului de limbă și a serviciilor, cele mai recente erori, spațiul de stocare disponibil și jurnalul tehnic din ultima oră. Jurnalul poate conține coduri de sală și numele animalului cu care participi la curse."),
            ("Ce nu conține raportul", "Raportul nu conține înregistrări, cuvintele și propozițiile adăugate de tine sau identificatorul folosit în curse. În jurnal, cuvintele și propozițiile adăugate de tine sunt mascate ca să nu poată fi citite."),
            ("Cum este folosit raportul", "Raportul este stocat pe serverul nostru și este folosit exclusiv pentru a identifica eroarea. Rămâne acolo 90 de zile, apoi serverul îl șterge automat. Dezvoltatorul primește primele 16 rânduri ale raportului (mesajul tău, data, versiunea, dispozitivul, limbile, nivelul, starea, cele mai recente erori, spațiul de stocare disponibil și, dacă mai este loc, începutul jurnalului) într-un mesaj prin serviciul de mesagerie Telegram, al cărui operator are sediul în afara Uniunii Europene. Pentru a preveni folosirea abuzivă a canalului de raportare, serverul păstrează în memorie, timp de aproximativ o zi, adresa IP de la care a fost trimis raportul."),
            ("Partajarea ca fișier", "Dacă trimiterea nu reușește, poți partaja raportul ca fișier. În acest caz, fișierul ajunge exact la destinația pe care o alegi."),
            ("Rapoarte automate de eroare", "La prima pornire, aplicația te întreabă dacă poate trimite automat rapoarte de eroare. Numai dacă îți dai acordul, aplicația trimite automat un astfel de raport când lipsește un element din conținutul inclus în aplicație, de exemplu înregistrarea audio a unei propoziții sau o imagine. Raportul are același conținut descris mai sus, fără un mesaj de la tine. Această regulă se aplică și în „Modul pentru copii”. Poți schimba oricând această opțiune din configurări („Trimite automat rapoartele de eroare”)."),
        ]),
        ("Import dintr-un chat cu AI", [
            "În secțiunea „Cuvinte” poți cere unui chat cu AI să îți creeze o listă de cuvinte („Creează cu AI”). Pentru aceasta, aplicația deschide serviciul de chat ales de tine cu solicitarea ta (un subiect sau cuvintele tale, nivelul și limba maternă) și copiază solicitarea în clipboard. Datele pe care le introduci acolo sunt prelucrate de serviciul respectiv potrivit propriei politici de confidențialitate. Aplicația face acest lucru numai când apeși opțiunea.",
        ]),
        ("Serverul nostru", [
            "Serverul este găzduit de furnizorul IONOS în Uniunea Europeană (Spania). Serverul nu păstrează un jurnal de acces care să conțină adrese IP. Serviciul pentru curse înregistrează într-un jurnal tehnic codul sălii, numărul jucătorului, nivelul, locul ocupat și punctele, fără adrese IP și fără identificatorul folosit în curse.",
        ]),
        ("Modul pentru copii", [
            "În „Modul pentru copii” nu există curse, chat-uri sau reclame. Pentru acest mod, aplicația descarcă pachetul pentru copii de pe GitHub. Părinții deschid secțiunea „Pentru părinți” apăsând pe lacătul din partea de sus. Acolo sunt afișate progresul, opțiunea „Raportează o problemă” și, când există o versiune nouă, linkul către App Store. În „Modul pentru copii”, aplicația ne trimite doar rapoarte automate de eroare, dacă ai permis trimiterea lor.",
        ]),
        ("Permisiuni", [
            "Microfonul este folosit pentru a te înregistra când vorbești. Recunoașterea vocală este folosită pentru „Vorbire liberă” și „Pe litere”.",
        ]),
        ("Copii de siguranță în iOS", [
            "Dacă folosești funcția Backup iCloud sau faci o copie de siguranță a dispozitivului, Apple include în copie datele aplicației la fel ca pentru orice altă aplicație. Pachetele de limbă sunt excluse. Pentru aceste copii de siguranță se aplică politica de confidențialitate a Apple.",
        ]),
        ("Ștergerea datelor", [
            "Progresul la învățare, înregistrările și cuvintele adăugate de tine se află pe dispozitivul tău și, dacă folosești funcția de backup de la Apple, și în copia de siguranță. Dacă dezinstalezi aplicația, aceste date sunt șterse de pe dispozitiv. Îți poți șterge punctele de cursă din secțiunea „Joacă” a aplicației. La cerere, ștergem raportul pe care l-ai trimis pentru a semnala o problemă. Scrie-ne și indică data și ora raportului.",
        ]),
        ("Drepturile tale", [
            "În temeiul Regulamentului general privind protecția datelor, ai dreptul de acces la datele tale, dreptul la rectificare, dreptul la ștergerea datelor, dreptul la restricționarea prelucrării și dreptul la opoziție. De asemenea, ai dreptul de a depune o plângere la o autoritate de supraveghere în domeniul protecției datelor. Prelucrăm datele privind cursele și rapoartele privind problemele semnalate pentru a pune la dispoziție aceste funcții și pentru a remedia erorile (art. 6 alin. (1) lit. (b) și (f) din RGPD). Prelucrăm rapoartele automate de eroare numai cu consimțământul tău (lit. (a)).",
        ]),
        ("Modificări", [
            "Dacă această politică se modifică, noua versiune va fi publicată aici. Data din partea de sus indică ultima actualizare.",
        ]),
        ("Contact", [
            "Abbas Hoseiny, Germania. " + (f"Pentru întrebări despre confidențialitate sau aplicație, scrie la {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Adresa de e-mail va fi adăugată înainte de publicare]"),
        ]),
    ],
)

P["fa"] = dict(
    title="سیاست حریم خصوصی",
    date="آخرین به‌روزرسانی: ۲ دسامبر ۲۰۲۶",
    intro="Say On برنامه‌ای برای یادگیری زبان و تمرین تلفظ روی iPhone و iPad است. این سیاست به زبان ساده توضیح می‌دهد که با داده‌های شما چه می‌کنیم. به‌طور خلاصه، صداهای ضبط‌شدهٔ شما روی دستگاه خودتان می‌مانند و تلفظتان هم همان‌جا بررسی می‌شود. سرور ما برای مسابقه با دیگران، بررسی وجود نسخهٔ جدید و دریافت گزارش‌های مشکل به کار می‌رود.",
    parts=[
        ("چه چیزهایی روی دستگاه شما می‌مانند", [
            "صدای ضبط‌شدهٔ شما فقط روی دستگاه خودتان پردازش می‌شود و هرگز برای ما ارسال نمی‌شود. بررسی تلفظ هم فقط روی دستگاه و با استفاده از یک مدل انجام می‌شود. هیچ داده‌ای از این بررسی برای ما ارسال نمی‌شود. پیشرفت یادگیری و کلمه‌های خودتان روی دستگاه ذخیره می‌شوند. در بخش‌های بعد توضیح می‌دهیم در چه شرایطی داده‌ها از دستگاه خارج می‌شوند، از جمله هنگام وارد کردن داده از گفت‌وگو با هوش مصنوعی، شرکت در مسابقه‌ها یا پشتیبان‌گیری با iOS. Say On حساب کاربری، تبلیغات، ردیابی و ابزار تحلیل ندارد.",
        ]),
        ("بسته‌های زبان", [
            "برنامه صداها، متن‌ها، مدل بررسی تلفظ، بستهٔ کودکان و ویدیوهای آموزشی را از GitHub (شرکت آمریکایی GitHub, Inc.، از شرکت‌های زیرمجموعهٔ مایکروسافت) دریافت می‌کند. مانند هر دانلود دیگری، GitHub از نشانی IP شما مطلع می‌شود. تا زمانی که مجموعه‌ای از صداهای ضبط‌شده هنوز به‌طور کامل روی دستگاه شما نیست، برنامه در صورت نیاز صداهای ضبط‌شده را تک‌تک از آنجا دریافت می‌کند. در این حالت، GitHub می‌تواند تشخیص دهد که کدام بخش‌های یک فایل دریافت می‌شوند. برنامه هنگام شروع به کار و پس از آن حداکثر یک بار در هر ساعت در GitHub بررسی می‌کند که آیا بستهٔ زبان جدیدتری موجود است. سیاست حریم خصوصی GitHub در این مورد اعمال می‌شود.",
        ]),
        ("سرویس‌های Apple روی دستگاه", [
            "برنامه برای «صحبت آزاد» و «هجی کردن» از قابلیت تشخیص گفتار iOS روی دستگاه استفاده می‌کند و وقتی کلمه‌های خودتان را اضافه می‌کنید، از قابلیت ترجمهٔ iOS استفاده می‌کند. iOS داده‌های زبانی لازم برای این قابلیت‌ها را از Apple دانلود می‌کند. صداهای ضبط‌شدهٔ شما برای ما ارسال نمی‌شوند.",
        ]),
        ("مسابقه با دیگران", [
            "وقتی بخش «بازی» را باز می‌کنید، برنامه از سرور ما می‌پرسد چند بازیکن آنلاین هستند. برای این پرس‌وجو هیچ شناسه‌ای ارسال نمی‌شود. برنامه فقط وقتی با شناسهٔ شما به سرور وصل می‌شود که دنبال یک مسابقهٔ عمومی بگردید، از اتاقی با کد استفاده کنید یا امتیازهای مسابقه‌تان را حذف کنید.",
            ("برنامه چه می‌فرستد", "شناسه‌ای تصادفی که خود برنامه می‌سازد، حیوان شما و ویژگی‌اش از یک فهرست ثابت، یک پرچم (پرچم منطقهٔ تنظیم‌شده روی دستگاه یا پرچمی که خودتان انتخاب می‌کنید، از جمله پرچم خنثی)، زبانی که یاد می‌گیرید، سطح شما، نوع مسابقه و نسخهٔ برنامه. در طول مسابقه، پیشرفت، اشتباه‌ها، زمان و واکنش‌های شما هم ارسال می‌شوند. میزبان اتاق یا اولین بازیکن یک مسابقهٔ عمومی، تمرین‌های مسابقه را هم می‌فرستد."),
            ("سرور چه چیزی ذخیره می‌کند", "سرور فقط امتیازهای مسابقهٔ شما را به تفکیک زبان یادگیری و سطح، با شناسهٔ تصادفی‌تان، به‌طور دائمی ذخیره می‌کند. این شناسه به نام، نشانی ایمیل یا حساب کاربری پیوند ندارد. بقیهٔ داده‌ها فقط در حافظه می‌مانند تا اتاق بسته شود. اتاق ده دقیقه پس از خروج همه بسته می‌شود و در هر صورت بعد از هشت ساعت بسته خواهد شد. سرور نشانی IP شما را تا زمانی که اتصال برقرار است در حافظه نگه می‌دارد. وقتی اتاقی می‌سازید، سرور شناسهٔ شما را حداکثر تا یک ساعت در حافظه نگه می‌دارد تا تعداد اتاق‌هایی را که در هر ساعت می‌توانید بسازید محدود کند."),
            ("دیگران چه می‌بینند", "دیگران حیوان شما را با نامی از فهرست ثابت برنامه، مثل «گربه‌ی باهوش»، می‌بینند. پرچم، پیشرفت، اشتباه‌ها و زمان شما در مسابقه را هم می‌بینند. هنگام تشکیل یک مسابقهٔ عمومی، لیگ شما هم نمایش داده می‌شود. در اتاق، اگر نسخهٔ برنامهٔ شما متفاوت باشد، این تفاوت به دیگران نشان داده می‌شود. امکان نوشتن متن دلخواه، فرستادن عکس یا ارسال پیام وجود ندارد. واکنش‌ها به نمادهای از پیش تعیین‌شده و یک بوق محدودند."),
            ("حذف امتیازها", "در بخش «بازی»، گزینهٔ «حذف امتیازهای مسابقه» را پیدا می‌کنید. با استفاده از آن، سرور امتیازهای شما را حذف می‌کند."),
        ]),
        ("نسخهٔ جدید", [
            "برنامه هنگام شروع به کار از سرور ما می‌پرسد که آیا نسخهٔ جدیدتری موجود است. پس از آن، در هر بازهٔ شش‌ساعته حداکثر یک بار این بررسی را انجام می‌دهد. جز نشانی IP که از نظر فنی لازم است، هیچ اطلاعاتی دربارهٔ شما ارسال نمی‌شود. نشانی IP هم ذخیره نمی‌شود.",
        ]),
        ("گزارش مشکل", [
            "وقتی از گزینهٔ «گزارش مشکل» در برنامه استفاده می‌کنید و گزارش را می‌فرستید، یک فایل متنی به سرور ما ارسال می‌شود.",
            ("محتوای گزارش", "یادداشت شما، تاریخ و ساعت، نسخهٔ برنامه، مدل دستگاه و نسخهٔ iOS، زبان‌ها و سطح شما، وضعیت مجوز میکروفون، وضعیت بستهٔ زبان و سرویس‌ها، آخرین خطاها، فضای ذخیره‌سازی آزاد و گزارش فنی یک ساعت گذشته. گزارش فنی ممکن است شامل کدهای اتاق و نام حیوان شما در مسابقه‌ها باشد."),
            ("چه چیزهایی در گزارش نیست", "گزارش شامل صداهای ضبط‌شده، کلمه‌ها و جمله‌های خودتان یا شناسهٔ مسابقه‌ها نیست. کلمه‌ها و جمله‌های خودتان در گزارش فنی به شکلی ثبت می‌شوند که خواندنی نباشند."),
            ("پس از ارسال، چه اتفاقی برای گزارش می‌افتد؟", "گزارش روی سرور ما ذخیره می‌شود و فقط برای پیدا کردن خطا به کار می‌رود. گزارش ۹۰ روز روی سرور می‌ماند و پس از آن، سرور خودش آن را حذف می‌کند. توسعه‌دهنده ۱۶ خط اول گزارش را (یادداشت شما، تاریخ، نسخه، دستگاه، زبان‌ها، سطح، وضعیت، آخرین خطاها، فضای ذخیره‌سازی آزاد و، اگر جا باشد، ابتدای گزارش فنی) در قالب یک پیام از طریق پیام‌رسان Telegram دریافت می‌کند. گردانندهٔ این سرویس در خارج از اتحادیهٔ اروپا مستقر است. برای جلوگیری از سوءاستفاده از مسیر ارسال گزارش، سرور نشانی IP مربوط به گزارش را حدود یک روز در حافظه نگه می‌دارد."),
            ("اشتراک‌گذاری به‌صورت فایل", "اگر ارسال گزارش ناموفق باشد، می‌توانید آن را به‌صورت فایل به اشتراک بگذارید. فایل دقیقاً به همان مقصدی می‌رود که برای ارسال انتخاب می‌کنید."),
            ("گزارش‌های خودکار خطا", "در اولین اجرا، برنامه می‌پرسد که آیا اجازه دارد گزارش‌های خطا را به‌طور خودکار بفرستد. اگر اجازه بدهید، برنامه هر وقت بخشی از محتوای خود برنامه، مثل صدای ضبط‌شدهٔ یک جمله یا یک تصویر، موجود نباشد، خودش گزارش خطا می‌فرستد. ارسال خودکار فقط با اجازهٔ شما انجام می‌شود. این گزارش همان اطلاعاتی را دارد که در بالا آمده، بدون یادداشت شما. این قاعده در «حالت کودک» هم برقرار است. هر وقت بخواهید، می‌توانید این اجازه را در تنظیمات، از طریق گزینهٔ «ارسال خودکار گزارش خطا»، تغییر دهید."),
        ]),
        ("وارد کردن از گفت‌وگو با هوش مصنوعی", [
            "در بخش «کلمه‌ها» می‌توانید با گزینهٔ «ساختن با هوش مصنوعی» از یک سرویس گفت‌وگو با هوش مصنوعی بخواهید فهرستی از کلمه‌ها برایتان بسازد. برای این کار، برنامه سرویس گفت‌وگوی انتخابی شما را با درخواستتان (موضوع یا کلمه‌های خودتان، سطح و زبان مادری‌تان) باز می‌کند و درخواست را در کلیپ‌بورد کپی می‌کند. هرچه در آنجا وارد کنید، همان سرویس طبق سیاست حریم خصوصی خودش پردازش می‌کند. این کار فقط با لمس گزینه از سوی شما انجام می‌شود.",
        ]),
        ("سرور ما", [
            "سرور نزد ارائه‌دهندهٔ خدمات IONOS در اتحادیهٔ اروپا (اسپانیا) قرار دارد. سرور هیچ گزارش دسترسیِ حاوی نشانی‌های IP نگه نمی‌دارد. سرویس مسابقه‌ها یک گزارش فنی بدون نشانی IP و بدون شناسه ثبت می‌کند که شامل کد اتاق، شمارهٔ بازیکن، سطح، رتبه و امتیاز است.",
        ]),
        ("حالت کودک", [
            "در «حالت کودک» مسابقه، گفت‌وگو و تبلیغات وجود ندارد. برنامه بستهٔ کودکان را برای این حالت از GitHub دریافت می‌کند. والدین از طریق قفل بالای صفحه به بخش «برای والدین» دسترسی دارند. در آن بخش، پیشرفت، گزینهٔ «گزارش مشکل» و، اگر نسخهٔ جدیدی موجود باشد، پیوند App Store نمایش داده می‌شوند. در «حالت کودک»، برنامه چیزی برای ما نمی‌فرستد، مگر گزارش‌های خودکار خطا در صورتی که اجازهٔ ارسالشان را داده باشید.",
        ]),
        ("مجوزها", [
            "مجوز میکروفون برای ضبط صدا هنگام صحبت کردن شماست. مجوز تشخیص گفتار برای «صحبت آزاد» و «هجی کردن» است.",
        ]),
        ("پشتیبان‌گیری iOS", [
            "اگر از iCloud Backup استفاده کنید یا از دستگاهتان نسخهٔ پشتیبان بگیرید، Apple از داده‌های این برنامه هم مانند هر برنامهٔ دیگری نسخهٔ پشتیبان می‌گیرد. بسته‌های زبان در نسخهٔ پشتیبان قرار نمی‌گیرند. سیاست حریم خصوصی Apple در این مورد اعمال می‌شود.",
        ]),
        ("حذف داده‌ها", [
            "پیشرفت یادگیری، صداهای ضبط‌شده و کلمه‌های خودتان روی دستگاهتان هستند و اگر از پشتیبان‌گیری Apple استفاده کنید، در نسخهٔ پشتیبانتان نزد Apple هم قرار دارند. اگر برنامه را حذف کنید، این داده‌ها از روی دستگاه پاک می‌شوند. می‌توانید امتیازهای مسابقه را در بخش «بازی» برنامه حذف کنید. اگر درخواست کنید، گزارش مشکلی را که فرستاده‌اید حذف می‌کنیم. برای این کار، تاریخ و ساعت گزارش را برای ما بنویسید.",
        ]),
        ("حقوق شما", [
            "طبق مقررات عمومی حفاظت از داده‌ها، حق دسترسی به داده‌ها، اصلاح و حذف آن‌ها، محدودیت پردازش و اعتراض به پردازش را دارید. همچنین می‌توانید نزد یکی از مراجع نظارتی حفاظت از داده‌ها شکایت کنید. داده‌های مربوط به مسابقه‌ها و گزارش‌های مشکل را برای ارائهٔ این قابلیت‌ها و رفع خطاها پردازش می‌کنیم (مادهٔ ۶، بند ۱، اجزای (b) و (f) مقررات عمومی حفاظت از داده‌ها). گزارش‌های خودکار خطا را فقط با رضایت شما پردازش می‌کنیم (جزء (a) همان بند).",
        ]),
        ("تغییرات", [
            "اگر این سیاست تغییر کند، نسخهٔ جدید آن همین‌جا منتشر می‌شود. تاریخ بالای صفحه نشان می‌دهد این سیاست آخرین بار چه زمانی به‌روزرسانی شده است.",
        ]),
        ("تماس", [
            "Abbas Hoseiny، آلمان. " + (f"اگر دربارهٔ حریم خصوصی یا برنامه سؤالی دارید، به {KONTAKT_MAIL} ایمیل بزنید." if KONTAKT_MAIL else "[نشانی ایمیل پیش از انتشار درج می‌شود]"),
        ]),
    ],
)

P["ku"] = dict(
    title="Siyaseta parastina daneyan",
    date="Cara dawî di 2 Kanûna Pêşîn 2026 de hatiye nûkirin",
    intro="Say On sepaneke ji bo iPhone û iPad e ku pê dikarî zimanan fêr bibî û bilêvkirinê temrîn bikî. Ev siyaseta parastina daneyan bi zimanekî hêsan rave dike ka bi daneyên te re çi dibe. Bi kurtî, tomarên dengê te û kontrola bilêvkirina te li ser amûra te dimînin. Em servera xwe ji bo pêşbaziyên bi lîstikvanên din re, kontrola hebûna guhertoyeke nûtir û raporên pirsgirêkan bi kar tînin.",
    parts=[
        ("Li ser amûra te çi dimîne", [
            "Tomarên dengê te û kontrola bilêvkirina te tenê li ser amûra te tên pêvajokirin û qet ji me re nayên şandin. Modelek li ser amûrê bilêvkirina te kontrol dike. Pêşveçûna te di fêrbûnê de û peyvên te yên xwe li ser amûra te tên hilanîn. Beşên li jêr rave dikin ka kengî ji van daneyan tiştek ji amûrê derdikeve (anîna daneyan ji sohbeteke AI, pêşbazî û kopiyên yedek ên iOS). Di Say On de hesabê bikarhêner, reklam, şopandin û amûrên analîzê tune ne.",
        ]),
        ("Pakêtên zimên", [
            "Sepan dengan, metnan, modela kontrola bilêvkirinê, pakêta zarokan û vîdyoyên fêrkirinê ji GitHub (GitHub, Inc., Dewletên Yekbûyî yên Amerîkayê, şirketa Microsoftê) dadixe. Wek di her daxistinê de, GitHub navnîşana IP ya te werdigire. Heta ku berhevokeke tomarên dengî hîn bi tevahî li ser amûra te nîne, sepan li gorî pêwîstiyê tomarên dengî yek bi yek ji wir tîne. Wê demê GitHub dikare bibîne ka kîjan beşên pelekî tên daxistin. Sepan dema ku vedibe û piştre herî zêde carekê di saetekê de li GitHub kontrol dike ka pakêteke zimên a nûtir heye yan na. Siyaseta parastina daneyan a GitHub ji bo vê yekê derbasdar e.",
        ]),
        ("Xizmetên Apple li ser amûrê", [
            "Ji bo «Axaftina azad» û «Herf bi herf», sepan naskirina axaftinê ya iOS li ser amûrê bi kar tîne. Dema ku tu peyvên xwe lê zêde dikî, sepan wergera iOS bi kar tîne. iOS daneyên zimanî yên ji bo van karan ji Apple dadixe. Tomarên dengê te ji me re nayên şandin.",
        ]),
        ("Pêşbazî bi lîstikvanên din re", [
            "Dema ku tu beşa «Yarî» vedikî, sepan ji servera me dipirse ka çend lîstikvan serhêl in. Ji bo vê pirsê tu nasker nayê şandin. Sepan tenê dema ku tu li pêşbaziyeke giştî digerî, odeyeke bi kod bi kar tînî an xalên xwe yên pêşbaziyê jê dibî, bi naskera te ve bi serverê re têkilî datîne.",
            ("Sepan çi dişîne", "Naskereke tesadufî ku sepan bi xwe çêdike, heywana te û taybetmendiya wê ji lîsteyeke sabît, alayek (alaya herêma ku di amûra te de hatiye hilbijartin an alayek ku tu bi xwe hildibijêrî, di nav de alayeke bêalî), zimanê ku tu fêr dibî, asta te, cureyê pêşbaziyê û guhertoya sepanê. Di dema pêşbaziyê de pêşveçûna te, xeletiyên te, dema te û bertekên te jî tên şandin. Kesê ku ode vekiriye an lîstikvanê yekem ê pêşbaziyeke giştî erkên pêşbaziyê jî dişîne."),
            ("Server çi hildide", "Server tenê xalên te yên pêşbaziyê ji bo her zimanê ku tu fêr dibî û her astê bi awayekî daîmî li gorî naskera tesadufî hildide. Ev nasker bi navekî, navnîşaneke e-peyamê an hesabekî ve girêdayî nîne. Hemû daneyên din tenê di bîra serverê de dimînin heta ku ode bê girtin. Ode deh deqîqe piştî ku her kes jê derketibe tê girtin, lê di her rewşê de herî dereng piştî heşt saetan tê girtin. Heta ku girêdan berdewam e, server navnîşana IP ya te di bîra xwe de digire. Dema ku tu odeyekê vedikî, server naskera te heta saetekê di bîra xwe de digire da ku hejmara odeyên ku di saetekê de tên vekirin sînordar bike."),
            ("Yên din çi dibînin", "Ew heywana te bi navekî ji lîsteya sabît a sepanê, mînak «Pisîka jîr», alaya te, pêşveçûna te, xeletiyên te û dema te di pêşbaziyê de dibînin. Dema ku pêşbaziyeke giştî tê amadekirin, lîga te dibînin. Di odeyê de, heke guhertoya sepana te cuda be, agahiyekê li ser vê yekê dibînin. Nivîsên ku lîstikvan bi xwe dinivîsin, wêne û peyam tune ne. Ji bo bertekan nîşanên sabît û dengê boriyê hene."),
            ("Jêbirin", "Di beşa «Yarî» de tu vebijarka «Xalên pêşbaziyê jê bibe» dibînî. Bi vê vebijarkê server xalên te jê dibe."),
        ]),
        ("Guhertoya nû", [
            "Dema ku sepan vedibe û piştre herî zêde carekê di her şeş saetan de, sepan ji servera me dipirse ka guhertoyeke nûtir heye yan na. Ji xeynî navnîşana IP ya ku ji aliyê teknîkî ve pêwîst e, tu agahî li ser te nayê şandin. Navnîşana IP nayê hilanîn.",
        ]),
        ("Pirsgirêkê ragihîne", [
            "Dema ku tu di sepanê de «Pirsgirêkê ragihîne» bi kar tînî û raporê dişînî, pelekî nivîsê diçe servera me.",
            ("Di raporê de çi heye", "Nivîsa te, dîrok û dem, guhertoya sepanê, modela amûra te û guhertoya iOS, zimanên te û asta te, ka destûra bikaranîna mîkrofonê heye yan na, rewşa pakêta zimên û xizmetan, xeletiyên herî dawî, cihê hilanînê yê vala û tomara teknîkî ya saeta dawî. Dibe ku kodên odeyan û navê heywana te yê pêşbaziyan di tomara teknîkî de hebin."),
            ("Di raporê de çi tune", "Tomarên dengî, peyv û hevokên te yên xwe (di tomara teknîkî de bi awayekî tên nivîsandin ku nayên xwendin) û naskera pêşbaziyan."),
            ("Bi raporê re çi dibe", "Rapor li ser servera me tê hilanîn û tenê ji bo dîtina xeletiyê tê bikaranîn. Ew 90 rojan li wir dimîne, piştre server bixweber jê dibe. Pêşdebir 16 rêzên destpêkê yên raporê (nivîsa te, dîrok, guherto, amûr, ziman, ast, rewş, xeletiyên herî dawî, cihê hilanînê yê vala û, heke cih hebe, destpêka tomara teknîkî) wek peyamekê bi rêya xizmeta peyamşandinê Telegram werdigire. Şirketa ku Telegram bi rê ve dibe li derveyî Yekîtiya Ewropayê ye. Ji bo ku kes kanala ragihandina pirsgirêkan xirab bi kar neyne, server navnîşana IP ya raporekê nêzîkî rojekê di bîra xwe de digire."),
            ("Parvekirin wek pel", "Heke şandin bi ser nekeve, tu dikarî raporê wek pel parve bikî. Wê demê rapor tam diçe wê derê ku tu jê re dişînî."),
            ("Raporên xeletiyan ên bixweber", "Cara yekem ku sepan vedibe, sepan dipirse ka dikare raporên xeletiyan bixweber bişîne yan na. Tenê heke tu razî bibî, sepan dema ku tiştek ji naveroka ku di sepanê de hatiye bicihkirin tune be, mînak tomara dengî ya hevokekê an wêneyek, bixweber raporekê dişîne. Naveroka raporê wek ya li jor e, bêyî nivîsek ji te. Ev di «Moda zarokan» de jî derbasdar e. Tu dikarî her dem di mîhengan de vê vebijarkê biguherînî («Raporên xeletiyan bixweber bişîne»)."),
        ]),
        ("Anîna lîsteyê ji sohbeta AI", [
            "Di beşa «Peyv» de tu dikarî lîsteyeke peyvan bi sohbeteke AI bidî çêkirin («Bi AI çêke»). Sepan xizmeta sohbetê ya ku tu hildibijêrî bi daxwaza te (mijarek an peyvên te, asta te û zimanê te yê dayikê) vedike û daxwazê li panoya kopîkirinê kopî dike. Tiştê ku tu li wir tê dixe, ji aliyê wê xizmetê ve li gorî siyaseta parastina daneyan a wê xizmetê tê pêvajokirin. Ev yek tenê dema ku tu pê li wê vebijarkê bikî pêk tê.",
        ]),
        ("Servera me", [
            "Server li Spanyayê, di Yekîtiya Ewropayê de, li cem peydabînerê IONOS ye. Server tu tomara gihîştinê ya bi navnîşanên IP nagire. Xizmeta pêşbaziyan tomareke teknîkî dinivîse ku tê de navnîşanên IP û naskera pêşbaziyê tune ne. Di tomarê de koda odeyê, jimara lîstikvanî, ast, rêza di pêşbaziyê de û xal hene.",
        ]),
        ("Moda zarokan", [
            "Di «Moda zarokan» de pêşbazî, danûstandina peyaman û reklam tune ne. Ji bo vê modê sepan pakêta zarokan ji GitHub dadixe. Dêûbav bi pêlêkirina qefla li jor digihîjin beşa xwe. Li wir pêşveçûn, «Pirsgirêkê ragihîne» û, dema ku guhertoyeke nû hebe, girêdana App Store xuya dibin. Ji «Moda zarokan» sepan tiştekî ji me re naşîne, ji bilî raporên xeletiyan ên bixweber, tenê heke te destûr daye.",
        ]),
        ("Destûr", [
            "Mîkrofon ji bo tomarkirinê dema ku tu diaxivî tê bikaranîn. Naskirina axaftinê ji bo «Axaftina azad» û «Herf bi herf» tê bikaranîn.",
        ]),
        ("Kopiyên yedek ên iOS", [
            "Heke tu iCloud Backup bi kar tînî an kopiyeke yedek a amûra xwe çêdikî, Apple ji daneyên sepanê kopiyeke yedek çêdike, wek ku ji daneyên sepanên din jî çêdike. Pakêtên zimên di kopiyê de cih nagirin. Siyaseta parastina daneyan a Apple ji bo vê yekê derbasdar e.",
        ]),
        ("Jêbirin", [
            "Pêşveçûna te di fêrbûnê de, tomarên dengê te û peyvên te yên xwe li ser amûra te ne û, heke tu kopiya yedek bi kar tînî, di kopiya te ya yedek li cem Apple de jî hene. Heke tu sepanê jê bibî, ew ji amûrê tên jêbirin. Tu dikarî xalên xwe yên pêşbaziyê di beşa «Yarî» ya sepanê de jê bibî. Em rapora pirsgirêkê ya ku te şandiye li ser daxwaza te jê dibin. Dema ku tu ji me re dinivîsî, dîrok û dema raporê jî binivîse.",
        ]),
        ("Mafên te", [
            "Li gorî Rêziknameya Giştî ya Parastina Daneyan (GDPR), mafê te yê gihîştina daneyên xwe, rastkirina wan, jêbirina wan, sînordarkirina pêvajokirina wan û îtiraza li dijî pêvajokirina wan heye. Tu dikarî gilî li cem rayedareke parastina daneyan tomar bikî. Em daneyên pêşbaziyan û raporên pirsgirêkan pêvajo dikin da ku van xizmetan peyda bikin û xeletiyan rast bikin (xala 6(1)(b) û (f) ya GDPR). Em raporên xeletiyan ên bixweber tenê bi razîbûna te pêvajo dikin (benda (a)).",
        ]),
        ("Guhertin", [
            "Heke ev siyaseta parastina daneyan biguhere, guhertoya nû li vir tê weşandin. Dîroka li jor nîşan dide ka ev siyaset kengî cara dawî hatiye nûkirin.",
        ]),
        ("Têkilî", [
            "Abbas Hoseiny, Almanya. " + (f"Ji bo pirsên derbarê nepenîtiyê û sepanê de, dikarî e-peyamekê bişînî {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Navnîşana e-peyamê berî weşandinê dê li vir were zêdekirin]"),
        ]),
    ],
)

P["sq"] = dict(
    title="Politika e privatësisë",
    date="Përditësuar për herë të fundit më 2 dhjetor 2026",
    intro="Say On është një aplikacion për iPhone dhe iPad që të ndihmon të mësosh gjuhë dhe të ushtrosh shqiptimin. Kjo politikë shpjegon me fjalë të thjeshta se çfarë ndodh me të dhënat e tua. Shkurt, regjistrimet e tua dhe vlerësimi i shqiptimit mbeten në pajisjen tënde. Serveri ynë përdoret për garat me lojtarë të tjerë, për të kontrolluar nëse ka një version të ri dhe për raportet e problemeve.",
    parts=[
        ("Çfarë mbetet në pajisjen tënde", [
            "Regjistrimet e tua përpunohen dhe shqiptimi yt kontrollohet vetëm në pajisjen tënde. Asnjëra prej këtyre nuk na dërgohet kurrë. Kontrollin e kryen një model që funksionon në pajisje. Përparimi yt në mësim dhe fjalët që shton vetë ruhen në pajisjen tënde. Pjesët më poshtë shpjegojnë se kur mund të dalin të dhëna nga pajisja, si gjatë importit nga një bisedë me AI, gjatë garave ose gjatë krijimit të kopjeve rezervë nga iOS. Say On nuk kërkon llogari përdoruesi, nuk shfaq reklama dhe nuk përdor gjurmim apo mjete analitike.",
        ]),
        ("Paketat e gjuhës", [
            "Aplikacioni shkarkon nga GitHub zërat, tekstet, modelin për vlerësimin e shqiptimit, paketën për fëmijë dhe videot udhëzuese (GitHub, Inc., SHBA, një kompani e Microsoft). Si me çdo shkarkim, GitHub merr adresën tënde IP. Për sa kohë që një koleksion regjistrimesh ende nuk ndodhet plotësisht në pajisjen tënde, aplikacioni shkarkon prej andej regjistrime individuale sipas nevojës. Në këtë rast, GitHub mund të dallojë se cilat pjesë të një skedari shkarkohen. Kur hapet dhe më pas jo më shpesh se një herë në orë, aplikacioni kontrollon në GitHub nëse ka një paketë gjuhe më të re. Për këtë zbatohet politika e privatësisë e GitHub.",
        ]),
        ("Shërbimet e Apple në pajisje", [
            "Për «Fol lirshëm» dhe «Gërmëzim», aplikacioni përdor funksionin e iOS për njohjen e të folurit në vetë pajisjen. Kur shton fjalët e tua, aplikacioni përdor funksionin e përkthimit të iOS. iOS i shkarkon nga Apple të dhënat gjuhësore për këto funksione. Regjistrimet e tua nuk na dërgohen.",
        ]),
        ("Garat me lojtarë të tjerë", [
            "Kur hap skedën «Luaj», aplikacioni pyet serverin tonë se sa lojtarë janë në linjë. Për këtë nuk dërgohet asnjë identifikues. Aplikacioni lidhet me serverin duke përdorur identifikuesin tënd vetëm kur kërkon një garë publike, përdor një dhomë me kod ose fshin pikët e garës.",
            ("Çfarë dërgon aplikacioni", "Një identifikues të rastësishëm që aplikacioni e krijon vetë, kafshën tënde dhe tiparin e saj nga një listë fikse, një flamur (atë të rajonit të caktuar në pajisjen tënde ose një flamur që zgjedh vetë, përfshirë një flamur neutral), gjuhën që po mëson, nivelin tënd, llojin e garës dhe versionin e aplikacionit. Gjatë garës dërgohen edhe përparimi yt, gabimet, koha dhe reagimet e tua. Krijuesi i dhomës ose lojtari i parë i një gare publike dërgon edhe detyrat e garës."),
            ("Çfarë ruan serveri", "Serveri ruan pa afat vetëm pikët e tua të garës për secilën gjuhë që mëson dhe për secilin nivel, të lidhura me identifikuesin e rastësishëm. Ky identifikues nuk lidhet me asnjë emër, adresë emaili apo llogari. Gjithçka tjetër mbahet vetëm në memorien e serverit derisa të mbyllet dhoma. Dhoma mbyllet dhjetë minuta pasi të gjithë të jenë larguar dhe, sidoqoftë, pas tetë orësh. Serveri e mban adresën tënde IP në memorie për aq kohë sa zgjat lidhja. Kur krijon një dhomë, serveri e ruan identifikuesin tënd për jo më shumë se një orë, për të kufizuar numrin e dhomave që mund të krijosh brenda një ore."),
            ("Çfarë shohin të tjerët", "Lojtarët e tjerë shohin kafshën tënde me një emër nga lista fikse e aplikacionit, për shembull «Mace e zgjuar», flamurin tënd, përparimin, gabimet dhe kohën tënde në garë. Kur po organizohet një garë publike, shohin edhe ligën tënde. Në një dhomë shohin një njoftim nëse versioni yt i aplikacionit është i ndryshëm. Nuk ka tekste që mund t’i shkruash vetë, fotografi apo mesazhe. Për të reaguar mund të përdorësh simbole të paracaktuara dhe një bori."),
            ("Fshirja", "Te «Luaj» gjen opsionin «Fshi pikët e garës». Kur e përdor, serveri fshin pikët e tua."),
        ]),
        ("Versioni i ri", [
            "Kur hapet dhe më pas jo më shpesh se një herë në gjashtë orë, aplikacioni pyet serverin tonë nëse ka një version më të ri. Dërgohet vetëm adresa jote IP, e cila është teknikisht e nevojshme. Kjo adresë nuk ruhet.",
        ]),
        ("Raporto një problem", [
            "Kur përdor opsionin «Raporto një problem» në aplikacion dhe e dërgon raportin, serveri ynë merr një skedar teksti.",
            ("Çfarë përmban raporti", "Shënimin tënd, datën dhe orën, versionin e aplikacionit, modelin e pajisjes dhe versionin e iOS, gjuhët dhe nivelin tënd, nëse aplikacioni ka leje për të përdorur mikrofonin, gjendjen e paketës së gjuhës dhe të shërbimeve, gabimet më të fundit, hapësirën e lirë të ruajtjes dhe regjistrin teknik të orës së fundit. Regjistri mund të përmbajë kodet e dhomave dhe emrin e kafshës që përdor në gara."),
            ("Çfarë nuk përmban raporti", "Regjistrimet zanore, fjalët dhe fjalitë e tua (këto bëhen të palexueshme në regjistër) dhe identifikuesin që përdoret për garat."),
            ("Si trajtohet raporti", "Raporti ruhet në serverin tonë dhe përdoret vetëm për të gjetur gabimin. Ai qëndron atje 90 ditë, pastaj serveri e fshin automatikisht. Zhvilluesi merr 16 rreshtat e parë të raportit (shënimin tënd, datën, versionin, pajisjen, gjuhët, nivelin, gjendjen, gabimet më të fundit, hapësirën e lirë të ruajtjes dhe, nëse ka vend, fillimin e regjistrit) si mesazh nëpërmjet shërbimit të mesazheve Telegram, operatori i të cilit e ka selinë jashtë Bashkimit Evropian. Për të parandaluar keqpërdorimin e kanalit të raportimit, serveri e mban në memorie për rreth një ditë adresën IP nga e cila është dërguar raporti."),
            ("Ndaje si skedar", "Nëse dërgimi dështon, mund ta ndash raportin si skedar. Ai shkon pikërisht aty ku e dërgon."),
            ("Raportet automatike të gabimeve", "Herën e parë që e hap, aplikacioni të pyet nëse mund të dërgojë automatikisht raporte gabimesh. Vetëm nëse jep pëlqimin, aplikacioni dërgon vetë një raport të tillë kur mungon diçka nga përmbajtja e përfshirë në aplikacion, për shembull regjistrimi zanor i një fjalie ose një figurë. Raporti ka të njëjtën përmbajtje si më sipër, por pa shënimin tënd. Kjo vlen edhe në modalitetin për fëmijë. Mund ta ndryshosh këtë zgjedhje në çdo kohë te cilësimet («Dërgo raportet e gabimeve automatikisht»)."),
        ]),
        ("Importi nga një bisedë me AI", [
            "Te «Fjalët», mund t’i kërkosh një shërbimi bisede me AI të krijojë një listë fjalësh («Krijo me AI»). Aplikacioni hap shërbimin që zgjedh, ia përcjell kërkesën tënde dhe e kopjon kërkesën që të mund ta ngjitësh. Kërkesa përmban një temë ose fjalët e tua, si edhe nivelin dhe gjuhën tënde amtare. Çfarëdo që fut atje përpunohet nga ai shërbim sipas politikës së vet të privatësisë. Kjo ndodh vetëm kur prek opsionin.",
        ]),
        ("Serveri ynë", [
            "Serveri ndodhet në Bashkimin Evropian (Spanjë) dhe ofruesi është IONOS. Serveri nuk mban regjistër të qasjeve me adresa IP. Shërbimi i garave mban një regjistër teknik ku shënon kodin e dhomës, numrin e lojtarit, nivelin, vendin në renditje dhe pikët. Ky regjistër nuk përmban adresa IP apo identifikuesin e rastësishëm.",
        ]),
        ("Modaliteti për fëmijë", [
            "Në modalitetin për fëmijë nuk ka gara, biseda apo reklama. Për këtë modalitet, aplikacioni shkarkon nga GitHub paketën për fëmijë. Prindërit hyjnë në seksionin «Për prindërit» duke prekur ikonën e kyçit lart. Aty shfaqen përparimi, opsioni «Raporto një problem» dhe, kur ka një version të ri, lidhja për në App Store. Nga ky modalitet, aplikacioni na dërgon vetëm raporte automatike të gabimeve dhe vetëm nëse i ke lejuar.",
        ]),
        ("Lejet", [
            "Mikrofoni përdoret për të regjistruar kur flet. Njohja e të folurit përdoret për «Fol lirshëm» dhe «Gërmëzim».",
        ]),
        ("Kopjet rezervë të iOS", [
            "Nëse përdor iCloud Backup ose krijon një kopje rezervë të pajisjes, Apple përfshin në kopje të dhënat e Say On, njësoj si për çdo aplikacion tjetër. Paketat e gjuhës përjashtohen nga kopja rezervë. Për këtë zbatohet politika e privatësisë e Apple.",
        ]),
        ("Fshirja", [
            "Përparimi në mësim, regjistrimet dhe fjalët që ke shtuar vetë ruhen në pajisjen tënde dhe, nëse përdor kopjen rezervë të Apple, edhe në atë kopje. Nëse e çinstalon aplikacionin, këto të dhëna fshihen nga pajisja. Pikët e garës mund t’i fshish në aplikacion te «Luaj». Me kërkesën tënde, ne e fshijmë raportin e problemit që na ke dërguar. Na shkruaj duke na treguar datën dhe orën e raportit.",
        ]),
        ("Të drejtat e tua", [
            "Sipas Rregullores së Përgjithshme për Mbrojtjen e të Dhënave (GDPR), ke të drejtë të kesh qasje në të dhënat e tua, të kërkosh korrigjimin ose fshirjen e tyre, të kërkosh kufizimin e përpunimit dhe të kundërshtosh përpunimin. Mund të paraqesësh gjithashtu një ankesë pranë një autoriteti mbikëqyrës për mbrojtjen e të dhënave. I përpunojmë të dhënat e garave dhe të raporteve të problemeve për të ofruar këto funksione dhe për të korrigjuar gabimet (neni 6, paragrafi 1, shkronjat (b) dhe (f) të GDPR-së). Raportet automatike të gabimeve i përpunojmë vetëm me pëlqimin tënd (shkronja (a) e të njëjtit paragraf).",
        ]),
        ("Ndryshimet", [
            "Nëse kjo politikë ndryshon, versioni i ri publikohet këtu. Data në krye tregon se kur është përditësuar për herë të fundit.",
        ]),
        ("Kontakti", [
            "Abbas Hoseiny, Gjermani. " + (f"Për pyetje rreth privatësisë ose aplikacionit, na shkruaj në {KONTAKT_MAIL}." if KONTAKT_MAIL else "[Adresa e emailit do të shtohet para publikimit]"),
        ]),
    ],
)

P["es"] = dict(
    title="Política de privacidad",
    date="Última actualización: 2 de diciembre de 2026",
    intro="Say On es una app para iPhone y iPad con la que puedes aprender idiomas y practicar la pronunciación. Esta política explica con palabras sencillas qué ocurre con tus datos. En pocas palabras, tus grabaciones y la evaluación de tu pronunciación se quedan en tu dispositivo. Nuestro servidor se utiliza para las carreras contra otros jugadores, para comprobar si hay una versión nueva y para recibir informes de problemas.",
    parts=[
        ("Qué se queda en tu dispositivo", [
            "Tus grabaciones y la evaluación de tu pronunciación se procesan solo en tu dispositivo y nunca se nos envían. Un modelo que se ejecuta en el dispositivo realiza la evaluación. Tu progreso de aprendizaje y tus propias palabras se guardan en el dispositivo. En los apartados siguientes se explica cuándo sale del dispositivo alguno de esos datos (al importar desde un chat de IA, en las carreras o al hacer copias de seguridad con iOS). Say On no tiene cuentas de usuario, publicidad, seguimiento ni herramientas de análisis.",
        ]),
        ("Paquetes de idioma", [
            "La app descarga de GitHub (GitHub, Inc., Estados Unidos, una empresa de Microsoft) las voces, los textos, el modelo de evaluación de la pronunciación, el paquete infantil y los vídeos explicativos. Como en cualquier descarga, GitHub recibe tu dirección IP. Mientras una colección de grabaciones todavía no esté del todo en tu dispositivo, la app descarga de allí grabaciones individuales cuando hace falta. Con ello, GitHub puede saber qué partes de un archivo se descargan. Al iniciarse y, después, como máximo una vez por hora, la app comprueba en GitHub si hay un paquete de idioma más reciente. En este caso se aplica la política de privacidad de GitHub.",
        ]),
        ("Servicios de Apple en el dispositivo", [
            "Para «Habla libre» y «Deletreo», la app usa el reconocimiento de voz de iOS en el dispositivo. Cuando añades tus propias palabras, usa la traducción de iOS. iOS descarga de Apple los datos lingüísticos necesarios para estas funciones. Tus grabaciones no se nos envían.",
        ]),
        ("Carreras contra otros jugadores", [
            "Cuando abres Jugar, la app pregunta a nuestro servidor cuántos jugadores están conectados. Para esa consulta no se transmite ningún identificador. La app solo se conecta con tu identificador cuando buscas una carrera pública, usas una sala con código o eliminas tus puntos de carrera.",
            ("Qué envía la app", "Un identificador aleatorio que genera la propia app, tu animal y su rasgo, elegidos de una lista fija, una bandera (la de la región configurada en tu dispositivo o la que tú elijas, incluida una neutra), el idioma que estás aprendiendo, tu nivel, el tipo de carrera y la versión de la app. Durante la carrera también se envían tu progreso, tus errores, tu tiempo y tus reacciones. Quien crea una sala o el primer jugador de una carrera pública también envía los ejercicios de la carrera."),
            ("Qué guarda el servidor", "El servidor solo guarda de forma permanente tus puntos de carrera por idioma de aprendizaje y nivel, asociados al identificador aleatorio. Este identificador no está vinculado a un nombre, una dirección de correo electrónico ni una cuenta. El resto de los datos solo se conserva en memoria hasta que se cierra la sala, lo que ocurre diez minutos después de que todos hayan salido y, en cualquier caso, al cabo de ocho horas. El servidor conserva tu dirección IP en memoria mientras dura la conexión. Cuando creas una sala, conserva tu identificador durante un máximo de una hora para limitar el número de salas que puedes crear por hora."),
            ("Qué ven los demás", "Los demás ven tu animal con un nombre de la lista fija de la app, por ejemplo, «Gato listo», tu bandera, tu progreso, tus errores y tu tiempo en la carrera. También ven tu liga cuando se está preparando una carrera pública y, en una sala, un aviso si tu app tiene una versión distinta. No se pueden escribir textos libres ni enviar fotos o mensajes. Las reacciones consisten en símbolos predefinidos y un claxon."),
            ("Cómo eliminar los puntos", "En Jugar encontrarás «Eliminar puntos de carrera». Al usar esta opción, el servidor elimina tus puntos."),
        ]),
        ("Nueva versión", [
            "Al iniciarse y, después, como máximo una vez cada seis horas, la app pregunta a nuestro servidor si hay una versión más reciente. Solo se transmite tu dirección IP, que es necesaria para la conexión y no se almacena.",
        ]),
        ("Informar de un problema", [
            "Cuando usas «Informar de un problema» en la app y envías el informe, se envía un archivo de texto a nuestro servidor.",
            ("Qué contiene", "Tu comentario, la fecha y la hora, la versión de la app, el modelo de tu dispositivo y la versión de iOS, los idiomas y tu nivel, si has autorizado el acceso al micrófono, el estado del paquete de idioma y de los servicios, los errores más recientes, el espacio de almacenamiento libre y el registro técnico de la última hora. El registro puede contener códigos de sala y el nombre del animal que usas en las carreras."),
            ("Qué queda fuera", "Las grabaciones, tus propias palabras y frases (que aparecen ocultas en el registro para que no se puedan leer) y el identificador de las carreras."),
            ("Qué ocurre con el informe", "El informe se guarda en nuestro servidor y solo se utiliza para localizar el error. Permanece allí 90 días y, después, el servidor lo elimina automáticamente. El desarrollador recibe las primeras 16 líneas del informe (tu comentario, la fecha, la versión, el dispositivo, los idiomas, el nivel, el estado, los errores más recientes, el espacio de almacenamiento libre y, si cabe, el comienzo del registro) en un mensaje a través del servicio de mensajería Telegram, cuya empresa operadora tiene su sede fuera de la Unión Europea. Para evitar abusos en el canal de notificación de problemas, el servidor conserva en memoria, durante aproximadamente un día, la dirección IP desde la que se envía el informe."),
            ("Compartir como archivo", "Si el envío falla, puedes compartir el informe como archivo. En ese caso, el archivo se envía exactamente al destino que elijas."),
            ("Informes de error automáticos", "La primera vez que abres la app, esta te pregunta si puede enviar informes de error automáticamente. Solo si das tu consentimiento, la app envía uno de estos informes de forma automática cuando falta algún contenido integrado, como la grabación de una frase o una imagen. El informe contiene los mismos datos indicados en el apartado anterior, sin ningún comentario tuyo. Esto también se aplica en el Modo infantil. Puedes cambiar esta opción en cualquier momento en los ajustes («Enviar informes de error automáticamente»)."),
        ]),
        ("Importar desde un chat de IA", [
            "En Palabras puedes pedir a un chat de IA que cree una lista de palabras («Crear con IA»). Para ello, la app abre el servicio de chat que elijas con tu petición (un tema o tus palabras, tu nivel y tu lengua materna) y copia la petición en el portapapeles. El servicio procesa lo que introduzcas en él conforme a su propia política de privacidad. La app solo hace esto cuando pulsas la opción.",
        ]),
        ("Nuestro servidor", [
            "El servidor está en la Unión Europea, en España, y lo aloja IONOS. No guarda ningún registro de acceso con direcciones IP. El servicio de carreras genera un registro técnico con el código de sala, el número de jugador, el nivel, la posición y los puntos, sin incluir las direcciones IP ni el identificador.",
        ]),
        ("Modo infantil", [
            "En el Modo infantil no hay carreras, chats ni publicidad. Para este modo, la app descarga el paquete infantil de GitHub. Los padres pueden acceder a la sección «Para padres» pulsando el candado de la parte superior. Allí pueden ver el progreso y la opción «Informar de un problema». Si hay una versión nueva, también aparece el enlace al App Store. Desde el Modo infantil no recibimos ningún dato de la app, salvo los informes de error automáticos si has autorizado su envío.",
        ]),
        ("Permisos", [
            "La app usa el micrófono para grabar cuando hablas y el reconocimiento de voz para «Habla libre» y «Deletreo».",
        ]),
        ("Copias de seguridad de iOS", [
            "Si usas la copia de seguridad de iCloud o haces una copia de seguridad de tu dispositivo, Apple incluye los datos de Say On del mismo modo que los de cualquier otra app. Los paquetes de idioma quedan excluidos. En este caso se aplica la política de privacidad de Apple.",
        ]),
        ("Cómo eliminar tus datos", [
            "Tu progreso de aprendizaje, tus grabaciones y tus propias palabras están en tu dispositivo y, si haces copias de seguridad con Apple, también en tu copia. Si eliminas la app, estos datos se borran del dispositivo. Puedes eliminar tus puntos de carrera en Jugar. Si quieres que eliminemos un informe que enviaste mediante «Informar de un problema», escríbenos e indica la fecha y la hora del informe.",
        ]),
        ("Tus derechos", [
            "El Reglamento General de Protección de Datos te reconoce los derechos de acceso, rectificación, supresión, limitación del tratamiento y oposición. También puedes presentar una reclamación ante una autoridad de protección de datos. Tratamos los datos de las carreras y de los informes de problemas para ofrecer estas funciones y corregir errores (art. 6, apdo. 1, letras b) y f), del RGPD). Solo tratamos los informes de error automáticos con tu consentimiento (letra a) del mismo apartado).",
        ]),
        ("Cambios", [
            "Si esta política cambia, publicaremos aquí la nueva versión. La fecha que figura arriba indica cuándo se actualizó por última vez.",
        ]),
        ("Contacto", [
            "Abbas Hoseiny, Alemania. " + (f"Si tienes preguntas sobre la privacidad o la app, escríbenos a {KONTAKT_MAIL}." if KONTAKT_MAIL else "[La dirección de correo electrónico se añadirá antes de la publicación]"),
        ]),
    ],
)

P["it"] = dict(
    title="Informativa sulla privacy",
    date="Ultimo aggiornamento: 2 dicembre 2026",
    intro="Say On è un’app per iPhone e iPad con cui puoi imparare le lingue ed esercitarti nella pronuncia. Questa informativa spiega in parole semplici come vengono trattati i tuoi dati. In breve, le tue registrazioni e la valutazione della tua pronuncia restano sul tuo dispositivo. Il nostro server serve per le gare contro altri giocatori, per verificare se è disponibile una nuova versione e per ricevere le segnalazioni di problemi.",
    parts=[
        ("Cosa resta sul tuo dispositivo", [
            "Le tue registrazioni e la valutazione della tua pronuncia vengono elaborate solo sul tuo dispositivo e non ci vengono mai inviate. La valutazione è eseguita da un modello sul dispositivo. I tuoi progressi nell’apprendimento e le parole che aggiungi vengono salvati sul dispositivo. Le sezioni seguenti spiegano quando parte di questi dati viene trasferita fuori dal dispositivo (importazione da una chat con l’AI, gare, backup di iOS). Say On non prevede account utente e non usa pubblicità, sistemi di tracciamento o strumenti di analisi.",
        ]),
        ("Pacchetti lingua", [
            "L’app scarica da GitHub (GitHub, Inc., USA, una società di Microsoft) le voci, i testi, il modello per la valutazione della pronuncia, il pacchetto per bambini e i video tutorial. Come per ogni download, GitHub riceve il tuo indirizzo IP. Finché una raccolta di registrazioni non si trova ancora per intero sul tuo dispositivo, l’app scarica da lì singole registrazioni quando servono. In questo modo GitHub può riconoscere quali parti di un file vengono scaricate. All’avvio e poi al massimo una volta all’ora, l’app verifica su GitHub se è disponibile una versione più recente del pacchetto lingua. A queste operazioni si applica l’informativa sulla privacy di GitHub.",
        ]),
        ("Servizi Apple sul dispositivo", [
            "Per «Parlato libero» e «Spelling» l’app usa il riconoscimento vocale di iOS sul dispositivo. Quando aggiungi parole tue, usa la funzione di traduzione di iOS. Per queste funzioni, iOS scarica da Apple i dati linguistici. Le tue registrazioni non ci vengono inviate.",
        ]),
        ("Gare contro altri giocatori", [
            "Quando apri la scheda «Gioca», l’app chiede al nostro server quanti giocatori sono online. Per questa richiesta non viene trasmesso alcun identificativo. L’app usa il tuo identificativo per collegarsi al server solo quando cerchi una gara pubblica, usi una stanza con un codice o elimini i tuoi punti gara.",
            ("Cosa invia l’app", "Un identificativo casuale generato dall’app stessa, il tuo animale e il suo tratto distintivo da un elenco predefinito, una bandiera (quella della regione impostata sul dispositivo oppure una a tua scelta, anche neutra), la lingua che stai imparando, il tuo livello, il tipo di gara e la versione dell’app. Durante la gara vengono inviati anche i tuoi progressi, i tuoi errori, il tuo tempo e le tue reazioni. Chi ospita una stanza o il primo giocatore di una gara pubblica invia anche gli esercizi della gara."),
            ("Cosa conserva il server", "Il server conserva in modo permanente solo i tuoi punti gara, suddivisi per lingua di apprendimento e livello e associati all’identificativo casuale. L’identificativo non è associato a un nome, a un indirizzo email o a un account. Tutto il resto resta solo in memoria fino alla chiusura della stanza, che avviene dieci minuti dopo che tutti sono usciti e comunque dopo otto ore. Il server tiene in memoria il tuo indirizzo IP per la durata della connessione. Quando crei una stanza, conserva il tuo identificativo per un massimo di un’ora per limitare il numero di stanze che puoi creare in un’ora."),
            ("Cosa vedono gli altri", "Gli altri giocatori vedono il tuo animale con un nome tratto dall’elenco predefinito dell’app, per esempio «Gatto furbo», la tua bandiera, i tuoi progressi, i tuoi errori e il tuo tempo in gara. Vedono anche la tua lega durante la preparazione di una gara pubblica e, in una stanza, un avviso se usi una versione diversa dell’app. Non ci sono testi liberi, foto o messaggi. Come reazioni ci sono simboli predefiniti e un clacson."),
            ("Eliminazione dei punti", "Nella scheda «Gioca» trovi «Elimina punti gara». Con questo comando il server elimina i tuoi punti."),
        ]),
        ("Nuova versione", [
            "All’avvio e poi al massimo una volta ogni sei ore, l’app chiede al nostro server se è disponibile una versione più recente. L’unico dato che ti riguarda trasmesso al server è l’indirizzo IP, necessario per motivi tecnici. L’indirizzo IP non viene conservato.",
        ]),
        ("Segnala un problema", [
            "Quando usi «Segnala un problema» nell’app e invii la segnalazione, al nostro server arriva un file di testo.",
            ("Cosa contiene", "La tua nota, la data e l’ora, la versione dell’app, il modello del dispositivo e la versione di iOS, le lingue e il tuo livello, se hai autorizzato l’uso del microfono, lo stato del pacchetto lingua e dei servizi, gli ultimi errori, lo spazio di archiviazione libero e il registro tecnico dell’ultima ora. Il registro può contenere i codici delle stanze e il nome del tuo animale nelle gare."),
            ("Cosa non contiene", "Le registrazioni, le parole e le frasi che hai aggiunto (che vengono rese illeggibili nel registro) e l’identificativo usato per le gare."),
            ("Come viene trattata", "La segnalazione viene conservata sul nostro server e serve solo a individuare l’errore. Resta lì per 90 giorni, poi il server la elimina automaticamente. Lo sviluppatore riceve le prime 16 righe della segnalazione (la tua nota, la data, la versione, il dispositivo, le lingue, il livello, lo stato, gli ultimi errori, lo spazio di archiviazione libero e, se c’è spazio, l’inizio del registro) in un messaggio tramite Telegram, un servizio di messaggistica il cui gestore ha sede fuori dall’Unione europea. Per prevenire abusi del canale di segnalazione, il server tiene in memoria per circa un giorno l’indirizzo IP da cui proviene la segnalazione."),
            ("Condivisione come file", "Se l’invio non riesce, puoi condividere la segnalazione come file. Il file viene inviato solo alla destinazione che scegli."),
            ("Segnalazioni automatiche di errore", "Al primo avvio, l’app ti chiede se può inviare automaticamente le segnalazioni di errore. Solo se acconsenti, l’app invia da sola una segnalazione quando manca un contenuto integrato, per esempio la registrazione di una frase o un’immagine. La segnalazione contiene gli stessi dati indicati sopra, senza una tua nota. Questo vale anche in «Modalità bambini». Puoi modificare la scelta in qualsiasi momento nelle impostazioni («Invia automaticamente le segnalazioni di errore»)."),
        ]),
        ("Importazione da una chat con l’AI", [
            "Nella scheda «Parole» puoi far creare un elenco di parole da una chat con l’AI («Crea con l’AI»). Per farlo, l’app apre il servizio di chat che hai scelto con la tua richiesta (un argomento o le tue parole, il livello e la tua lingua madre) e copia la richiesta negli appunti. Il servizio elabora ciò che inserisci nella chat secondo la propria informativa sulla privacy. L’operazione si avvia solo quando tocchi il comando.",
        ]),
        ("Il nostro server", [
            "Il server si trova nell’Unione europea (Spagna) ed è ospitato dal fornitore IONOS. Il server non tiene un registro degli accessi che riporti gli indirizzi IP. Il servizio per le gare scrive un registro tecnico che riporta il codice della stanza, il numero del giocatore, il livello, la posizione in classifica e i punti, senza indirizzi IP né identificativo.",
        ]),
        ("Modalità bambini", [
            "In «Modalità bambini» non ci sono gare, chat o pubblicità. Per questa modalità l’app scarica da GitHub il pacchetto per bambini. I genitori accedono alla loro area toccando il lucchetto in alto. Nell’area sono visibili i progressi, «Segnala un problema» e, se è disponibile una nuova versione, il link all’App Store. Dalla «Modalità bambini» l’app non ci invia nulla, salvo le segnalazioni automatiche di errore, se le hai autorizzate.",
        ]),
        ("Autorizzazioni", [
            "L’app usa il microfono per registrare quando parli e il riconoscimento vocale per «Parlato libero» e «Spelling».",
        ]),
        ("Backup di iOS", [
            "Se usi Backup iCloud o esegui il backup del dispositivo, Apple include nel backup i dati di Say On come quelli di qualsiasi altra app. I pacchetti lingua sono esclusi. Al backup si applica l’informativa sulla privacy di Apple.",
        ]),
        ("Eliminazione dei dati", [
            "I progressi nell’apprendimento, le registrazioni e le parole che hai aggiunto si trovano sul dispositivo e anche nel backup Apple, se lo usi. Se rimuovi l’app, questi dati vengono eliminati dal dispositivo. Puoi eliminare i punti gara nell’app, nella scheda «Gioca». Se ci chiedi di eliminare una segnalazione che hai inviato, la eliminiamo. Scrivici indicando la data e l’ora della segnalazione.",
        ]),
        ("I tuoi diritti", [
            "Ai sensi del regolamento generale sulla protezione dei dati (GDPR), hai il diritto di accedere ai tuoi dati, di chiederne la rettifica, la cancellazione o la limitazione del trattamento e di opporti al trattamento. Puoi inoltre proporre reclamo a un’autorità di controllo per la protezione dei dati. Trattiamo i dati relativi alle gare e alle segnalazioni di problemi per fornire queste funzioni e correggere gli errori (articolo 6, paragrafo 1, lettere b e f, del GDPR). Trattiamo le segnalazioni automatiche di errore solo con il tuo consenso (articolo 6, paragrafo 1, lettera a, del GDPR).",
        ]),
        ("Modifiche", [
            "Se questa informativa cambia, la nuova versione viene pubblicata qui. La data in alto indica quando è stata aggiornata.",
        ]),
        ("Contatti", [
            "Abbas Hoseiny, Germania. " + (f"Per domande sulla privacy o sull’app, scrivici a {KONTAKT_MAIL}." if KONTAKT_MAIL else "[L’indirizzo email sarà aggiunto prima della pubblicazione]"),
        ]),
    ],
)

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
        data = ""
        if target == "privacy":
            home, privacy, support = L[c]["nav"]
            data = (f' data-lang="{c}" data-href="{url_of(p)}" data-home="{e(home)}"'
                    f' data-privacy="{e(privacy)}" data-support="{e(support)}" data-title="{e(P[c]["title"])}"')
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
function show(l){{if(!document.querySelector('section[lang="'+l+'"]'))l='en';secs.forEach(function(s){{s.classList.toggle('on',s.getAttribute('lang')===l)}});links.forEach(function(a){{a.classList.toggle('on',a.dataset.lang===l)}});document.documentElement.lang=l;document.documentElement.dir=({rtl})?'rtl':'ltr';
var active=document.querySelector('.langs a.on').dataset,nav=document.querySelectorAll('nav a'),home=document.querySelector('footer a');
nav[0].textContent=home.textContent=active.home;nav[0].href=home.href=active.href;
nav[1].textContent=active.privacy;nav[1].hash=l;nav[2].textContent=active.support;
document.querySelector('.hero p').textContent=active.title;document.title='Say On – '+active.title;}}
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
