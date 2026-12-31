#!/usr/bin/env python3
"""Build the English version (/en/index.html) of diklacoffeeguide.com from the Hebrew page."""
import json, re, sys
from urllib.parse import quote, unquote

SRC = "index.html"
OUT = "en/index.html"

html = open(SRC, encoding="utf-8").read()
head_start = html[: html.index("<body>")]
body = html[html.index("<body>"):]

WA = "https://wa.me/972523573404?text="

# ---------- English head ----------
LD = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "@id": "https://diklacoffeeguide.com/#website",
      "url": "https://diklacoffeeguide.com/en/",
      "name": "Coffee With Me",
      "alternateName": "Dikla Coffee Guide",
      "inLanguage": "en",
      "publisher": {"@id": "https://diklacoffeeguide.com/#business"},
    },
    {
      "@type": "WebPage",
      "@id": "https://diklacoffeeguide.com/en/#webpage",
      "url": "https://diklacoffeeguide.com/en/",
      "name": "Coffee Tour in Tel Aviv and Jaffa with Dikla Danino | Coffee With Me",
      "description": "A guided coffee tour of about three hours in Tel Aviv and Jaffa with Dikla Danino: coffee and pastry tastings and the stories behind each cup. Great for couples, families, friends and teams. WhatsApp: 052-357-3404",
      "isPartOf": {"@id": "https://diklacoffeeguide.com/#website"},
      "about": {"@id": "https://diklacoffeeguide.com/#business"},
      "primaryImageOfPage": {"@id": "https://diklacoffeeguide.com/#primaryimage"},
      "inLanguage": "en",
      "dateModified": "2026-12-31",
    },
    {
      "@type": "ImageObject",
      "@id": "https://diklacoffeeguide.com/#primaryimage",
      "url": "https://diklacoffeeguide.com/assets/web/og-cover.jpg",
      "contentUrl": "https://diklacoffeeguide.com/assets/web/og-cover.jpg",
      "width": 1200,
      "height": 630,
      "caption": "Coffee With Me, coffee tours in Tel Aviv and Jaffa with Dikla Danino",
    },
    {
      "@type": "LocalBusiness",
      "@id": "https://diklacoffeeguide.com/#business",
      "name": "Coffee With Me, coffee tours with Dikla Danino",
      "alternateName": [
        "Coffee With Me",
        "Dikla Coffee Guide",
        "Coffee tours in Tel Aviv and Jaffa with Dikla Danino",
      ],
      "url": "https://diklacoffeeguide.com/",
      "telephone": "+972-52-357-3404",
      "image": [
        "https://diklacoffeeguide.com/assets/web/og-cover.jpg",
        "https://diklacoffeeguide.com/assets/web/gallery-4.jpg",
        "https://diklacoffeeguide.com/assets/web/gallery-3.jpg",
        "https://diklacoffeeguide.com/assets/web/hero.jpg",
      ],
      "logo": "https://diklacoffeeguide.com/assets/icon-512.png",
      "description": "A guided coffee tour of about three hours in Tel Aviv and Jaffa led by Dikla Danino, a coffee-culture writer and content creator. Coffee and pastry tastings and the stories of the people, the roasting and the culture behind the cup. Suitable for couples, families, friends and team outings.",
      "slogan": "Not just another culinary tour",
      "priceRange": "₪₪",
      "currenciesAccepted": "ILS",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Tel Aviv-Yafo",
        "addressCountry": "IL",
      },
      "geo": {"@type": "GeoCoordinates", "latitude": 32.0536, "longitude": 34.752},
      "areaServed": [
        {"@type": "City", "name": "Tel Aviv-Yafo", "sameAs": "https://www.wikidata.org/wiki/Q33935"},
        {"@type": "Place", "name": "Jaffa", "sameAs": "https://www.wikidata.org/wiki/Q180294"},
        {"@type": "City", "name": "Jerusalem", "sameAs": "https://www.wikidata.org/wiki/Q1218"},
        {"@type": "City", "name": "Haifa", "sameAs": "https://www.wikidata.org/wiki/Q41621"},
      ],
      "founder": {"@id": "https://diklacoffeeguide.com/#dikla"},
      "sameAs": ["https://www.instagram.com/_coffee_with_me__/"],
      "contactPoint": [
        {
          "@type": "ContactPoint",
          "telephone": "+972-52-357-3404",
          "contactType": "reservations",
          "availableLanguage": ["he"],
          "url": "https://wa.me/972523573404",
        }
      ],
      "makesOffer": {
        "@type": "Offer",
        "itemOffered": {"@id": "https://diklacoffeeguide.com/#tour"},
        "priceCurrency": "ILS",
        "availability": "https://schema.org/InStock",
        "url": "https://diklacoffeeguide.com/en/#contact",
        "description": "The price depends on group size, the number of stops and the length of the tour.",
      },
      "knowsAbout": [
        "Coffee",
        "Coffee culture",
        "Coffee roasting",
        "Coffee shops in Tel Aviv",
        "Coffee shops in Jaffa",
        "Food tours",
        "Team building",
      ],
    },
    {
      "@type": "Person",
      "@id": "https://diklacoffeeguide.com/#dikla",
      "name": "Dikla Danino",
      "jobTitle": "Coffee-tour guide and content creator",
      "description": "Content creator, coffee-culture researcher and author of the Coffee With Me blog, a blog for coffee lovers and coffee-shop culture. She writes for Shotim magazine and guides coffee tours in Tel Aviv and Jaffa.",
      "url": "https://diklacoffeeguide.com/en/#about",
      "image": "https://diklacoffeeguide.com/assets/web/gallery-6.jpg",
      "sameAs": ["https://www.instagram.com/_coffee_with_me__/"],
      "knowsAbout": [
        "Coffee",
        "Coffee culture",
        "Coffee roasting",
        "Latte art",
        "Coffee shops in Tel Aviv",
        "Coffee shops in Jaffa",
      ],
      "worksFor": {"@id": "https://diklacoffeeguide.com/#business"},
    },
    {
      "@type": ["TouristTrip", "Service"],
      "@id": "https://diklacoffeeguide.com/#tour",
      "name": "Coffee tour in Tel Aviv and Jaffa",
      "description": "An experiential coffee tour of about three hours between distinctive coffee shops, some of them hidden from view, with coffee and pastry tastings and the stories of the people, the roasting and the culture behind the cup. Three coffee stops and two pastry stops, mostly in the morning. Kosher options, length and number of stops can be adapted.",
      "serviceType": "Guided coffee tour",
      "availableLanguage": ["he"],
      "touristType": ["Couples", "Families", "Friends", "Teams and team building", "Coffee lovers"],
      "provider": {"@id": "https://diklacoffeeguide.com/#business"},
      "areaServed": [{"@type": "City", "name": "Tel Aviv-Yafo", "sameAs": "https://www.wikidata.org/wiki/Q33935"}],
      "additionalProperty": [
        {"@type": "PropertyValue", "name": "Duration", "value": "About 3 hours"},
        {"@type": "PropertyValue", "name": "Hours", "value": "Mostly mornings"},
        {"@type": "PropertyValue", "name": "Kosher", "value": "Available on request"},
      ],
      "offers": {
        "@type": "Offer",
        "priceCurrency": "ILS",
        "availability": "https://schema.org/InStock",
        "url": "https://diklacoffeeguide.com/en/#contact",
      },
    },
  ],
}

