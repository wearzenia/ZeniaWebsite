#!/usr/bin/env python3
"""
Builds the collection pages (English + Hindi) from the data below.

    python3 tools/build-collections.py

Edit the text, prices, fabrics or photo lists here, run the script, and commit
the regenerated *.html files. New pages must also be listed in vite.config.js
(the script prints the entries) and sitemap.xml (the script rewrites it).
"""
import html
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://wearzenia.com/"
WA = "917718912170"
TODAY = date.today().isoformat()


def photos(folder, stem, n=3):
    return [f"Assets/{folder}/{stem}{i}.webp" for i in range(1, n + 1)]


FROM_799 = {
    "en": "From ₹799 — most designs up to about ₹2,000",
    "hi": "₹799 से — ज़्यादातर डिज़ाइन लगभग ₹2,000 तक",
}

COLLECTIONS = [
    {
        "slug": "nighties",
        "photos": photos("nighties", "nighty"),
        "en": {
            "name": "Nighties",
            "one": "nighty",
            "h1": "Zenia Nighties for Women",
            "title": "Nighties for Women — Rayon, Cotton, Satin & More | Zenia®",
            "desc": "Zenia nighties for women in rayon, cotton, satin, modal, alpine and more — soft, breathable and made for Indian weather. From ₹799 at stores across India.",
            "intro": "Zenia nighties are made for the way women in India really sleep and live at home: soft fabrics that breathe in the heat, easy fits that don't pull or cling, and prints that range from simple everyday florals to festive designs. Wear one to bed, through a slow morning, or while you get the house going.",
            "fabrics": ["Rayon", "100% Cotton", "Modal", "Alpine", "Linen Rayon", "Satin", "Rayon Satin", "Korean Silk"],
            "price": FROM_799["en"],
            "ideal": "Everyday sleepwear, hot summer nights, all-day comfort at home, gifting",
            "faq": [
                ("Which nighty fabric is best for summer?",
                 "Cotton, rayon, modal and linen rayon are light and breathable — good choices for hot and humid weather. Satin, rayon satin and Korean silk feel smooth and look a little dressier."),
            ],
        },
        "hi": {
            "name": "नाइटीज़",
            "one": "नाइटी",
            "h1": "महिलाओं के लिए Zenia नाइटीज़",
            "title": "महिलाओं के लिए नाइटी — रेयॉन, कॉटन, सैटिन और भी | Zenia®",
            "desc": "रेयॉन, कॉटन, सैटिन, मोडल, अल्पाइन और भी फैब्रिक में Zenia नाइटीज़ — मुलायम, हवादार और भारतीय मौसम के लिए बनी। पूरे भारत की दुकानों पर ₹799 से।",
            "intro": "Zenia नाइटीज़ भारतीय महिलाओं की रोज़ की ज़िंदगी को ध्यान में रखकर बनाई गई हैं — गर्मी में भी हवादार मुलायम फैब्रिक, ऐसा आरामदायक फिट जो न खिंचे न चिपके, और रोज़ के फूलों वाले प्रिंट से लेकर त्योहार वाले डिज़ाइन तक। सोने के लिए, आराम भरी सुबह के लिए, या घर के कामकाज के लिए — हर समय के लिए।",
            "fabrics": ["रेयॉन", "100% कॉटन", "मोडल", "अल्पाइन", "लिनन रेयॉन", "सैटिन", "रेयॉन सैटिन", "कोरियन सिल्क"],
            "price": FROM_799["hi"],
            "ideal": "रोज़ सोने के लिए, गर्मी की रातें, घर पर पूरे दिन का आराम, उपहार",
            "faq": [
                ("गर्मी के लिए कौन-सा नाइटी फैब्रिक सबसे अच्छा है?",
                 "कॉटन, रेयॉन, मोडल और लिनन रेयॉन हल्के और हवादार होते हैं — गर्म और उमस भरे मौसम के लिए अच्छे। सैटिन, रेयॉन सैटिन और कोरियन सिल्क चिकने लगते हैं और थोड़े ज़्यादा सुंदर दिखते हैं।"),
            ],
        },
    },
    {
        "slug": "kaftans",
        "photos": photos("kaftans", "kaftan"),
        "en": {
            "name": "Kaftans",
            "one": "kaftan",
            "h1": "Zenia Kaftans for Women",
            "title": "Kaftans for Women — Satin & Rayon Loungewear | Zenia®",
            "desc": "Flowing Zenia kaftans for women in satin, rayon and rayon satin — for lounging at home, travel and relaxed outings. From ₹1,299 at stores across India.",
            "intro": "A Zenia kaftan is the easiest thing in your wardrobe to put on and the hardest to take off. Loose, flowing and full-length, it keeps you cool at home and looks put-together enough to answer the door, host guests or step out for a quick errand.",
            "fabrics": ["Satin", "Rayon", "Rayon Satin"],
            "price": "From ₹1,299 — most designs up to about ₹2,000",
            "ideal": "Lounging at home, hosting guests, travel, relaxed outings, gifting",
            "faq": [
                ("Can I wear a kaftan outside the house?",
                 "Yes. Many women wear Zenia kaftans for travel, get-togethers and relaxed outings as well as at home. For a shorter, breezier style, see our short kaftans."),
            ],
        },
        "hi": {
            "name": "काफ्तान",
            "one": "काफ्तान",
            "h1": "महिलाओं के लिए Zenia काफ्तान",
            "title": "महिलाओं के लिए काफ्तान — सैटिन और रेयॉन | Zenia®",
            "desc": "सैटिन, रेयॉन और रेयॉन सैटिन में Zenia के खुले, बहते काफ्तान — घर पर आराम, यात्रा और घूमने के लिए। पूरे भारत की दुकानों पर ₹1,299 से।",
            "intro": "Zenia काफ्तान पहनने में सबसे आसान है और उतारने का मन नहीं करता। ढीला, बहता हुआ और पूरी लंबाई वाला — घर पर ठंडक देता है और इतना सुंदर दिखता है कि मेहमानों का स्वागत करें या थोड़ी देर के लिए बाहर भी जा सकें।",
            "fabrics": ["सैटिन", "रेयॉन", "रेयॉन सैटिन"],
            "price": "₹1,299 से — ज़्यादातर डिज़ाइन लगभग ₹2,000 तक",
            "ideal": "घर पर आराम, मेहमानों की मेज़बानी, यात्रा, घूमना-फिरना, उपहार",
            "faq": [
                ("क्या काफ्तान घर के बाहर पहन सकते हैं?",
                 "हाँ। कई महिलाएँ Zenia काफ्तान घर के साथ-साथ यात्रा, मिलने-जुलने और घूमने के लिए भी पहनती हैं। छोटे और हवादार स्टाइल के लिए हमारे शॉर्ट काफ्तान देखें।"),
            ],
        },
    },
    {
        "slug": "short-kaftans",
        "photos": photos("shortkaftan", "shortkaftan"),
        "en": {
            "name": "Short Kaftans",
            "one": "short kaftan",
            "h1": "Zenia Short Kaftans for Women",
            "title": "Short Kaftans for Women — Rayon Loungewear | Zenia®",
            "desc": "Zenia short kaftans: the easy drape of a kaftan in a shorter, breezier length. Soft rayon loungewear for warm days, from ₹799 at stores across India.",
            "intro": "Short kaftans give you everything you love about a kaftan — the easy, loose drape and pretty prints — in a shorter length that is breezier on hot days and easier to move around in. Pair one with pants or leggings, or wear it on its own at home.",
            "fabrics": ["Rayon"],
            "price": FROM_799["en"],
            "ideal": "Warm days, lounging at home, quick outings, travel",
            "faq": [
                ("What is the difference between a kaftan and a short kaftan?",
                 "Both have the same loose, flowing cut. A kaftan is full-length; a short kaftan ends higher, so it is cooler and easy to pair with pants or leggings."),
            ],
        },
        "hi": {
            "name": "शॉर्ट काफ्तान",
            "one": "शॉर्ट काफ्तान",
            "h1": "महिलाओं के लिए Zenia शॉर्ट काफ्तान",
            "title": "महिलाओं के लिए शॉर्ट काफ्तान — रेयॉन | Zenia®",
            "desc": "Zenia शॉर्ट काफ्तान: काफ्तान जैसा आसान, ढीला फिट, छोटी और हवादार लंबाई में। गर्म दिनों के लिए मुलायम रेयॉन, पूरे भारत की दुकानों पर ₹799 से।",
            "intro": "शॉर्ट काफ्तान में काफ्तान की हर पसंदीदा बात है — ढीला, आरामदायक फिट और सुंदर प्रिंट — बस लंबाई छोटी, जिससे गर्मी में ज़्यादा हवादार और चलने-फिरने में आसान। इसे पैंट या लेगिंग्स के साथ पहनें, या घर पर अकेले।",
            "fabrics": ["रेयॉन"],
            "price": FROM_799["hi"],
            "ideal": "गर्म दिन, घर पर आराम, थोड़ी देर बाहर जाना, यात्रा",
            "faq": [
                ("काफ्तान और शॉर्ट काफ्तान में क्या फ़र्क है?",
                 "दोनों का कट एक जैसा ढीला और बहता हुआ है। काफ्तान पूरी लंबाई का होता है; शॉर्ट काफ्तान छोटा होता है, इसलिए ज़्यादा हवादार है और पैंट या लेगिंग्स के साथ आसानी से पहना जा सकता है।"),
            ],
        },
    },
    {
        "slug": "coord-sets",
        "photos": photos("coords", "coordset") + [f"Assets/coords/catalogue/coord-catalogue-{i:02d}.webp" for i in range(1, 11)],
        "en": {
            "name": "Co-ord Sets",
            "one": "co-ord set",
            "h1": "Zenia Co-ord Sets for Women",
            "title": "Co-ord Sets for Women — Cotton & Rayon Loungewear | Zenia®",
            "desc": "Zenia co-ord sets for women: matching two-piece sets in cotton and rayon for sleep, lounging and easy daywear. From ₹799 at stores across India.",
            "intro": "Zenia co-ord sets are matching two-piece sets — a top with pants — that work as nightwear, loungewear and easy daywear. Wear them together for a polished look, or mix the pieces with what you already own.",
            "fabrics": ["Rayon", "100% Cotton"],
            "price": FROM_799["en"],
            "ideal": "Sleep, work-from-home days, lounging, travel, college and casual wear",
            "faq": [
                ("Can I wear a co-ord set outside?",
                 "Yes. Zenia co-ord sets are designed to look neat enough for errands, travel and casual outings, and comfortable enough to sleep in."),
            ],
        },
        "hi": {
            "name": "को-ऑर्ड सेट्स",
            "one": "को-ऑर्ड सेट",
            "h1": "महिलाओं के लिए Zenia को-ऑर्ड सेट्स",
            "title": "महिलाओं के लिए को-ऑर्ड सेट — कॉटन और रेयॉन | Zenia®",
            "desc": "Zenia को-ऑर्ड सेट्स: कॉटन और रेयॉन में मैचिंग टू-पीस सेट — सोने, आराम और रोज़ पहनने के लिए। पूरे भारत की दुकानों पर ₹799 से।",
            "intro": "Zenia को-ऑर्ड सेट मैचिंग टू-पीस सेट हैं — टॉप और पैंट — जो नाइटवियर, लाउंजवियर और रोज़ के कपड़ों, तीनों का काम करते हैं। साथ पहनें तो सलीकेदार लुक, या अपने दूसरे कपड़ों के साथ मिलाकर पहनें।",
            "fabrics": ["रेयॉन", "100% कॉटन"],
            "price": FROM_799["hi"],
            "ideal": "सोने के लिए, घर से काम, आराम, यात्रा, कॉलेज और कैज़ुअल पहनावा",
            "faq": [
                ("क्या को-ऑर्ड सेट बाहर पहन सकते हैं?",
                 "हाँ। Zenia को-ऑर्ड सेट इतने सलीकेदार हैं कि बाज़ार, यात्रा और घूमने जा सकें, और इतने आरामदायक कि इनमें सो भी सकें।"),
            ],
        },
    },
    {
        "slug": "night-suits",
        "photos": photos("nightsuits", "nightsuit"),
        "en": {
            "name": "Night Suits",
            "one": "night suit",
            "h1": "Zenia Night Suits for Women",
            "title": "Night Suits for Women — Satin Pyjama Sets | Zenia®",
            "desc": "Zenia night suits for women: smooth satin pyjama sets with tailored fits and elegant prints, made for restful sleep. From ₹1,199 at stores across India.",
            "intro": "Zenia night suits are full pyjama sets made for deep, comfortable sleep: a button-down shirt and pyjamas in smooth fabric, with tailored fits and prints that make bedtime something to look forward to.",
            "fabrics": ["Satin"],
            "price": "From ₹1,199 — most designs up to about ₹2,000",
            "ideal": "Restful sleep, weekends at home, honeymoon and trousseau, gifting",
            "faq": [
                ("Are satin night suits comfortable in summer?",
                 "Satin feels cool and smooth against the skin, and the relaxed Zenia fit lets air move. For the hottest nights, our cotton and rayon nighties and co-ord sets are also good choices."),
            ],
        },
        "hi": {
            "name": "नाइट सूट्स",
            "one": "नाइट सूट",
            "h1": "महिलाओं के लिए Zenia नाइट सूट्स",
            "title": "महिलाओं के लिए नाइट सूट — सैटिन पायजामा सेट | Zenia®",
            "desc": "Zenia नाइट सूट्स: बढ़िया फिट और सुंदर प्रिंट वाले चिकने सैटिन पायजामा सेट, सुकून भरी नींद के लिए। पूरे भारत की दुकानों पर ₹1,199 से।",
            "intro": "Zenia नाइट सूट पूरे पायजामा सेट हैं, गहरी और आरामदायक नींद के लिए बने — चिकने फैब्रिक में बटन वाली शर्ट और पायजामा, बढ़िया फिट और ऐसे प्रिंट कि सोने के समय का इंतज़ार रहे।",
            "fabrics": ["सैटिन"],
            "price": "₹1,199 से — ज़्यादातर डिज़ाइन लगभग ₹2,000 तक",
            "ideal": "सुकून भरी नींद, घर पर छुट्टी के दिन, हनीमून और ट्रूसो, उपहार",
            "faq": [
                ("क्या सैटिन नाइट सूट गर्मी में आरामदायक है?",
                 "सैटिन त्वचा पर ठंडा और चिकना लगता है, और Zenia का ढीला फिट हवा आने देता है। सबसे गर्म रातों के लिए हमारी कॉटन और रेयॉन नाइटीज़ और को-ऑर्ड सेट भी अच्छे विकल्प हैं।"),
            ],
        },
    },
    {
        "slug": "midi-dresses",
        "photos": photos("midi", "midi"),
        "en": {
            "name": "Midi Dresses",
            "one": "midi dress",
            "h1": "Zenia Midi Dresses for Women",
            "title": "Midi Dresses for Women — Rayon Lounge Dresses | Zenia®",
            "desc": "Zenia midi dresses: mid-length rayon dresses comfortable enough to relax in and neat enough to wear all day. From ₹799 at stores across India.",
            "intro": "Zenia midi dresses sit between a nighty and a day dress — a mid-length style comfortable enough to relax in and neat enough to wear all day, from a slow morning at home to an easy evening in.",
            "fabrics": ["Rayon"],
            "price": FROM_799["en"],
            "ideal": "All-day wear at home, casual outings, summer, travel",
            "faq": [
                ("Is a midi dress nightwear or daywear?",
                 "Both. The mid-length cut and soft rayon make it comfortable to sleep in, and it looks neat enough to wear through the day and step out in."),
            ],
        },
        "hi": {
            "name": "मिडी ड्रेस",
            "one": "मिडी ड्रेस",
            "h1": "महिलाओं के लिए Zenia मिडी ड्रेस",
            "title": "महिलाओं के लिए मिडी ड्रेस — रेयॉन | Zenia®",
            "desc": "Zenia मिडी ड्रेस: मध्यम लंबाई की रेयॉन ड्रेस, आराम के लिए भी और पूरे दिन पहनने के लिए भी। पूरे भारत की दुकानों पर ₹799 से।",
            "intro": "Zenia मिडी ड्रेस नाइटी और दिन की ड्रेस के बीच की चीज़ है — मध्यम लंबाई, आराम करने लायक आरामदायक और पूरे दिन पहनने लायक सलीकेदार, सुबह की फुर्सत से लेकर शाम तक।",
            "fabrics": ["रेयॉन"],
            "price": FROM_799["hi"],
            "ideal": "घर पर पूरे दिन, कैज़ुअल आउटिंग, गर्मी, यात्रा",
            "faq": [
                ("मिडी ड्रेस नाइटवियर है या दिन में पहनने वाली ड्रेस?",
                 "दोनों। मध्यम लंबाई और मुलायम रेयॉन से इसमें सोना आरामदायक है, और यह इतनी सलीकेदार है कि दिन भर पहनें और बाहर भी जा सकें।"),
            ],
        },
    },
    {
        "slug": "feeding-nighties",
        "photos": photos("feedingnighty", "feedingnighty"),
        "en": {
            "name": "Feeding Nighties",
            "one": "feeding nighty",
            "h1": "Zenia Feeding Nighties for New Mothers",
            "title": "Feeding Nighties for Nursing Mothers | Zenia®",
            "desc": "Zenia feeding nighties for nursing mothers: easy feeding access, soft alpine fabric and a relaxed fit. A thoughtful baby-shower gift. From ₹799 across India.",
            "intro": "Zenia feeding nighties are designed for nursing mothers, with easy feeding access, soft fabric against the skin and a relaxed fit for the months after delivery — comfort for both mother and baby, day and night.",
            "fabrics": ["Alpine"],
            "price": FROM_799["en"],
            "ideal": "New and nursing mothers, the hospital bag, baby-shower and godh bharai gifts",
            "faq": [
                ("Is a feeding nighty a good gift?",
                 "Yes — it is a practical, thoughtful gift for a baby shower, godh bharai or a new mother. For gifting in bulk, message us on WhatsApp."),
            ],
        },
        "hi": {
            "name": "फीडिंग नाइटी",
            "one": "फीडिंग नाइटी",
            "h1": "नई माताओं के लिए Zenia फीडिंग नाइटी",
            "title": "स्तनपान कराने वाली माताओं के लिए फीडिंग नाइटी | Zenia®",
            "desc": "Zenia फीडिंग नाइटी: आसान फीडिंग, मुलायम अल्पाइन फैब्रिक और आरामदायक फिट। गोद भराई के लिए बढ़िया उपहार। पूरे भारत में ₹799 से।",
            "intro": "Zenia फीडिंग नाइटी स्तनपान कराने वाली माताओं के लिए बनाई गई है — आसान फीडिंग, त्वचा पर मुलायम फैब्रिक और डिलीवरी के बाद के महीनों के लिए आरामदायक फिट। माँ और बच्चे, दोनों के लिए दिन-रात का आराम।",
            "fabrics": ["अल्पाइन"],
            "price": FROM_799["hi"],
            "ideal": "नई और स्तनपान कराने वाली माताएँ, हॉस्पिटल बैग, गोद भराई और बेबी शावर के उपहार",
            "faq": [
                ("क्या फीडिंग नाइटी अच्छा उपहार है?",
                 "हाँ — गोद भराई, बेबी शावर या नई माँ के लिए यह काम का और सोच-समझकर दिया गया उपहार है। बड़ी संख्या में उपहार के लिए WhatsApp पर संदेश भेजें।"),
            ],
        },
    },
    {
        "slug": "fancy-nightwear",
        "photos": photos("fancy", "fancy"),
        "en": {
            "name": "Fancy Nightwear",
            "one": "fancy nightwear",
            "h1": "Zenia Fancy Nightwear for Women",
            "title": "Fancy Nightwear for Women — Bridal & Trousseau | Zenia®",
            "desc": "Zenia fancy nightwear: elegant satin and rayon designs with delicate details for trousseau, honeymoon, anniversaries and gifting. From ₹799 across India.",
            "intro": "Zenia fancy nightwear is for the moments that feel a little special — delicate details, rich fabrics and elegant finishes for a bridal trousseau, a honeymoon, an anniversary, a festival, or simply treating yourself.",
            "fabrics": ["Satin", "Rayon", "Rayon Satin"],
            "price": FROM_799["en"],
            "ideal": "Bridal trousseau, honeymoon, anniversaries, festivals, gifting",
            "faq": [
                ("Is Zenia fancy nightwear good for a bridal trousseau?",
                 "Yes. Many families choose Zenia fancy nightwear and night suits for the trousseau. For wedding gifting in larger quantities, message us on WhatsApp."),
            ],
        },
        "hi": {
            "name": "फैंसी नाइटवियर",
            "one": "फैंसी नाइटवियर",
            "h1": "महिलाओं के लिए Zenia फैंसी नाइटवियर",
            "title": "महिलाओं के लिए फैंसी नाइटवियर — ब्राइडल और ट्रूसो | Zenia®",
            "desc": "Zenia फैंसी नाइटवियर: ट्रूसो, हनीमून, सालगिरह और उपहार के लिए बारीक डिटेल वाले सुंदर सैटिन और रेयॉन डिज़ाइन। पूरे भारत में ₹799 से।",
            "intro": "Zenia फैंसी नाइटवियर उन पलों के लिए है जो थोड़े ख़ास हैं — बारीक डिटेल, शानदार फैब्रिक और सुंदर फ़िनिश, दुल्हन के ट्रूसो, हनीमून, सालगिरह, त्योहार, या बस ख़ुद को ख़ुश करने के लिए।",
            "fabrics": ["सैटिन", "रेयॉन", "रेयॉन सैटिन"],
            "price": FROM_799["hi"],
            "ideal": "दुल्हन का ट्रूसो, हनीमून, सालगिरह, त्योहार, उपहार",
            "faq": [
                ("क्या Zenia फैंसी नाइटवियर ट्रूसो के लिए अच्छा है?",
                 "हाँ। कई परिवार ट्रूसो के लिए Zenia फैंसी नाइटवियर और नाइट सूट चुनते हैं। शादी के लिए बड़ी संख्या में उपहार के लिए WhatsApp पर संदेश भेजें।"),
            ],
        },
    },
]

