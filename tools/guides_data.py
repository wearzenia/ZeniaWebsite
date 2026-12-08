"""
Text for the guide articles, the guides index and the wholesale (retailers) page.

Edit the words here, then run:  python3 tools/build-guides.py
(The website also runs it automatically on every deploy.)

Blocks in "body":
  ("h2", "Heading")             section heading
  ("p", "Text")                 paragraph
  ("ul", ["item", "item"])      bullet list
  ("ol", ["item", "item"])      numbered list
  ("table", [head...], [[row...], ...])
  ("tip", "Text")               highlighted note
Links inside text: [[nighties|words]] links to a collection page,
[[g:hospital-bag-checklist|words]] to a guide, [[contact|words]] to the contact form,
[[wholesale|words]] to the retailers page. The script picks the right language.
"""

UPDATED = "2026-12-06"

GUIDES = [
    # ------------------------------------------------------------------ FABRIC
    {
        "slug": "best-nighty-fabric-for-summer",
        "image": "Assets/hero/nighty.webp",
        "related": ["nighties", "midi-dresses", "short-kaftans", "coord-sets"],
        "en": {
            "title": "Best Nighty Fabric for Summer — Cotton vs Rayon vs Modal | Zenia",
            "desc": "Which nighty fabric keeps you coolest in Indian summers? Compare cotton, rayon, modal, linen rayon, satin and alpine — what each feels like and when to wear it.",
            "card": "Best nighty fabric for summer",
            "h1": ("The best nighty fabric", "for Indian summers"),
            "lead": "Cotton, rayon, modal or linen rayon? A simple guide to choosing nightwear that stays cool, soft and comfortable on the hottest nights.",
            "read": "5 min read",
            "body": [
                ("p", "In a hot, humid Indian summer, the fabric of your nighty matters more than the design. The right fabric lets air through, soaks up sweat and feels soft all night; the wrong one clings and traps heat. Here is how the most common nightwear fabrics compare."),
                ("h2", "Quick answer"),
                ("p", "For most summer nights, choose **cotton** or **rayon**. Cotton is the most breathable and absorbent; rayon is lighter and silkier with a flowing drape. **Linen rayon** is excellent for the very hottest days, and **modal** is the softest option if you want comfort all year."),
                ("h2", "Summer nightwear fabrics compared"),
                ("table", ["Fabric", "How it feels", "Breathability", "Best for"], [
                    ["Cotton", "Soft, matte, absorbent", "Excellent", "Hot, humid nights; everyday wear"],
                    ["Rayon", "Light, smooth, flowing", "Very good", "Summer and all-day wear at home"],
                    ["Linen rayon", "Cool, airy, textured", "Excellent", "The hottest days and nights"],
                    ["Modal", "Very soft and smooth", "Very good", "Year-round softness, sensitive skin"],
                    ["Satin", "Smooth with a soft sheen", "Moderate", "Gifting, occasions, air-conditioned rooms"],
                    ["Alpine", "Soft, warm, cosy", "Lower", "Cooler nights and winter"],
                ]),
                ("h2", "Cotton: the classic summer choice"),
                ("p", "Cotton lets air move freely and absorbs sweat, which is why it stays the favourite for Indian summers. It feels fresh against the skin and is easy to wash. A loose cotton [[nighties|nighty]] is hard to beat for everyday sleep in the heat."),
                ("h2", "Rayon: light and flowing"),
                ("p", "Rayon is made from plant fibres and feels lighter and silkier than cotton. It drapes beautifully, so rayon nightwear looks neat enough to wear around the house all day. It is also the fabric we use for [[midi-dresses|midi dresses]] and [[short-kaftans|short kaftans]]."),
                ("h2", "Modal and linen rayon"),
                ("p", "Modal is exceptionally soft and smooth, and keeps its softness wash after wash — a good pick if you find other fabrics scratchy. Linen rayon has an airy, slightly textured feel that stays cool even on the hottest days."),
                ("h2", "What about satin?"),
                ("p", "Satin feels smooth and cool to the touch and looks special, which makes it ideal for gifting, honeymoons and occasions. In a room without air-conditioning, cotton or rayon will usually feel cooler through the night."),
                ("h2", "Tips for staying cool at night"),
                ("ul", [
                    "Choose a relaxed fit — loose nightwear lets air circulate.",
                    "Short or elbow-length sleeves keep you cooler than full sleeves.",
                    "Lighter colours absorb less heat than dark ones.",
                    "Front-button styles are easy to wear and open at the neck for airflow.",
                    "Wash in cold water and dry in the shade to keep fabrics soft and colours bright.",
                ]),
                ("tip", "Want a matching set instead of a one-piece? Cotton and rayon [[coord-sets|co-ord sets]] are just as cool and work for errands and travel too."),
            ],
            "faq": [
                ("Is cotton or rayon better for a summer nighty?", "Both are good. Cotton is more absorbent and breathable; rayon is lighter, smoother and drapes more. If you sweat a lot, choose cotton; if you prefer a silky, flowing feel, choose rayon."),
                ("Is satin nightwear hot in summer?", "Satin feels cool to the touch but is less breathable than cotton or rayon. It is comfortable in air-conditioned rooms and for occasions; for hot, humid nights, cotton or rayon is usually more comfortable."),
                ("Which nighty fabric is best for sensitive skin?", "Soft, natural-feel fabrics such as modal, cotton and rayon are gentle on the skin. Always follow the care label and wash new nightwear before first use."),
            ],
        },
        "hi": {
            "title": "गर्मी के लिए सबसे अच्छा नाइटी फैब्रिक — कॉटन, रेयॉन या मोडल | Zenia",
            "desc": "भारतीय गर्मी में कौन-सा नाइटी फैब्रिक सबसे ठंडा रहता है? कॉटन, रेयॉन, मोडल, लिनन रेयॉन, सैटिन और अल्पाइन की तुलना — कैसा लगता है और कब पहनें।",
            "card": "गर्मी के लिए सबसे अच्छा नाइटी फैब्रिक",
            "h1": ("गर्मी के लिए", "सबसे अच्छा नाइटी फैब्रिक"),
            "lead": "कॉटन, रेयॉन, मोडल या लिनन रेयॉन? सबसे गर्म रातों में भी ठंडा, मुलायम और आरामदायक नाइटवियर चुनने की आसान गाइड।",
            "read": "5 मिनट में पढ़ें",
            "body": [
                ("p", "भारत की गर्म, उमस भरी गर्मी में नाइटी का फैब्रिक उसके डिज़ाइन से ज़्यादा मायने रखता है। सही फैब्रिक हवा आने देता है, पसीना सोखता है और पूरी रात मुलायम लगता है; गलत फैब्रिक चिपकता है और गर्मी रोकता है। देखिए आम नाइटवियर फैब्रिक आपस में कैसे अलग हैं।"),
                ("h2", "छोटा जवाब"),
                ("p", "ज़्यादातर गर्म रातों के लिए **कॉटन** या **रेयॉन** चुनें। कॉटन सबसे हवादार और पसीना सोखने वाला है; रेयॉन हल्का, रेशमी और बहता हुआ है। सबसे गर्म दिनों के लिए **लिनन रेयॉन** बढ़िया है, और साल भर के आराम के लिए **मोडल** सबसे मुलायम है।"),
                ("h2", "गर्मी के नाइटवियर फैब्रिक की तुलना"),
                ("table", ["फैब्रिक", "कैसा लगता है", "हवादार", "किसके लिए बढ़िया"], [
                    ["कॉटन", "मुलायम, पसीना सोखने वाला", "बहुत ज़्यादा", "गर्म, उमस भरी रातें; रोज़ पहनना"],
                    ["रेयॉन", "हल्का, चिकना, बहता हुआ", "बहुत अच्छा", "गर्मी और घर पर पूरे दिन"],
                    ["लिनन रेयॉन", "ठंडा, हवादार", "बहुत ज़्यादा", "सबसे गर्म दिन और रातें"],
                    ["मोडल", "बेहद मुलायम और चिकना", "बहुत अच्छा", "साल भर का आराम, नाज़ुक त्वचा"],
                    ["सैटिन", "चिकना, हल्की चमक", "मध्यम", "उपहार, ख़ास मौके, AC कमरे"],
                    ["अल्पाइन", "मुलायम, गर्म", "कम", "ठंडी रातें और सर्दी"],
                ]),
                ("h2", "कॉटन: गर्मी की पुरानी पसंद"),
                ("p", "कॉटन से हवा आसानी से आती-जाती है और यह पसीना सोखता है, इसीलिए भारतीय गर्मी में यह सबसे पसंदीदा है। त्वचा पर ताज़ा लगता है और धोना आसान है। गर्मी में रोज़ सोने के लिए ढीली कॉटन [[nighties|नाइटी]] सबसे बढ़िया है।"),
                ("h2", "रेयॉन: हल्का और बहता हुआ"),
                ("p", "रेयॉन पौधों के रेशों से बनता है और कॉटन से हल्का और रेशमी लगता है। यह सुंदर लटकता है, इसलिए रेयॉन नाइटवियर घर पर पूरे दिन पहनने लायक सलीकेदार दिखता है। हमारी [[midi-dresses|मिडी ड्रेस]] और [[short-kaftans|शॉर्ट काफ्तान]] भी रेयॉन में हैं।"),
                ("h2", "मोडल और लिनन रेयॉन"),
                ("p", "मोडल बेहद मुलायम और चिकना है, और कई धुलाई के बाद भी मुलायम रहता है — अगर दूसरे फैब्रिक चुभते हों तो अच्छा विकल्प। लिनन रेयॉन हवादार है और सबसे गर्म दिनों में भी ठंडा रहता है।"),
                ("h2", "सैटिन के बारे में क्या?"),
                ("p", "सैटिन छूने में चिकना और ठंडा लगता है और ख़ास दिखता है, इसलिए उपहार, हनीमून और ख़ास मौकों के लिए बढ़िया है। बिना AC वाले कमरे में रात भर कॉटन या रेयॉन आम तौर पर ज़्यादा ठंडे लगते हैं।"),
                ("h2", "रात में ठंडक के लिए टिप्स"),
                ("ul", [
                    "ढीला फिट चुनें — ढीले कपड़ों में हवा आती-जाती है।",
                    "छोटी या कोहनी तक की बाँहें पूरी बाँहों से ज़्यादा ठंडी रहती हैं।",
                    "हल्के रंग गहरे रंगों से कम गर्मी सोखते हैं।",
                    "आगे बटन वाले स्टाइल पहनने में आसान हैं और गले पर हवा देते हैं।",
                    "ठंडे पानी में धोएँ और छाँव में सुखाएँ, ताकि फैब्रिक मुलायम और रंग चमकदार रहें।",
                ]),
                ("tip", "वन-पीस की जगह मैचिंग सेट चाहिए? कॉटन और रेयॉन [[coord-sets|को-ऑर्ड सेट]] भी उतने ही ठंडे हैं और बाज़ार और यात्रा के लिए भी चलते हैं।"),
            ],
            "faq": [
                ("गर्मी की नाइटी के लिए कॉटन बेहतर है या रेयॉन?", "दोनों अच्छे हैं। कॉटन ज़्यादा पसीना सोखता है और हवादार है; रेयॉन हल्का, चिकना और बहता हुआ है। ज़्यादा पसीना आता हो तो कॉटन चुनें; रेशमी एहसास पसंद हो तो रेयॉन।"),
                ("क्या सैटिन नाइटवियर गर्मी में गर्म लगता है?", "सैटिन छूने में ठंडा लगता है, पर कॉटन या रेयॉन से कम हवादार है। AC कमरे और ख़ास मौकों के लिए आरामदायक है; गर्म, उमस भरी रातों के लिए कॉटन या रेयॉन आम तौर पर बेहतर हैं।"),
                ("नाज़ुक त्वचा के लिए कौन-सा नाइटी फैब्रिक अच्छा है?", "मोडल, कॉटन और रेयॉन जैसे मुलायम फैब्रिक त्वचा पर कोमल हैं। हमेशा केयर लेबल देखें और नया नाइटवियर पहली बार पहनने से पहले धो लें।"),
            ],
        },
    },
    # ------------------------------------------------------------------ HOSPITAL BAG
    {
        "slug": "hospital-bag-checklist",
        "image": "Assets/feedingnighty/feedingnighty1.webp",
        "related": ["feeding-nighties", "nighties", "coord-sets"],
        "en": {
            "title": "Hospital Bag Checklist for Delivery — What to Pack for Mother & Baby | Zenia",
            "desc": "A simple hospital bag checklist for delivery in India: documents, clothes and feeding nighties for the mother, essentials for the baby, and when to pack.",
            "card": "Hospital bag checklist for delivery",
            "h1": ("Hospital bag checklist", "for mother and baby"),
            "lead": "What to pack for delivery, from documents to feeding nighties and baby clothes — a calm, simple list so nothing important is forgotten.",
            "read": "6 min read",
            "body": [
                ("p", "Packing your hospital bag early takes one worry off your mind in the last weeks of pregnancy. Use this list as a starting point, and ask your hospital or doctor if they have their own list — many hospitals provide some items themselves."),
                ("h2", "When to pack"),
                ("p", "Many mothers keep the bag ready a few weeks before the due date, so it can be picked up at a moment's notice. Keep it near the door or in the car, and make sure a family member knows where it is."),
                ("h2", "Documents and essentials"),
                ("ul", [
                    "Hospital file, doctor's notes and test reports",
                    "ID proof and health insurance card or papers",
                    "Phone, charger and a long charging cable",
                    "Some cash and a card",
                    "A small notebook and pen for doctor's instructions",
                ]),
                ("h2", "For the mother"),
                ("ul", [
                    "2–3 [[feeding-nighties|feeding nighties]] — easy feeding access makes the first days much simpler",
                    "A light stole, dupatta or shawl",
                    "Nursing bras and comfortable, roomy undergarments",
                    "Maternity pads",
                    "Slippers with a good grip and a pair of socks",
                    "Toiletries: toothbrush, toothpaste, hairbrush, hair ties, lip balm, face wash",
                    "A towel and a small bag for used clothes",
                    "A comfortable outfit for going home — a soft [[nighties|nighty]] or loose [[coord-sets|co-ord set]] works well",
                ]),
                ("tip", "Why feeding nighties? Newborns feed often, day and night. A feeding nighty has discreet openings, so you can feed without changing — even when family and visitors are around."),
                ("h2", "For the baby"),
                ("ul", [
                    "3–4 soft cotton outfits or jhablas",
                    "Swaddle cloths or wraps",
                    "Caps, mittens and socks",
                    "Newborn diapers and soft wipes or cotton",
                    "A soft blanket for the journey home",
                    "A baby car seat if you are driving home",
                ]),
                ("h2", "For your partner or family member"),
                ("ul", [
                    "A change of clothes and toiletries",
                    "Snacks and a water bottle",
                    "Important phone numbers written down",
                ]),
                ("h2", "Packing tips"),
                ("ul", [
                    "Wash new clothes for the mother and baby before packing.",
                    "Pack the baby's things in a separate pouch so they are easy to find.",
                    "Keep documents in a folder at the top of the bag.",
                    "Choose soft, breathable fabrics — hospitals can be warm, and the first days are about comfort.",
                ]),
            ],
            "faq": [
                ("How many feeding nighties should I pack for the hospital?", "Two or three is usually enough for a hospital stay, so you have a fresh one each day. Keep a few more at home for the weeks after delivery."),
                ("Can I wear a feeding nighty before delivery?", "Many mothers do — the relaxed fit is comfortable in the last months of pregnancy, and it is ready to use as soon as the baby arrives."),
                ("Which fabric is best for a feeding nighty?", "Soft fabrics that are gentle on the skin are best for mother and baby. Zenia feeding nighties are made in soft alpine fabric."),
            ],
        },
        "hi": {
            "title": "डिलीवरी के लिए हॉस्पिटल बैग चेकलिस्ट — माँ और बच्चे के लिए क्या रखें | Zenia",
            "desc": "भारत में डिलीवरी के लिए आसान हॉस्पिटल बैग चेकलिस्ट: ज़रूरी कागज़, माँ के कपड़े और फीडिंग नाइटी, बच्चे का सामान, और बैग कब तैयार करें।",
            "card": "डिलीवरी के लिए हॉस्पिटल बैग चेकलिस्ट",
            "h1": ("हॉस्पिटल बैग चेकलिस्ट", "माँ और बच्चे के लिए"),
            "lead": "डिलीवरी के लिए क्या रखें — कागज़ों से लेकर फीडिंग नाइटी और बच्चे के कपड़ों तक — एक आसान सूची ताकि कुछ ज़रूरी न छूटे।",
            "read": "6 मिनट में पढ़ें",
            "body": [
                ("p", "हॉस्पिटल बैग पहले से तैयार रखने से प्रेगनेंसी के आख़िरी हफ़्तों में एक चिंता कम हो जाती है। इस सूची से शुरुआत करें, और अपने हॉस्पिटल या डॉक्टर से उनकी सूची भी पूछ लें — कई हॉस्पिटल कुछ चीज़ें ख़ुद देते हैं।"),
                ("h2", "बैग कब तैयार करें"),
                ("p", "कई माताएँ डिलीवरी की तारीख़ से कुछ हफ़्ते पहले बैग तैयार रखती हैं, ताकि ज़रूरत पड़ने पर तुरंत उठाया जा सके। बैग दरवाज़े के पास या गाड़ी में रखें, और परिवार के किसी सदस्य को बता दें कि वह कहाँ है।"),
                ("h2", "कागज़ और ज़रूरी चीज़ें"),
                ("ul", [
                    "हॉस्पिटल फ़ाइल, डॉक्टर के पर्चे और टेस्ट रिपोर्ट",
                    "पहचान पत्र और हेल्थ इंश्योरेंस कार्ड या कागज़",
                    "फ़ोन, चार्जर और लंबी चार्जिंग केबल",
                    "थोड़े पैसे और एक कार्ड",
                    "डॉक्टर की बातें लिखने के लिए छोटी डायरी और पेन",
                ]),
                ("h2", "माँ के लिए"),
                ("ul", [
                    "2–3 [[feeding-nighties|फीडिंग नाइटी]] — आसान फीडिंग से शुरुआती दिन बहुत आसान हो जाते हैं",
                    "हल्का स्टोल, दुपट्टा या शॉल",
                    "नर्सिंग ब्रा और आरामदायक, ढीले अंडरगारमेंट",
                    "मैटरनिटी पैड",
                    "अच्छी पकड़ वाली चप्पल और एक जोड़ी मोज़े",
                    "टॉयलेटरीज़: टूथब्रश, टूथपेस्ट, कंघी, हेयर बैंड, लिप बाम, फ़ेस वॉश",
                    "तौलिया और इस्तेमाल किए कपड़ों के लिए एक छोटा थैला",
                    "घर जाने के लिए आरामदायक कपड़े — मुलायम [[nighties|नाइटी]] या ढीला [[coord-sets|को-ऑर्ड सेट]] अच्छा रहता है",
                ]),
                ("tip", "फीडिंग नाइटी क्यों? नवजात बच्चे दिन-रात बार-बार दूध पीते हैं। फीडिंग नाइटी में छुपे हुए खुलने वाले हिस्से होते हैं, ताकि कपड़े बदले बिना फीड करा सकें — परिवार और मेहमानों के सामने भी।"),
                ("h2", "बच्चे के लिए"),
                ("ul", [
                    "3–4 मुलायम कॉटन के कपड़े या झबले",
                    "लपेटने के कपड़े (स्वैडल)",
                    "टोपी, दस्ताने और मोज़े",
                    "नवजात के डायपर और मुलायम वाइप्स या रुई",
                    "घर जाने के लिए मुलायम कंबल",
                    "गाड़ी से घर जा रहे हैं तो बेबी कार सीट",
                ]),
                ("h2", "साथ आने वाले परिवार के सदस्य के लिए"),
                ("ul", [
                    "एक जोड़ी कपड़े और टॉयलेटरीज़",
                    "नाश्ता और पानी की बोतल",
                    "ज़रूरी फ़ोन नंबर लिखकर",
                ]),
                ("h2", "पैकिंग के टिप्स"),
                ("ul", [
                    "माँ और बच्चे के नए कपड़े पैक करने से पहले धो लें।",
                    "बच्चे का सामान अलग पाउच में रखें ताकि आसानी से मिले।",
                    "कागज़ एक फ़ोल्डर में बैग में सबसे ऊपर रखें।",
                    "मुलायम, हवादार फैब्रिक चुनें — हॉस्पिटल में गर्मी हो सकती है, और शुरुआती दिन आराम के होते हैं।",
                ]),
            ],
            "faq": [
                ("हॉस्पिटल के लिए कितनी फीडिंग नाइटी रखें?", "हॉस्पिटल में रहने के लिए आम तौर पर दो-तीन काफ़ी हैं, ताकि हर दिन साफ़ नाइटी हो। डिलीवरी के बाद के हफ़्तों के लिए घर पर कुछ और रखें।"),
                ("क्या डिलीवरी से पहले फीडिंग नाइटी पहन सकते हैं?", "कई माताएँ पहनती हैं — ढीला फिट प्रेगनेंसी के आख़िरी महीनों में आरामदायक है, और बच्चा आते ही इस्तेमाल के लिए तैयार है।"),
                ("फीडिंग नाइटी के लिए कौन-सा फैब्रिक अच्छा है?", "माँ और बच्चे दोनों के लिए त्वचा पर कोमल, मुलायम फैब्रिक सबसे अच्छा है। Zenia फीडिंग नाइटी मुलायम अल्पाइन फैब्रिक में बनी हैं।"),
            ],
        },
    },
    # ------------------------------------------------------------------ TROUSSEAU
    {
        "slug": "bridal-trousseau-nightwear",
        "image": "Assets/fancy/fancy1.webp",
        "related": ["fancy-nightwear", "night-suits", "kaftans", "coord-sets"],
        "en": {
            "title": "Bridal Trousseau Nightwear Checklist — What to Pack | Zenia",
            "desc": "What nightwear to pack in a bridal trousseau: satin night suits, fancy nightgowns, kaftans and comfortable everyday sets — with colours, fabrics and honeymoon tips.",
            "card": "Bridal trousseau nightwear checklist",
            "h1": ("Bridal trousseau", "nightwear checklist"),
            "lead": "From elegant satin night suits to comfortable everyday sets — what to pack for the first weeks after the wedding and the honeymoon.",
            "read": "5 min read",
            "body": [
                ("p", "Nightwear is one of the most personal parts of a trousseau. After the wedding, you will want pieces that feel special, pieces that look graceful in a new home, and pieces that are simply comfortable. Here is a simple way to plan it."),
                ("h2", "The trousseau nightwear checklist"),
                ("table", ["What", "How many", "Why"], [
                    ["Satin [[night-suits|night suits]]", "2–3", "Elegant and comfortable; look lovely in rich colours"],
                    ["[[fancy-nightwear|Fancy nightwear]] or nightgown sets", "1–2", "For the first nights and the honeymoon"],
                    ["[[kaftans|Kaftans]]", "2", "Graceful loungewear for mornings and when family visits"],
                    ["Everyday [[nighties|nighties]]", "3–4", "Comfortable cotton or rayon for daily sleep"],
                    ["[[coord-sets|Co-ord sets]]", "1–2", "Easy for travel, airports and relaxed outings"],
                ]),
                ("h2", "Choosing colours"),
                ("p", "Rich colours like maroon, wine, emerald and deep blue feel festive and photograph beautifully. Soft pastels — blush, mint, powder blue — feel fresh for everyday wear. Many brides choose a mix: one or two rich pieces for special days, lighter shades for daily comfort."),
                ("h2", "Choosing fabrics"),
                ("ul", [
                    "Satin and rayon satin: smooth with a soft sheen — the classic trousseau choice.",
                    "Korean silk: lustrous and luxurious for a truly special piece.",
                    "Rayon and cotton: breathable and practical for everyday sleep in a warm climate.",
                ]),
                ("h2", "Packing for the honeymoon"),
                ("ul", [
                    "Check the weather at your destination — hill stations call for warmer layers, beaches for light, breathable fabrics.",
                    "A kaftan doubles as a beach or pool cover-up.",
                    "A co-ord set is comfortable for long journeys and looks neat at the airport.",
                    "Pack nightwear in a separate pouch so it stays fresh and uncreased.",
                ]),
                ("tip", "Shopping for a bride? Night suits and fancy nightwear are thoughtful wedding gifts. For gifting in larger quantities, [[contact|send us an enquiry]]."),
            ],
            "faq": [
                ("How many night suits should a bride pack?", "Two or three satin night suits are usually enough, along with one or two fancy nightgowns and a few comfortable everyday nighties."),
                ("Which fabric is best for trousseau nightwear?", "Satin, rayon satin and Korean silk give an elegant sheen for special days; cotton and rayon are more practical for everyday sleep, especially in summer."),
                ("Is nightwear a good wedding gift?", "Yes. A satin night suit or fancy nightwear set is a popular, personal wedding gift. Zenia also welcomes wedding and bulk gifting enquiries."),
            ],
        },
        "hi": {
            "title": "दुल्हन के ट्रूसो के लिए नाइटवियर चेकलिस्ट — क्या रखें | Zenia",
            "desc": "दुल्हन के ट्रूसो में कौन-सा नाइटवियर रखें: सैटिन नाइट सूट, फैंसी नाइटगाउन, काफ्तान और रोज़ के आरामदायक सेट — रंग, फैब्रिक और हनीमून टिप्स के साथ।",
            "card": "ट्रूसो नाइटवियर चेकलिस्ट",
            "h1": ("दुल्हन के ट्रूसो की", "नाइटवियर चेकलिस्ट"),
            "lead": "सुंदर सैटिन नाइट सूट से लेकर रोज़ के आरामदायक सेट तक — शादी के बाद के शुरुआती हफ़्तों और हनीमून के लिए क्या रखें।",
            "read": "5 मिनट में पढ़ें",
            "body": [
                ("p", "नाइटवियर ट्रूसो का सबसे निजी हिस्सा है। शादी के बाद आपको ऐसे कपड़े चाहिए जो ख़ास महसूस कराएँ, नए घर में शालीन दिखें, और जो बस आरामदायक हों। इसे प्लान करने का आसान तरीका।"),
                ("h2", "ट्रूसो नाइटवियर चेकलिस्ट"),
                ("table", ["क्या", "कितने", "क्यों"], [
                    ["सैटिन [[night-suits|नाइट सूट]]", "2–3", "सुंदर और आरामदायक; गहरे रंगों में बहुत अच्छे लगते हैं"],
                    ["[[fancy-nightwear|फैंसी नाइटवियर]] या नाइटगाउन सेट", "1–2", "शुरुआती रातों और हनीमून के लिए"],
                    ["[[kaftans|काफ्तान]]", "2", "सुबह और रिश्तेदारों के आने पर शालीन लाउंजवियर"],
                    ["रोज़ की [[nighties|नाइटी]]", "3–4", "रोज़ सोने के लिए आरामदायक कॉटन या रेयॉन"],
                    ["[[coord-sets|को-ऑर्ड सेट]]", "1–2", "यात्रा, एयरपोर्ट और घूमने के लिए आसान"],
                ]),
                ("h2", "रंग कैसे चुनें"),
                ("p", "मैरून, वाइन, एमरल्ड और गहरा नीला जैसे गहरे रंग त्योहार जैसे लगते हैं और तस्वीरों में बहुत सुंदर आते हैं। हल्के पेस्टल — गुलाबी, पुदीना-हरा, हल्का नीला — रोज़ के लिए ताज़ा लगते हैं। कई दुल्हनें दोनों रखती हैं: ख़ास दिनों के लिए एक-दो गहरे रंग, रोज़ के आराम के लिए हल्के रंग।"),
                ("h2", "फैब्रिक कैसे चुनें"),
                ("ul", [
                    "सैटिन और रेयॉन सैटिन: चिकने, हल्की चमक वाले — ट्रूसो की क्लासिक पसंद।",
                    "कोरियन सिल्क: चमकदार और शानदार, सच में ख़ास कपड़े के लिए।",
                    "रेयॉन और कॉटन: गर्म मौसम में रोज़ सोने के लिए हवादार और काम के।",
                ]),
                ("h2", "हनीमून की पैकिंग"),
                ("ul", [
                    "जहाँ जा रहे हैं वहाँ का मौसम देखें — पहाड़ों के लिए गर्म कपड़े, समुद्र किनारे के लिए हल्के, हवादार फैब्रिक।",
                    "काफ्तान बीच या पूल पर कवर-अप का काम भी करता है।",
                    "लंबी यात्रा के लिए को-ऑर्ड सेट आरामदायक है और एयरपोर्ट पर सलीकेदार दिखता है।",
                    "नाइटवियर अलग पाउच में रखें ताकि ताज़ा रहे और सिलवटें न पड़ें।",
                ]),
                ("tip", "दुल्हन के लिए ख़रीदारी कर रहे हैं? नाइट सूट और फैंसी नाइटवियर शादी के अच्छे उपहार हैं। बड़ी संख्या में उपहार के लिए [[contact|हमें पूछताछ भेजें]]।"),
            ],
            "faq": [
                ("दुल्हन को कितने नाइट सूट रखने चाहिए?", "आम तौर पर दो-तीन सैटिन नाइट सूट, एक-दो फैंसी नाइटगाउन और कुछ रोज़ की आरामदायक नाइटी काफ़ी हैं।"),
                ("ट्रूसो नाइटवियर के लिए कौन-सा फैब्रिक अच्छा है?", "ख़ास दिनों के लिए सैटिन, रेयॉन सैटिन और कोरियन सिल्क सुंदर चमक देते हैं; रोज़ सोने के लिए, ख़ासकर गर्मी में, कॉटन और रेयॉन ज़्यादा काम के हैं।"),
                ("क्या नाइटवियर शादी का अच्छा उपहार है?", "हाँ। सैटिन नाइट सूट या फैंसी नाइटवियर सेट शादी का लोकप्रिय, निजी उपहार है। Zenia शादी और बड़ी संख्या में उपहार की पूछताछ का भी स्वागत करता है।"),
            ],
        },
    },
]