FAQ = [
  ("How long does the coffee tour last?",
   "About three hours. A longer tour with extra stops and tastings can be arranged, depending on your budget."),
  ("Where does the tour take place?",
   "At several spots in Tel Aviv and Jaffa, chosen by you. It can also run in other large cities such as Jerusalem and Haifa."),
  ("How many stops are there?",
   "Three coffee stops and two pastry tastings. Want more? Extra stops and tastings can be added in advance."),
  ("What if some participants don't drink coffee at all?",
   "The tour suits everyone. Non-coffee drinkers still enjoy the stories, the aromas and the culture, and everyone can pick a drink that suits them."),
  ("Do I need to know about coffee to enjoy it?",
   "Not at all. The tour works for someone who simply likes drinking coffee, and long-time coffee lovers and baristas leave with new knowledge and places they didn't know."),
  ("Is it suitable for families and teams?",
   "Absolutely. The tour suits couples, friends, families and team outings, and is adapted to each group's character and size."),
  ("Is the tour kosher?",
   "It can be kosher, according to your choice. The coffee itself is kosher, and the pastry stops will be kosher on request."),
  ("What times do the tours run?",
   "Mostly in the morning. Afternoon tours need special arrangements."),
  ("How much does it cost?",
   "The price depends on group size, the number of stops and the length of the tour. Write or call and we'll put together an offer that fits."),
  ("How do I book a tour?",
   "Send a WhatsApp message or call 052-357-3404, tell us how many you are, when and where suits you, and Dikla will tailor a route, a tour length and a quote."),
]
LD["@graph"].append({
  "@type": "FAQPage",
  "@id": "https://diklacoffeeguide.com/en/#faq",
  "inLanguage": "en",
  "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
  ],
})