UI = {
    "en": {
        "lang": "en", "hreflang": "en-IN", "suffix": "",
        "home": "./", "contact": "contact.html", "about": "about-zenia.html",
        "nav_collections": "Collections", "nav_about": "About Zenia", "nav_contact": "Contact",
        "switch": "हिंदी", "switch_label": "Read this page in Hindi",
        "crumb_home": "Home", "crumb_collections": "Collections",
        "label": "Zenia collection",
        "price_label": "Typical price (MRP)",
        "fabrics_label": "Fabrics include",
        "sizes_label": "Sizes", "sizes": "Inclusive size range — ask at your store or on WhatsApp",
        "ideal_label": "Great for",
        "new_label": "New designs", "new": "Added regularly — follow <a href=\"https://www.instagram.com/wearzenia\" target=\"_blank\" rel=\"noopener\">@wearzenia</a> to see them first",
        "wa_cta": "Ask about {one} on WhatsApp",
        "wa_text": "Hi Zenia, I'd like to know more about your {one}.",
        "store_cta": "Find a store near me",
        "store_text": "Hi Zenia, which store near me has your {one}? My city is: ",
        "gallery": "A few {name} designs",
        "gallery_note": "Designs change often — your nearest store may have new prints and colours.",
        "alt": "Zenia {one} for women — design {n}",
        "how_title": "How to buy Zenia {name}",
        "how": [
            ("Visit your nearest store", "Zenia is sold at 700+ women's clothing, ethnic wear and nightwear stores across India."),
            ("Ask for “Zenia” by name", "Tell the shopkeeper you want Zenia {name}. If they don't have your design, they can order it."),
            ("Can't find it? WhatsApp us", "Send us your city and we'll tell you where to find Zenia near you."),
        ],
        "details": "Details",
        "faq_title": "Questions about Zenia {name}",
        "faq_where_q": "Where can I buy Zenia {name}?",
        "faq_where_a": "Zenia is sold at 700+ women's clothing, ethnic wear and nightwear stores across India. Ask for Zenia by name at your nearest store. If you can't find it, message us on WhatsApp with your city and we'll help.",
        "faq_store_q": "I own a store. Can I stock Zenia {name}?",
        "faq_store_a": "Yes — store owners and distributors in India and abroad are welcome. Fill in the <a href=\"{contact}#contactForm\">enquiry form</a> or message us on WhatsApp.",
        "faq_bulk_q": "Do you take bulk or gifting orders?",
        "faq_bulk_a": "Yes — bulk orders, corporate gifting, wedding gifting and export enquiries are all welcome. Message us on WhatsApp or use the <a href=\"{contact}#contactForm\">enquiry form</a>.",
        "biz_title": "Own a store, or buying in bulk?",
        "biz_text": "Stock Zenia {name} in your store, or ask about bulk, gifting and export orders.",
        "biz_cta": "Send a business enquiry",
        "more": "More from Zenia",
        "footer_rights": "All rights reserved.",
        "privacy": "Privacy Policy", "terms": "Terms of Use",
    },
    "hi": {
        "lang": "hi", "hreflang": "hi-IN", "suffix": "-hi",
        "home": "index-hi.html", "contact": "contact-hi.html", "about": "about-zenia.html",
        "nav_collections": "संग्रह", "nav_about": "Zenia के बारे में", "nav_contact": "संपर्क",
        "switch": "English", "switch_label": "Read this page in English",
        "crumb_home": "होम", "crumb_collections": "संग्रह",
        "label": "Zenia संग्रह",
        "price_label": "आम कीमत (MRP)",
        "fabrics_label": "फैब्रिक",
        "sizes_label": "साइज़", "sizes": "सभी के लिए साइज़ — अपनी दुकान पर या WhatsApp पर पूछें",
        "ideal_label": "किसके लिए बढ़िया",
        "new_label": "नए डिज़ाइन", "new": "लगातार आते रहते हैं — सबसे पहले देखने के लिए <a href=\"https://www.instagram.com/wearzenia\" target=\"_blank\" rel=\"noopener\">@wearzenia</a> फ़ॉलो करें",
        "wa_cta": "{one} के बारे में WhatsApp पर पूछें",
        "wa_text": "नमस्ते Zenia, मुझे आपकी {one} के बारे में जानना है।",
        "store_cta": "मेरे पास की दुकान बताएँ",
        "store_text": "नमस्ते Zenia, मेरे पास किस दुकान पर आपकी {one} मिलेगी? मेरा शहर: ",
        "gallery": "कुछ {name} डिज़ाइन",
        "gallery_note": "डिज़ाइन अक्सर बदलते हैं — आपकी नज़दीकी दुकान पर नए प्रिंट और रंग हो सकते हैं।",
        "alt": "महिलाओं के लिए Zenia {one} — डिज़ाइन {n}",
        "how_title": "Zenia {name} कैसे खरीदें",
        "how": [
            ("अपनी नज़दीकी दुकान पर जाएँ", "Zenia पूरे भारत में 700+ महिलाओं के कपड़ों, एथनिक वियर और नाइटवियर की दुकानों पर मिलता है।"),
            ("नाम लेकर “Zenia” माँगें", "दुकानदार को बताएँ कि आपको Zenia {name} चाहिए। अगर आपका डिज़ाइन न हो, तो वे मँगवा सकते हैं।"),
            ("नहीं मिला? WhatsApp करें", "अपना शहर भेजें, हम बताएँगे कि आपके पास Zenia कहाँ मिलेगा।"),
        ],
        "details": "जानकारी",
        "faq_title": "Zenia {name} से जुड़े सवाल",
        "faq_where_q": "Zenia {name} कहाँ से खरीदें?",
        "faq_where_a": "Zenia पूरे भारत में 700+ महिलाओं के कपड़ों, एथनिक वियर और नाइटवियर की दुकानों पर मिलता है। अपनी नज़दीकी दुकान पर नाम लेकर Zenia माँगें। न मिले, तो अपने शहर के साथ WhatsApp पर संदेश भेजें, हम मदद करेंगे।",
        "faq_store_q": "मेरी दुकान है। क्या मैं Zenia {name} रख सकता/सकती हूँ?",
        "faq_store_a": "हाँ — भारत और विदेश के दुकानदारों और डिस्ट्रीब्यूटर्स का स्वागत है। <a href=\"{contact}#contactForm\">पूछताछ फ़ॉर्म</a> भरें या WhatsApp पर संदेश भेजें।",
        "faq_bulk_q": "क्या आप थोक या उपहार के ऑर्डर लेते हैं?",
        "faq_bulk_a": "हाँ — थोक ऑर्डर, कॉर्पोरेट उपहार, शादी के उपहार और एक्सपोर्ट, सभी पूछताछ का स्वागत है। WhatsApp पर संदेश भेजें या <a href=\"{contact}#contactForm\">पूछताछ फ़ॉर्म</a> भरें।",
        "biz_title": "आपकी दुकान है, या थोक में खरीदना है?",
        "biz_text": "अपनी दुकान में Zenia {name} रखें, या थोक, उपहार और एक्सपोर्ट ऑर्डर के बारे में पूछें।",
        "biz_cta": "बिज़नेस पूछताछ भेजें",
        "more": "Zenia के और संग्रह",
        "footer_rights": "सर्वाधिकार सुरक्षित।",
        "privacy": "गोपनीयता नीति", "terms": "शर्तें",
    },
}