# ---------------------------------------------------------------------------
# Wholesale / retailers page
# ---------------------------------------------------------------------------
WHOLESALE = {
    "slug": "wholesale-nightwear",
    "image": "Assets/hero/kaftan.webp",
    "en": {
        "title": "Wholesale Nightwear for Retailers — Nighties, Kaftans & Night Suits | Zenia",
        "desc": "Stock Zenia women's nightwear in your store: nighties, kaftans, night suits, co-ord sets and more, from ₹799 MRP. For retailers, distributors, gifting and export across India and abroad.",
        "card": "For retailers & distributors",
        "label": "For retailers & distributors",
        "h1": ("Wholesale women's nightwear", "for your store"),
        "lead": "Zenia is a women's nightwear and loungewear brand by Sachin Creation, Mumbai, sold through 700+ stores across India. Add a range your customers already ask for by name.",
        "read": "",
        "body": [
            ("h2", "Why stock Zenia"),
            ("ul", [
                "**17+ years** of making women's nightwear — Zenia is by Sachin Creation, Mumbai.",
                "**700+ retail partners** across India, and growing.",
                "**8 collections** in one place, from everyday nighties to bridal fancy nightwear.",
                "**A wide choice of fabrics**: cotton, rayon, modal, alpine, linen rayon, satin, rayon satin, Korean silk and silky denim.",
                "**Customer-friendly prices**: most styles from ₹799 MRP, mostly up to about ₹2,000.",
                "**Inclusive size range**, with new designs added regularly.",
            ]),
            ("h2", "The range"),
            ("table", ["Collection", "Fabrics", "Typical MRP"], [
                ["[[nighties|Nighties]]", "Every fabric we make", "From ₹799"],
                ["[[kaftans|Kaftans]]", "Cotton, rayon, modal, linen rayon, satin, rayon satin", "From ₹1,299"],
                ["[[short-kaftans|Short kaftans]]", "Rayon", "From ₹799"],
                ["[[coord-sets|Co-ord sets]]", "Rayon, cotton, silky denim", "From ₹799"],
                ["[[night-suits|Night suits]]", "Satin, linen rayon", "From ₹1,199"],
                ["[[midi-dresses|Midi dresses]]", "Rayon", "From ₹799"],
                ["[[feeding-nighties|Feeding nighties]]", "Alpine", "From ₹799"],
                ["[[fancy-nightwear|Fancy nightwear]]", "Satin, rayon, rayon satin", "From ₹799"],
            ]),
            ("h2", "Who we work with"),
            ("ul", [
                "Women's clothing, ethnic wear and nightwear stores",
                "Distributors and wholesalers",
                "Boutiques and multi-brand outlets",
                "Corporate and wedding gifting",
                "Export and international buyers",
            ]),
            ("h2", "How to start"),
            ("ol", [
                "**Send an enquiry** through the [[contact|business enquiry form]] or WhatsApp — tell us your store name, city and what you'd like to stock.",
                "**We share the latest designs and terms** for your requirement.",
                "**Place your order** — and tell your customers to ask for Zenia by name.",
            ]),
        ],
        "faq": [
            ("Do you supply nightwear wholesale across India?", "Yes. Zenia works with retailers and distributors across India. Send your store name and city through the enquiry form or WhatsApp to get started."),
            ("Do you accept export and international orders?", "Yes, export and international enquiries are welcome. Share your country and requirement and we'll get back to you."),
            ("Can I see the latest designs before ordering?", "Yes. After your enquiry, we share the latest designs and details for your requirement."),
            ("Do you take bulk orders for gifting?", "Yes — corporate gifting, wedding gifting and other bulk orders are welcome."),
        ],
        "cta_h2": "Stock Zenia in your store",
        "cta_p": "Send a business enquiry and we'll get back to you with designs and terms.",
        "cta_btn": "Business enquiry →",
        "cta_wa": "WhatsApp us",
        "wa_text": "Hi Zenia, I'm a retailer and would like to stock Zenia nightwear. My store and city: ",
    },
    "hi": {
        "title": "दुकानदारों के लिए थोक नाइटवियर — नाइटी, काफ्तान और नाइट सूट | Zenia",
        "desc": "अपनी दुकान में Zenia महिलाओं का नाइटवियर रखें: नाइटी, काफ्तान, नाइट सूट, को-ऑर्ड सेट और भी, ₹799 MRP से। दुकानदार, डिस्ट्रीब्यूटर, उपहार और एक्सपोर्ट — पूरे भारत और विदेश के लिए।",
        "card": "दुकानदारों और डिस्ट्रीब्यूटर के लिए",
        "label": "दुकानदारों और डिस्ट्रीब्यूटर के लिए",
        "h1": ("अपनी दुकान के लिए", "थोक में महिलाओं का नाइटवियर"),
        "lead": "Zenia सचिन क्रिएशन, मुंबई का महिलाओं के नाइटवियर और लाउंजवियर का ब्रांड है, जो पूरे भारत में 700+ दुकानों पर मिलता है। ऐसी रेंज जोड़ें जिसे ग्राहक नाम लेकर माँगते हैं।",
        "read": "",
        "body": [
            ("h2", "Zenia क्यों रखें"),
            ("ul", [
                "महिलाओं का नाइटवियर बनाने का **17+ साल** का अनुभव — Zenia सचिन क्रिएशन, मुंबई का ब्रांड है।",
                "पूरे भारत में **700+ रिटेल पार्टनर**, और बढ़ रहे हैं।",
                "एक जगह **8 संग्रह**, रोज़ की नाइटी से लेकर ब्राइडल फैंसी नाइटवियर तक।",
                "**फैब्रिक की बड़ी रेंज**: कॉटन, रेयॉन, मोडल, अल्पाइन, लिनन रेयॉन, सैटिन, रेयॉन सैटिन, कोरियन सिल्क और सिल्की डेनिम।",
                "**ग्राहकों के बजट में**: ज़्यादातर स्टाइल ₹799 MRP से, ज़्यादातर लगभग ₹2,000 तक।",
                "**हर किसी के लिए साइज़**, और नए डिज़ाइन लगातार।",
            ]),
            ("h2", "रेंज"),
            ("table", ["संग्रह", "फैब्रिक", "आम MRP"], [
                ["[[nighties|नाइटीज़]]", "हमारे सभी फैब्रिक", "₹799 से"],
                ["[[kaftans|काफ्तान]]", "कॉटन, रेयॉन, मोडल, लिनन रेयॉन, सैटिन, रेयॉन सैटिन", "₹1,299 से"],
                ["[[short-kaftans|शॉर्ट काफ्तान]]", "रेयॉन", "₹799 से"],
                ["[[coord-sets|को-ऑर्ड सेट्स]]", "रेयॉन, कॉटन, सिल्की डेनिम", "₹799 से"],
                ["[[night-suits|नाइट सूट्स]]", "सैटिन, लिनन रेयॉन", "₹1,199 से"],
                ["[[midi-dresses|मिडी ड्रेस]]", "रेयॉन", "₹799 से"],
                ["[[feeding-nighties|फीडिंग नाइटी]]", "अल्पाइन", "₹799 से"],
                ["[[fancy-nightwear|फैंसी नाइटवियर]]", "सैटिन, रेयॉन, रेयॉन सैटिन", "₹799 से"],
            ]),
            ("h2", "हम किसके साथ काम करते हैं"),
            ("ul", [
                "महिलाओं के कपड़े, एथनिक वियर और नाइटवियर की दुकानें",
                "डिस्ट्रीब्यूटर और होलसेलर",
                "बुटीक और मल्टी-ब्रांड आउटलेट",
                "कॉर्पोरेट और शादी के उपहार",
                "एक्सपोर्ट और विदेशी ख़रीदार",
            ]),
            ("h2", "शुरुआत कैसे करें"),
            ("ol", [
                "**पूछताछ भेजें** — [[contact|बिज़नेस पूछताछ फ़ॉर्म]] या WhatsApp से अपनी दुकान का नाम, शहर और क्या रखना चाहते हैं बताएँ।",
                "**हम नए डिज़ाइन और शर्तें भेजेंगे**, आपकी ज़रूरत के हिसाब से।",
                "**ऑर्डर दें** — और अपने ग्राहकों से कहें कि नाम लेकर Zenia माँगें।",
            ]),
        ],
        "faq": [
            ("क्या आप पूरे भारत में थोक नाइटवियर देते हैं?", "हाँ। Zenia पूरे भारत के दुकानदारों और डिस्ट्रीब्यूटर के साथ काम करता है। शुरुआत के लिए पूछताछ फ़ॉर्म या WhatsApp पर अपनी दुकान का नाम और शहर भेजें।"),
            ("क्या आप एक्सपोर्ट और विदेशी ऑर्डर लेते हैं?", "हाँ, एक्सपोर्ट और विदेश की पूछताछ का स्वागत है। अपना देश और ज़रूरत बताएँ, हम संपर्क करेंगे।"),
            ("क्या ऑर्डर से पहले नए डिज़ाइन देख सकते हैं?", "हाँ। पूछताछ के बाद हम आपकी ज़रूरत के हिसाब से नए डिज़ाइन और जानकारी भेजते हैं।"),
            ("क्या आप उपहार के लिए बड़े ऑर्डर लेते हैं?", "हाँ — कॉर्पोरेट उपहार, शादी के उपहार और दूसरे बड़े ऑर्डर का स्वागत है।"),
        ],
        "cta_h2": "अपनी दुकान में Zenia रखें",
        "cta_p": "बिज़नेस पूछताछ भेजें, हम डिज़ाइन और शर्तों के साथ संपर्क करेंगे।",
        "cta_btn": "बिज़नेस पूछताछ →",
        "cta_wa": "WhatsApp करें",
        "wa_text": "नमस्ते Zenia, मैं दुकानदार हूँ और Zenia नाइटवियर रखना चाहता/चाहती हूँ। मेरी दुकान और शहर: ",
    },
}