TITLE = "Coffee Tour in Tel Aviv and Jaffa with Dikla Danino | Coffee With Me"
DESC = ("A guided coffee tour of about three hours in Tel Aviv and Jaffa with Dikla Danino: coffee and pastry "
        "tastings and the stories behind each cup. Great for couples, families, friends and teams. WhatsApp: 052-357-3404")
OGD = ("Not just another culinary tour: a journey through coffee, its flavors, aromas and stories, all in one guided tour with Dikla Danino. Tel Aviv and Jaffa.")

new_head = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{TITLE}</title>
  <meta name="description" content="{DESC}" />
  <link rel="canonical" href="https://diklacoffeeguide.com/en/" />
  <link rel="alternate" hreflang="he" href="https://diklacoffeeguide.com/" />
  <link rel="alternate" hreflang="en" href="https://diklacoffeeguide.com/en/" />
  <link rel="alternate" hreflang="x-default" href="https://diklacoffeeguide.com/" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
  <meta name="theme-color" content="#f2efe9" />
  <meta name="geo.region" content="IL" />
  <meta name="geo.placename" content="Tel Aviv-Yafo" />
  <meta name="geo.position" content="32.0536;34.7520" />
  <meta name="ICBM" content="32.0536, 34.7520" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Coffee With Me" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:locale:alternate" content="he_IL" />
  <meta property="og:url" content="https://diklacoffeeguide.com/en/" />
  <meta property="og:title" content="{TITLE}" />
  <meta property="og:description" content="{OGD}" />
  <meta property="og:image" content="https://diklacoffeeguide.com/assets/web/og-cover.jpg" />
  <meta property="og:image:secure_url" content="https://diklacoffeeguide.com/assets/web/og-cover.jpg" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Coffee With Me, coffee tours in Tel Aviv and Jaffa with Dikla Danino" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{TITLE}" />
  <meta name="twitter:description" content="{OGD}" />
  <meta name="twitter:image" content="https://diklacoffeeguide.com/assets/web/og-cover.jpg" />

  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />

  <link rel="preload" href="/assets/fonts/secular-one-400-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/assets/fonts/heebo-400-700-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" as="image" href="/assets/web/gallery-4-800.webp" imagesrcset="/assets/web/gallery-4-800.webp 450w, /assets/web/gallery-4-1400.webp 788w" imagesizes="(min-width: 900px) 42vw, 100vw" fetchpriority="high" />
  <link rel="stylesheet" href="/styles.css?v=10" />

  <!-- Google Analytics -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-8YZW8GR5KW"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-8YZW8GR5KW');
  </script>
  <script type="application/ld+json">
{json.dumps(LD, ensure_ascii=False, indent=2)}
  </script>