CLARITY = """  <script type="text/javascript">
    (function(c,l,a,r,i,t,y){
      c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
      t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
      y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zlo30cn7mq");
  </script>"""

# Same WhatsApp icon as zenia-enquiry.js
with open(os.path.join(ROOT, "zenia-enquiry.js"), encoding="utf-8") as _f:
    _js = _f.read()
    WA_ICON = _js[_js.index("'<svg viewBox=\"0 0 32 32\""):].split("\n")[0].strip().rstrip(";").strip("'")


def e(s):
    return html.escape(s, quote=True)


def page_url(slug, lang):
    return f"{slug}{UI[lang]['suffix']}.html"


def wa(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(text)}"


def build(c, lang):
    u, d = UI[lang], c[lang]
    other = "hi" if lang == "en" else "en"
    me = page_url(c["slug"], lang)
    abs_me = SITE + me
    fmt = lambda s: s.format(name=d["name"], one=d["one"], contact=u["contact"])
    first = SITE + c["photos"][0]

    faqs = list(d["faq"]) + [
        (fmt(u["faq_where_q"]), fmt(u["faq_where_a"])),
        (fmt(u["faq_store_q"]), fmt(u["faq_store_a"])),
        (fmt(u["faq_bulk_q"]), fmt(u["faq_bulk_a"])),
    ]

    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    home_abs = SITE if lang == "en" else SITE + "index-hi.html"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": abs_me,
                "url": abs_me,
                "name": d["h1"],
                "description": d["desc"],
                "inLanguage": u["hreflang"],
                "primaryImageOfPage": first,
                "image": [SITE + p for p in c["photos"][:3]],
                "isPartOf": {"@type": "WebSite", "name": "Zenia", "url": SITE},
                "about": {"@type": "Brand", "name": "Zenia", "url": SITE,
                          "logo": SITE + "Assets/ZeniaLogoTransparent.webp"},
                "publisher": {"@type": "Organization", "name": "Zenia", "legalName": "Sachin Creation", "url": SITE},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": u["crumb_home"], "item": home_abs},
                    {"@type": "ListItem", "position": 2, "name": u["crumb_collections"], "item": home_abs + "#collections"},
                    {"@type": "ListItem", "position": 3, "name": d["name"], "item": abs_me},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
                    for q, a in faqs
                ],
            },
        ],
    }

    gallery = "\n".join(
        f'        <a class="cl-photo" href="{p}" target="_blank" rel="noopener"><img src="{p}" alt="{e(u["alt"].format(one=d["one"], n=i))}" width="896" height="1200"'
        + (' fetchpriority="high"' if i == 1 else ' loading="lazy"') + ' decoding="async"></a>'
        for i, p in enumerate(c["photos"], 1)
    )
    tags = "".join(f'<span class="cl-tag">{e(f)}</span>' for f in d["fabrics"])
    steps = "\n".join(
        f'        <li><span class="cl-step-n">{i}</span><div><h3>{e(fmt(t))}</h3><p>{e(fmt(b))}</p></div></li>'
        for i, (t, b) in enumerate(u["how"], 1)
    )
    faq_html = "\n".join(
        f'        <details class="cl-faq"{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(faqs)
    )
    more = "\n".join(
        f'        <a class="cl-more-card" href="{page_url(o["slug"], lang)}"><img src="{o["photos"][0]}" alt="Zenia {e(o[lang]["one"])}" width="896" height="1200" loading="lazy" decoding="async"><span>{e(o[lang]["name"])}</span></a>'
        for o in COLLECTIONS if o["slug"] != c["slug"]
    )
    footer_cols = " · ".join(
        f'<a href="{page_url(o["slug"], lang)}">{e(o[lang]["name"])}</a>' for o in COLLECTIONS
    )

    return f"""<!DOCTYPE html>
<html lang="{u['lang']}">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(d['title'])}</title>
  <meta name="description" content="{e(d['desc'])}">
  <link rel="canonical" href="{abs_me}">
  <link rel="alternate" hreflang="en-IN" href="{SITE + page_url(c['slug'], 'en')}">
  <link rel="alternate" hreflang="hi-IN" href="{SITE + page_url(c['slug'], 'hi')}">
  <link rel="alternate" hreflang="x-default" href="{SITE + page_url(c['slug'], 'en')}">
  <meta name="robots" content="index, follow">
  <meta property="og:site_name" content="Zenia">
  <meta property="og:title" content="{e(d['h1'])}">
  <meta property="og:description" content="{e(d['desc'])}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{abs_me}">
  <meta property="og:image" content="{first}">
  <meta property="og:locale" content="{'en_IN' if lang == 'en' else 'hi_IN'}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="./favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="./collection.css" />
  <link rel="stylesheet" href="./zenia-enquiry.css" />
  <script src="./zenia-enquiry.js" defer></script>
  <!-- Microsoft Clarity (visitor recordings & heatmaps) -->
{CLARITY}
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
  </script>
</head>

<body>
  <!-- Generated by tools/build-collections.py — edit the script, not this file. -->
  <header class="cl-header">
    <a href="{u['home']}" class="cl-logo"><img src="./Assets/ZeniaTransparentText.webp" alt="Zenia — Where Comfort Begins"></a>
    <nav>
      <a href="{u['home']}#collections">{u['nav_collections']}</a>
      <a href="{u['about']}" class="cl-hide-sm">{u['nav_about']}</a>
      <a href="{u['contact']}">{u['nav_contact']}</a>
      <a href="{page_url(c['slug'], other)}" class="cl-lang" hreflang="{UI[other]['lang']}" aria-label="{u['switch_label']}">{u['switch']}</a>
    </nav>
  </header>

  <main>
    <nav class="cl-crumbs" aria-label="Breadcrumb">
      <a href="{u['home']}">{u['crumb_home']}</a> › <a href="{u['home']}#collections">{u['crumb_collections']}</a> › <span aria-current="page">{e(d['name'])}</span>
    </nav>

    <section class="cl-hero">
      <div class="cl-hero-img"><img src="{c['photos'][0]}" alt="{e(u['alt'].format(one=d['one'], n=1))}" width="896" height="1200" fetchpriority="high" decoding="async"></div>
      <div class="cl-hero-copy">
        <p class="cl-label">{u['label']}</p>
        <h1>{e(d['h1'])}</h1>
        <p class="cl-intro">{e(d['intro'])}</p>
        <p class="cl-price"><span>{u['price_label']}</span>{e(d['price'])}</p>
        <div class="cl-tags">{tags}</div>
        <div class="cl-ctas">
          <a class="cl-btn cl-btn-wa zn-wa-ask" href="{e(wa(fmt(u['wa_text'])))}" target="_blank" rel="noopener">{WA_ICON}<span>{e(fmt(u['wa_cta']))}</span></a>
          <a class="cl-btn cl-btn-line" href="{e(wa(fmt(u['store_text'])))}" target="_blank" rel="noopener">{u['store_cta']}</a>
        </div>
      </div>
    </section>

    <section class="cl-section">
      <h2>{e(fmt(u['gallery']))}</h2>
      <p class="cl-note">{u['gallery_note']}</p>
      <div class="cl-gallery">
{gallery}
      </div>
    </section>

    <section class="cl-section cl-how">
      <h2>{e(fmt(u['how_title']))}</h2>
      <ol class="cl-steps">
{steps}
      </ol>
    </section>

    <section class="cl-section">
      <h2>{u['details']}</h2>
      <dl class="cl-facts">
        <div><dt>{u['fabrics_label']}</dt><dd>{e(', '.join(d['fabrics']))}</dd></div>
        <div><dt>{u['price_label']}</dt><dd>{e(d['price'])}</dd></div>
        <div><dt>{u['sizes_label']}</dt><dd>{u['sizes']}</dd></div>
        <div><dt>{u['ideal_label']}</dt><dd>{e(d['ideal'])}</dd></div>
        <div><dt>{u['new_label']}</dt><dd>{u['new']}</dd></div>
      </dl>
    </section>

    <section class="cl-section">
      <h2>{e(fmt(u['faq_title']))}</h2>
{faq_html}
    </section>

    <section class="cl-biz">
      <div>
        <h2>{u['biz_title']}</h2>
        <p>{e(fmt(u['biz_text']))}</p>
      </div>
      <a class="cl-btn cl-btn-red" href="{u['contact']}#contactForm">{u['biz_cta']} →</a>
    </section>

    <section class="cl-section">
      <h2>{u['more']}</h2>
      <div class="cl-more">
{more}
      </div>
    </section>
  </main>

  <footer class="cl-footer">
    <p class="cl-footer-links">{footer_cols}</p>
    <p>© <span class="zn-year">{date.today().year}</span> Zenia®. {u['footer_rights']} · <a href="{u['about']}">{u['nav_about']}</a> · <a href="privacy.html">{u['privacy']}</a> · <a href="terms.html">{u['terms']}</a></p>
  </footer>
</body>

</html>
"""