# ---------------------------------------------------------------------------
# Guides index page + words used on guide pages
# ---------------------------------------------------------------------------
INDEX = {
    "slug": "guides",
    "image": "Assets/nightsuits/nightsuit3.webp",
    "en": {
        "title": "Nightwear Guides — Fabrics, Checklists & Buying Tips | Zenia",
        "desc": "Helpful guides to women's nightwear: the best fabrics for summer, a hospital bag checklist for new mothers, and a bridal trousseau nightwear checklist.",
        "h1": ("Nightwear guides,", "simply explained"),
        "lead": "Practical guides to help you choose comfortable nightwear — for hot summers, new motherhood and the bridal trousseau.",
    },
    "hi": {
        "title": "नाइटवियर गाइड — फैब्रिक, चेकलिस्ट और ख़रीदने के टिप्स | Zenia",
        "desc": "महिलाओं के नाइटवियर की काम की गाइड: गर्मी के लिए सबसे अच्छे फैब्रिक, नई माताओं के लिए हॉस्पिटल बैग चेकलिस्ट, और दुल्हन के ट्रूसो की नाइटवियर चेकलिस्ट।",
        "h1": ("नाइटवियर गाइड,", "आसान भाषा में"),
        "lead": "आरामदायक नाइटवियर चुनने में मदद के लिए काम की गाइड — गर्मी, नई माँ बनने और दुल्हन के ट्रूसो के लिए।",
    },
}