</head>
"""

# ---------- body: make every asset/script path root-absolute ----------
def rootify(m):
    attr, val = m.group(1), m.group(2)
    val = re.sub(r'(?<![\w/])assets/', '/assets/', val)
    return attr + val + '"'
body = re.sub(r'((?:src|srcset|href)=")([^"]*)"', rootify, body)
body = body.replace('src="script.js?v=6"', 'src="/script.js?v=6"')

# ---------- WhatsApp / SMS prefilled messages ----------
WA_MSG = {
  "היי דיקלה, אשמח לשמוע על סיור קפה": "Hi Dikla, I'd like to hear about the coffee tour",
  "היי דיקלה, מתעניינים בסיור קפה לגיבוש צוות": "Hi Dikla, we're interested in a coffee tour for a team",
  "היי דיקלה, מתעניינים בסיור קפה משפחתי": "Hi Dikla, we're interested in a family coffee tour",
  "היי דיקלה, מתעניינים בסיור קפה לזוג או לחברים": "Hi Dikla, we're interested in a coffee tour for a couple or friends",
  "היי דיקלה, מתעניינים בסיור קפה לחובבי קפה": "Hi Dikla, we're interested in a coffee tour for coffee lovers",
  "היי דיקלה, רוצים לתאם סיור קפה. אנחנו ___ אנשים, מועד מועדף: ___": "Hi Dikla, we'd like to plan a coffee tour. We are ___ people, preferred date: ___",
}
def fix_link(m):
    base, enc = m.group(1), m.group(2)
    txt = unquote(enc)
    if txt not in WA_MSG:
        sys.exit("unmapped prefilled message: " + txt)
    return base + quote(WA_MSG[txt], safe="")
body = re.sub(r'(https://wa\.me/972523573404\?text=)([^"]+)', fix_link, body)
body = re.sub(r'(sms:\+972523573404\?body=)([^"]+)', fix_link, body)

# ---------- language switch (EN page links back to Hebrew) ----------
LANG_HE = '<a class="lang-switch" href="/" hreflang="he" lang="he">עברית</a>'
body = body.replace('<div class="top-actions">', '<div class="top-actions">\n      ' + LANG_HE, 1)
body = body.replace('<div class="sheet-actions">', '<div class="sheet-actions">\n        ' + LANG_HE.replace('lang-switch', 'lang-switch sheet-lang-link'), 1)

# ---------- copy ----------
R = {
 "דילוג לתוכן": "Skip to content",
 "הסיור": "The tour",
 "למי זה מתאים": "Who it's for",
 "על דיקלה": "About Dikla",
 "מה אומרים": "Reviews",
 "גלריה": "Gallery",
 "שאלות נפוצות": "FAQ",
 "יצירת קשר": "Contact",
 "וואטסאפ": "WhatsApp",
 "מה אומרים אחרי הסיור": "What people say after the tour",
 "איך מזמינים": "How to book",
 "סיורי קפה · תל אביב ויפו": "Coffee tours · Tel Aviv &amp; Jaffa",
 "סיור הקפה של דיקלה — זה לא עוד סיור קולינרי": "Dikla's coffee tour. Not just another culinary tour.",
 "זה מסע קפה בין הטעמים, הריחות והסיפורים — הכל בסיור אחד חוויתי.": "A journey through coffee: the flavors, the aromas and the stories, all in one guided tour.",
 "להזמנה בוואטסאפ": "Book on WhatsApp",
 "כ־3 שעות": "About 3 hours",
 "מתאים גם למי שלא שותה קפה": "Non-coffee drinkers welcome",
 "בעיקר בשעות הבוקר": "Mostly morning tours",
 "תל אביב ויפו": "Tel Aviv &amp; Jaffa",
 "וגם ירושלים וחיפה בתיאום": "Jerusalem and Haifa by arrangement",
 "מספר תחנות": "Several stops",
 "גם קפה, גם מאפים": "Coffee and pastries",
 "לכל קבוצה": "For any group",
 "זוגות, משפחות, חברים וצוותים": "Couples, families, friends and teams",
 "מה עומד מאחורי כוס הקפה שלכם?": "What's behind your cup of coffee?",
 " הוא סיור קפה מודרך בתל אביב וביפו בהובלת דיקלה דנינו: כ־3 שעות של הליכה בין בתי קפה ייחודיים — חלקם נסתרים מהעין — עם טעימות קפה ומאפים, וסיפורים על האנשים, הקלייה והתרבות שמאחורי הכוס.":
   " is a guided coffee tour in Tel Aviv and Jaffa led by Dikla Danino: about three hours of walking between distinctive coffee shops, some of them hidden from view, with coffee and pastry tastings and the stories of the people, the roasting and the culture behind the cup.",
 "טעימות": "Tastings",
 "קפה ומאפים ממקומות נבחרים": "Coffee and pastries from selected spots",
 "סיפורים": "Stories",
 "האנשים והמקומות שמאחורי כל כוס": "The people and places behind every cup",
 "ידע": "Know-how",
 "סוגי קפה, קלייה ומקורות — בקצרה ובטעם": "Coffee types, roasting and origins, briefly and tastily",
 "תרבות": "Culture",
 "היסטוריה וטרנדים בעולם הקפה של היום": "History and trends in today's coffee world",
 "תחנת מאפים — חלק מהסיור": "A pastry stop, part of the tour",
 "סיור אחד, הרבה סיבות": "One tour, many reasons",
 "כל סיור מותאם לקבוצה: לאופי, לגודל ולמה שמעניין אתכם. כתבו לדיקלה ותקבלו הצעה שמתאימה בדיוק לכם.":
   "Every tour is tailored to the group: its character, its size and what interests you. Write to Dikla and you'll get an offer that fits you exactly.",
 "גיבוש צוות וחברות": "Team building and company outings",
 "גיבוש שונה מהרגיל: הולכים, טועמים, מדברים — ויוצאים עם סיפור משותף. מתאים לצוותים קטנים וגדולים.":
   "A different kind of team day: you walk, taste and talk, and leave with a shared story. Suits small and large teams.",
 "לתיאום גיבוש צוות": "Arrange a team tour",
 "משפחות ואירועים": "Families and occasions",
 "יום הולדת, מפגש משפחתי או אירוח — חוויה שמתאימה לכל גיל, גם למי שלא שותה קפה.":
   "A birthday, a family gathering or hosting guests: an experience for every age, including non-coffee drinkers.",
 "לתיאום סיור משפחתי": "Arrange a family tour",
 "זוגות וחברים": "Couples and friends",
 "בוקר אחר בעיר: בתי קפה שלא הכרתם, מאפים טובים ושיחה — דרך חדשה להכיר את תל אביב ויפו.":
   "A different morning in the city: coffee shops you didn't know, good pastries and conversation. A new way to get to know Tel Aviv and Jaffa.",
 "לתיאום סיור לזוג או לחברים": "Arrange a tour for two or for friends",
 "חובבי קפה": "Coffee lovers",
 "קלייה, מקורות, שיטות הכנה ואיפה כדאי לקנות ציוד — גם בריסטות מספרים שיצאו עם ידע חדש.":
   "Roasting, origins, brewing methods and where to buy gear. Even baristas say they left with something new.",
 "לתיאום סיור לחובבי קפה": "Arrange a tour for coffee lovers",
 "מי אני": "Who I am",
 "דיקלה דנינו": "Dikla Danino",
 "יוצרת תוכן, חוקרת תרבות הקפה ובעלת הבלוג": "Content creator, coffee-culture researcher and author of the blog",
 " — הבלוג המוביל בישראל לחובבי קפה ותרבות בתי קפה. כותבת במגזין ״שותים״, ומסתובבת שנים בין בתי קפה בארץ ובעולם.":
   ", Israel's leading blog for coffee lovers and coffee-shop culture. She writes for Shotim magazine and has spent years moving between coffee shops in Israel and around the world.",
 "עשר שנים עבדה דיקלה כעובדת סוציאלית, ואחר כך ניהלה קהילות וחיה אותן בתוך ת״א. מכאן היא יודעת מה אנשים באמת אוהבים: להכיר מקומות, לשמוע סיפורים ולפגוש את מי שעומד מאחורי הקפה.":
   "Dikla worked for ten years as a social worker and later ran and lived in communities in Tel Aviv. From there she knows what people really love: discovering places, hearing stories and meeting the people behind the coffee.",
 "היום היא לוקחת אתכם בדיוק לשם, לבתי קפה קטנים ועצמאיים שכדאי להכיר.":
   "Today she takes you exactly there, to small independent coffee shops worth knowing.",
 "כותבת במגזין ״שותים״": "Writes for Shotim magazine",
 "הבלוג Coffee With Me": "The Coffee With Me blog",
 "מדריכת סיורי קפה בתל אביב וביפו": "Coffee-tour guide in Tel Aviv and Jaffa",
 "החוויה": "The experience",
 "לטעום. להריח. להבין.": "Taste. Smell. Understand.",
 "נלמד מה הופך קפה למעולה — מעבר לטעם — ואיך ריח, סביבה ואנשים מעצבים את החוויה. תטעמו סוגים שונים, כל אחד עם סיפור וקלייה אחרת, ותגלו מה מתאים בדיוק לכם.":
   "We'll look at what makes coffee excellent, beyond the taste, and how aroma, setting and people shape the experience. You'll taste different coffees, each with its own story and roast, and find what suits you best.",
 "בואו נתאם סיור": "Let's plan a tour",
 "הודעות שהגיעו לדיקלה אחרי סיורים — מצוותים, ממשפחות ומחובבי קפה.":
   "Messages Dikla received after tours, from teams, families and coffee lovers.",
 "דקלה יקרה, תודה על סיור של טעם ושל ריח. סיור שפתח לנו דלת לעולם הקפה. תודה על הידע ועל ההזדמנות להעמיק היכרות עם יפו היפה.":
   "Dear Dikla, thank you for a tour full of taste and aroma. A tour that opened a door to the world of coffee for us. Thank you for the knowledge and for the chance to know beautiful Jaffa more deeply.",
 "אחרי סיור ביפו": "After a tour in Jaffa",
 "דיקלה הדריכה את הצוות שלנו בסיור חווייתי טעים ומרתק ביפו. למדנו על קפה בהקשר התרבותי והקהילתי, גילינו אנשים מקסימים ומקומות מיוחדים וגם טעמנו מגוון סוגים. מומלץ בחום — גם לצוותים, ואפילו מתאים לאירועים משפחתיים.":
   "Dikla guided our team on a tasty and fascinating tour in Jaffa. We learned about coffee in its cultural and community context, discovered lovely people and special places, and tasted a range of coffees. Highly recommended, also for teams, and even suitable for family occasions.",
 "גיבוש צוות ביפו": "Team tour in Jaffa",
 "היה לנו מדהים ואת מקסימה, נדיבה, מרתקת ויודעת המון. כל כך נהנינו ובוודאי נספר לחברים! תודה על רשימת המקומות שתשלחי.":
   "We had an amazing time. You're lovely, generous, fascinating and know so much. We enjoyed it so much and will definitely tell our friends. Thank you for the list of places you'll send.",
 "עופרה, סיור קבוצתי": "Ofra, group tour",
 "בתור בריסטה לשעבר וחובב קפה, למדתי המון דברים חדשים — על כל התהליך עד שמגיעים לכוס הקפה, על מקומות וקהילות ששווה להכיר, כולל איפה כדאי לשבת לקפה ואיפה לקנות ציוד. דיקלה הייתה מקסימה, עם הרבה ידע, והצליחה ליצור אווירה מאוד נעימה וכיפית לאורך כל הסיור. ממליץ בחום!":
   "As a former barista and a coffee lover, I learned a lot of new things: about the whole process up to the cup, about places and communities worth knowing, including where to sit for coffee and where to buy gear. Dikla was lovely, with a lot of knowledge, and created a very pleasant and fun atmosphere throughout the tour. Highly recommended.",
 "בריסטה לשעבר, אחרי הסיור": "Former barista, after the tour",
 "דקלה תודה רבה על סיור משפחתי מרתק. תודה על הארגון והיוזמה — מפגש משפחתי מהנה.":
   "Dikla, thank you so much for a fascinating family tour. Thank you for the organization and the initiative. A lovely family gathering.",
 "סיור משפחתי": "Family tour",
 "דקלה המהממת, תודה על סיור מקצועי חווייתי ומהמם ותודה שגילית לנו מקומות חדשים ונפלאים של קפה. אין ספק שנחזור אליהם 😘":
   "Amazing Dikla, thank you for a professional, experiential and amazing tour, and thank you for showing us new and wonderful coffee places. No doubt we'll come back to them 😘",
 "אחרי הסיור": "After the tour",
 "הודעת תודה על סיור מקצועי וחווייתי, עם תמונות מהסיור": "A thank-you message about a professional, experiential tour, with photos from the tour",
 "תודה רבה על הסיור המעשיר בידע ובטעמים. חשיפה נהדרת לעומק העולם של תרבות הקפה מתוך רחובות יפו הקסומים.":
   "Thank you for a tour rich in knowledge and flavors. A great introduction to the depth of coffee culture, from the magical streets of Jaffa.",
 "ההודעות המקוריות, כפי שהגיעו בוואטסאפ:": "The original messages, as they arrived on WhatsApp (in Hebrew):",
 "מהשטח": "From the field",
 "רגעים מהסיורים": "Moments from the tours",
 "שלושה צעדים עד הקפה הראשון": "Three steps to your first coffee",
 "כותבים או מתקשרים": "Write or call",
 "וואטסאפ או טלפון ל־052-357-3404. ספרו כמה אתם ומתי נוח לכם.":
   "WhatsApp or call 052-357-3404. Tell us how many you are and when suits you.",
 "מתאימים מסלול": "We plan the route",
 "תל אביב או יפו, מספר תחנות, כשרות ואורך הסיור — לפי הקבוצה והתקציב.":
   "Tel Aviv or Jaffa, number of stops, kosher options and tour length, according to the group and the budget.",
 "נפגשים לקפה": "We meet for coffee",
 "בבוקר, בבית הקפה הראשון. מכאן זה כבר טעמים, ריחות וסיפורים.":
   "In the morning, at the first coffee shop. From there it's flavors, aromas and stories.",
 "לתיאום סיור בוואטסאפ": "Plan a tour on WhatsApp",
 "כל מה שרוצים לדעת לפני הסיור": "Everything you want to know before the tour",
 "כמה זמן זה נמשך, איפה זה מתקיים, ומה עם מי שלא שותה קפה — ריכזנו כאן את התשובות.":
   "How long it takes, where it happens, and what about people who don't drink coffee. The answers are here.",
 "כמה זמן נמשך סיור הקפה?": FAQ[0][0],
 "כ־3 שעות. אפשר להתאים סיור ארוך יותר עם נקודות עצירה וטעימות נוספות — בהתאם לתקציב שלכם.": FAQ[0][1],
 "איפה הסיור מתקיים?": FAQ[1][0],
 "במספר מוקדים בתל אביב וביפו לפי בחירתכם. אפשר לקיים אותו גם בערים גדולות אחרות כמו ירושלים וחיפה.": FAQ[1][1],
 "בכמה תחנות עוצרים?": FAQ[2][0],
 "3 נקודות קפה ו־2 נקודות לטעימות של מאפים. רוצים יותר? אפשר להוסיף תחנות עצירה וטעימה נוספות בתיאום מראש.": FAQ[2][1],
 "מה אם חלק מהמשתתפים בכלל לא שותים קפה?": FAQ[3][0],
 "הסיור מתאים לכולם! גם מי שלא שותה קפה ייהנה מהסיפורים, מהריחות ומהתרבות — וכל אחד יכול לבחור שתייה שמתאימה לו.": FAQ[3][1],
 "צריך להבין בקפה כדי ליהנות?": FAQ[4][0],
 "ממש לא. הסיור בנוי כך שגם מי שרק אוהב לשתות קפה ייהנה — וגם חובבי קפה ותיקים ובריסטות יוצאים ממנו עם ידע חדש ומקומות שלא הכירו.": FAQ[4][1],
 "מתאים למשפחות ולצוותים?": FAQ[5][0],
 "בהחלט. הסיור מתאים לזוגות, לחברות, למשפחות ולגיבושי צוותים — ומותאם לאופי ולגודל של כל קבוצה.": FAQ[5][1],
 "האם הסיור כשר?": FAQ[6][0],
 "הוא יכול להיות כשר בהתאם לבחירתכם. הקפה עצמו כשר, ובנוגע לנקודות שבהן עוצרים לאכול מאפים — הם יהיו כשרים על פי בקשתכם.": FAQ[6][1],
 "באילו שעות מתקיימים הסיורים?": FAQ[7][0],
 "בעיקר בשעות הבוקר. כדי לקיים סיור בשעות אחר הצהריים יידרשו התאמות מיוחדות.": FAQ[7][1],
 "כמה זה עולה?": FAQ[8][0],
 "המחיר נקבע לפי גודל הקבוצה, מספר התחנות ואורך הסיור. כתבו או התקשרו ונתאים יחד הצעה שמתאימה לכם.": FAQ[8][1],
 "איך מזמינים סיור?": FAQ[9][0],
 "שולחים הודעת וואטסאפ או מתקשרים ל־052-357-3404, מספרים כמה אתם, מתי ואיפה נוח לכם — ודיקלה מתאימה לכם מסלול, אורך סיור והצעת מחיר.": FAQ[9][1],
 "לזוגות, חברות, משפחות וצוותים — כתבו או התקשרו, ונמצא מועד שמתאים.":
   "For couples, friends, families and teams. Write or call, and we'll find a time that works.",
 "התקשרו עכשיו": "Call now",
 "או שלחו SMS": "or send an SMS",
 " · סיורי קפה עם דיקלה דנינו": " · Coffee tours with Dikla Danino",
 "סיורי קפה בתל אביב, יפו, ירושלים וחיפה": "Coffee tours in Tel Aviv, Jaffa, Jerusalem and Haifa",
 "אינסטגרם": "Instagram",
 "© 2026 Coffee With Me · דיקלה דנינו": "© 2026 Coffee With Me · Dikla Danino",
 "התקשרו": "Call",
 # aria-labels and alts
 "Coffee With Me — לראש העמוד": "Coffee With Me, back to top",
 "ניווט ראשי": "Main navigation",
 "פתיחת תפריט": "Open menu",
 "ניווט במובייל": "Mobile navigation",
 "פתיחה": "Opening",
 "כוס קפה עם לאטה ארט בבית קלייה — סיור קפה בתל אביב": "A cup of coffee with latte art in a roastery, a coffee tour in Tel Aviv",
 "בקצרה": "At a glance",
 "הסיור בקצרה": "The tour at a glance",
 "מגשי מאפים טריים בטעימה בסיור הקפה": "Trays of fresh pastries at a tasting on the coffee tour",
 "דיקלה דנינו עם משתתפים בסיור קפה בתל אביב": "Dikla Danino with participants on a coffee tour in Tel Aviv",
 "רקע": "Background",
 "הכנת קפה — יציקת חלב מוקצף לכוס": "Making coffee, pouring steamed milk into a cup",
 "המלצות ממשתתפים": "Reviews from participants",
 "צילומי מסך של הודעות תודה": "Screenshots of thank-you messages",
 "הודעת תודה על סיור קפה ביפו": "A thank-you message about a coffee tour in Jaffa",
 "המלצה על סיור קפה לצוותים ומשפחות": "A recommendation for a coffee tour for teams and families",
 "הודעת תודה: היה לנו מדהים, נספר לחברים": "A thank-you message: we had an amazing time, we'll tell our friends",
 "המלצה של בריסטה לשעבר על סיור הקפה": "A former barista's recommendation of the coffee tour",
 "הודעת תודה על סיור מעשיר בידע ובטעמים ביפו": "A thank-you message about a tour rich in knowledge and flavors in Jaffa",
 "הודעת תודה: הסיור היה מעניין ומהנה": "A thank-you message: the tour was interesting and fun",
 "גלריית תמונות מהסיורים": "Photo gallery from the tours",
 "משפחה בסיור קפה בין דוכני השוק בתל אביב": "A family on a coffee tour among the market stalls in Tel Aviv",
 "קפה עם לאטה ארט בצורת לב על רקע שקי פולי קפה": "Coffee with heart-shaped latte art against a background of coffee-bean sacks",
 "דיקלה מספרת לקבוצה מול בניין אבן ביפו": "Dikla talking to a group in front of a stone building in Jaffa",
 "שתי כוסות קפוצ'ינו על יוטה — טעימה בסיור": "Two cappuccinos on burlap, a tasting on the tour",
 "דיקלה דנינו עם משתתפי סיור קפה ליד מזרקה בתל אביב": "Dikla Danino with coffee-tour participants by a fountain in Tel Aviv",
 "מגש כוסות אספרסו בטעימת קפה בחנות קפה": "A tray of espresso cups at a coffee tasting in a coffee shop",
 "תמונה קבוצתית בסיום סיור קפה מול בית קפה ביפו": "A group photo at the end of a coffee tour outside a coffee shop in Jaffa",
 "קוד QR לאתר": "QR code for the site",
 "קוד QR לאתר diklacoffeeguide.com": "QR code for diklacoffeeguide.com",
 "יצירת קשר מהירה": "Quick contact",
}
missing = []
for he, en in sorted(R.items(), key=lambda kv: -len(kv[0])):
    if he not in body:
        missing.append(he)
    body = body.replace(he, en)
if missing:
    print("NOT FOUND:", file=sys.stderr)
    for m in missing:
        print("  " + m[:70], file=sys.stderr)
    sys.exit(1)

# ---------- press paragraph (needs whole-block rewrite) ----------
press_re = re.compile(r'<p class="press-mention">.*?</p>', re.S)
press_en = ('<p class="press-mention">In the press: profiled in TheMarker\'s career series "My Path", '
            'September 2026 - <a href="https://www.themarker.com/career/2026-09-24/ty-article/.premium/000001a0-ca46-d06e-afab-fbdf0e040002" '
            'target="_blank" rel="noopener noreferrer">read the interview</a></p>')
body, n = press_re.subn(press_en, body)
if n != 1:
    sys.exit("press paragraph not replaced: %d" % n)

out = new_head + body
left = sorted(set(re.findall(r'[\u0590-\u05FF]+', out)))
open(OUT, "w", encoding="utf-8").write(out)
print("wrote", OUT, len(out), "bytes")
print("remaining Hebrew tokens:", left)