def sitemap():
    fixed = [
        ("", "index-hi.html", "1.0", "0.9"),
        ("contact.html", "contact-hi.html", "0.8", "0.7"),
    ]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']

    def pair(en, hi, pen, phi):
        for loc, pr in ((en, pen), (hi, phi)):
            out.extend([
                "  <url>",
                f"    <loc>{SITE}{loc}</loc>",
                f"    <lastmod>{TODAY}</lastmod>",
                f"    <priority>{pr}</priority>",
                f'    <xhtml:link rel="alternate" hreflang="en-IN" href="{SITE}{en}"/>',
                f'    <xhtml:link rel="alternate" hreflang="hi-IN" href="{SITE}{hi}"/>',
                "  </url>",
            ])

    for en, hi, pen, phi in fixed:
        pair(en, hi, pen, phi)
    for c in COLLECTIONS:
        pair(page_url(c["slug"], "en"), page_url(c["slug"], "hi"), "0.8", "0.7")
    for single, pr in (("about-zenia.html", "0.7"), ("privacy.html", "0.3"), ("terms.html", "0.3")):
        out.extend(["  <url>", f"    <loc>{SITE}{single}</loc>", f"    <lastmod>{TODAY}</lastmod>",
                    f"    <priority>{pr}</priority>", "  </url>"])
    out.append("</urlset>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for c in COLLECTIONS:
        for lang in ("en", "hi"):
            path = os.path.join(ROOT, page_url(c["slug"], lang))
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(build(c, lang))
            print("wrote", page_url(c["slug"], lang))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sitemap())
    print("wrote sitemap.xml")
    print("\nvite.config.js inputs:")
    for c in COLLECTIONS:
        for lang in ("en", "hi"):
            p = page_url(c["slug"], lang)
            print(f"        '{p[:-5]}': resolve(__dirname, '{p}'),")