WORDS = {
    "en": {
        "guides": "Guides", "label": "Nightwear guide", "updated": "Updated 6 December 2026",
        "related_h2": "Shop the collections", "faq_h2": "Questions",
        "more_guides": "More guides", "read_guide": "Read the guide →",
        "where_h2": "Find Zenia near you",
        "where_p": "Zenia is sold at 700+ women's clothing, ethnic wear and nightwear stores across India. Just ask for <b>Zenia</b> by name.",
        "where_btn": "Ask on WhatsApp", "where_wa": "Hi Zenia, where can I buy Zenia near me? My city: ",
        "retailers": "For retailers", "all_guides": "All guides",
    },
    "hi": {
        "guides": "गाइड", "label": "नाइटवियर गाइड", "updated": "अपडेट: 6 दिसंबर 2026",
        "related_h2": "संग्रह देखें", "faq_h2": "सवाल",
        "more_guides": "और गाइड", "read_guide": "गाइड पढ़ें →",
        "where_h2": "अपने पास Zenia ढूँढें",
        "where_p": "Zenia पूरे भारत में 700+ महिलाओं के कपड़ों, एथनिक वियर और नाइटवियर की दुकानों पर मिलता है। बस नाम लेकर <b>Zenia</b> माँगें।",
        "where_btn": "WhatsApp पर पूछें", "where_wa": "नमस्ते Zenia, मेरे पास Zenia कहाँ मिलेगा? मेरा शहर: ",
        "retailers": "दुकानदारों के लिए", "all_guides": "सभी गाइड",
    },
}

# ---------------------------------------------------------------------------
# Size chart page (tables come from SIZE_CHARTS in collections_data.py)
# ---------------------------------------------------------------------------
SIZE_PAGE = {
    "slug": "size-chart",
    "image": "Assets/hero/nighty.webp",
    "en": {
        "card": "Nightwear size chart",
        "title": "Nightwear Size Chart — Nighty, Kaftan & Night Suit Sizes | Zenia",
        "desc": "Zenia size chart for women's nightwear: chest and length for nighties, kaftans and night suits in L, XL, XXL and more, in inches and cm — with how we measure.",
        "label": "Size chart",
        "h1": ("Nightwear size chart,", "for an easy fit."),
        "lead": "Chest and length for Zenia nighties, kaftans and night suits, in inches and cm — and how to compare them with a piece you already love.",
        "tables_h2": "Measurements by collection",
        "how_h2": "How we measure",
        "shop_h2": "Shop by collection",
        "faq": [
            ("How do I find my nighty size?", "Lay a nighty you already own and love flat. Measure straight across the chest just below the armholes and double it, then measure from the top of the shoulder down to the hem. Pick the Zenia size with the closest numbers — if you're between sizes, pick the larger one for comfort."),
            ("Are these body measurements?", "No. These are measurements of the garment, not the body. Nightwear is cut with room to move, so compare them with a piece you already own rather than with a body measurement."),
            ("What if my size isn't at my store?", "Ask the store to order it for you, or message us on WhatsApp with your city and size and we'll help."),
        ],
        "wa_text": "Hi Zenia, I need help choosing a size.",
        "wa_btn": "Ask about sizing on WhatsApp",
    },
    "hi": {
        "card": "नाइटवियर साइज़ चार्ट",
        "title": "नाइटवियर साइज़ चार्ट — नाइटी, काफ्तान और नाइट सूट के साइज़ | Zenia",
        "desc": "महिलाओं के नाइटवियर के लिए Zenia साइज़ चार्ट: नाइटी, काफ्तान और नाइट सूट की छाती और लंबाई, L, XL, XXL और भी साइज़ में, इंच और सेमी में — नापने के तरीके के साथ।",
        "label": "साइज़ चार्ट",
        "h1": ("नाइटवियर साइज़ चार्ट,", "आसान फिट के लिए।"),
        "lead": "Zenia नाइटी, काफ्तान और नाइट सूट की छाती और लंबाई, इंच और सेमी में — और इन्हें अपने पसंदीदा कपड़े से कैसे मिलाएँ।",
        "tables_h2": "हर संग्रह के नाप",
        "how_h2": "हम कैसे नापते हैं",
        "shop_h2": "संग्रह देखें",
        "faq": [
            ("मेरी नाइटी का साइज़ कैसे पता करें?", "अपनी कोई पसंदीदा नाइटी समतल फैलाएँ। बाँह के घेरे के ठीक नीचे छाती को सीधा आर-पार नापकर दोगुना करें, और कंधे के ऊपर से नीचे किनारे तक लंबाई नापें। सबसे करीब नाप वाला Zenia साइज़ चुनें — दो साइज़ के बीच हों तो आराम के लिए बड़ा लें।"),
            ("क्या ये शरीर के नाप हैं?", "नहीं। ये कपड़े के नाप हैं, शरीर के नहीं। नाइटवियर आराम के लिए ढीला कटा होता है, इसलिए इन्हें शरीर के नाप से नहीं, अपने किसी कपड़े से मिलाएँ।"),
            ("अगर मेरा साइज़ दुकान पर न हो?", "दुकान से अपने लिए मँगवाने को कहें, या अपने शहर और साइज़ के साथ WhatsApp पर संदेश भेजें — हम मदद करेंगे।"),
        ],
        "wa_text": "नमस्ते Zenia, मुझे साइज़ चुनने में मदद चाहिए।",
        "wa_btn": "साइज़ के बारे में WhatsApp पर पूछें",
    },
}
