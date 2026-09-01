#!/usr/bin/env python3
"""Build the AZ-900 student site from content/.

Renders the domain notes, cheat sheet, labs, glossary, and resources into a clean
professional study site, builds the landing with an exam facts strip and a training
agenda, and generates an interactive multiple choice practice quiz. Markdown is the
source of truth, and the shared behavior in app.js is inlined into every page.

    python3 build.py
"""
import html
import json
import os
import re

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "SiteQ8/AZ-900-Azure-Fundamentals"
COURSE = "AZ-900: Microsoft Azure Fundamentals"
INSTRUCTOR = "Ali AlEnezi"
DATE = "September 03, 2026"

PAGES = [
    {"slug": "01-cloud-concepts", "file": "01-cloud-concepts.md", "icon": "\u2601\uFE0F",
     "title": "Domain 1: Cloud Concepts", "weight": "25 to 30%", "color": "#0078D4", "kind": "module",
     "desc": "Cloud computing, the benefits of the cloud, service types (IaaS, PaaS, SaaS), deployment models, and the shared responsibility model."},
    {"slug": "02-architecture-services", "file": "02-architecture-services.md", "icon": "\U0001F3D7\uFE0F",
     "title": "Domain 2: Architecture and Services", "weight": "35 to 40%", "color": "#6b4fc9", "kind": "module",
     "desc": "Regions and availability zones, the management hierarchy and Resource Manager, and compute, networking, storage, and identity services."},
    {"slug": "03-management-governance", "file": "03-management-governance.md", "icon": "\u2699\uFE0F",
     "title": "Domain 3: Management and Governance", "weight": "30 to 35%", "color": "#0b8a6b", "kind": "module",
     "desc": "Managing cost, governance and compliance with Policy and locks, deploying and managing resources, and monitoring with Azure Monitor."},
    {"slug": "cheat-sheet", "file": "cheat-sheet.md", "icon": "\U0001F4DD",
     "title": "Cheat Sheet", "color": "#d9791f", "kind": "doc",
     "desc": "A one page memory refresher covering every domain. Skim it the morning of the exam."},
    {"slug": "exam-strategy", "file": "exam-strategy.md", "icon": "\U0001F9ED",
     "title": "Exam Day Strategy", "color": "#ca8a04", "kind": "doc",
     "desc": "How to read the questions, manage the 45 minutes, avoid the common traps, and what to do the day before and the day of."},
    {"slug": "labs", "file": "labs.md", "icon": "\U0001F9EA",
     "title": "Hands on Labs", "color": "#0ea5b7", "kind": "doc",
     "desc": "Seven short exercises in the Azure free account that make the concepts real, with clean up so you are not charged."},
    {"slug": "quiz", "file": "quiz.md", "icon": "\U0001F3AF",
     "title": "Practice Quiz", "color": "#e11d48", "kind": "quiz",
     "desc": "Sixty exam style questions across the three domains, with an explanation for every answer and a score at the end."},
    {"slug": "glossary", "file": "glossary.md", "icon": "\U0001F4D6",
     "title": "Glossary", "color": "#64748b", "kind": "doc",
     "desc": "The acronyms and terms that show up most on AZ-900, in plain language."},
    {"slug": "resources", "file": "resources.md", "icon": "\U0001F517",
     "title": "Resources", "color": "#0891b2", "kind": "doc",
     "desc": "The official Microsoft learning path, exam page, free practice assessment, and hands on tools."},
]

AGENDA = [
    ("9:00", "Welcome, and why the cloud (Domain 1: Cloud Concepts)"),
    ("10:30", "Break"),
    ("10:45", "Azure architecture and core services (Domain 2)"),
    ("12:30", "Lunch"),
    ("13:30", "Management, cost, and governance (Domain 3)"),
    ("15:00", "Hands on labs in the Azure free account"),
    ("16:00", "Practice quiz and exam day tips"),
    ("16:45", "Questions, answers, and next steps"),
]

FACTS = [(3, "Domains"), (700, "Score to pass, of 1000"), (45, "Minutes, about"),
         (50, "Questions, about"), (99, "USD to sit the exam")]

AR = {
    "01-cloud-concepts": ("مفاهيم السحابة", "الحوسبة السحابية وفوائدها، وأنواع الخدمات ونماذج النشر، ونموذج المسؤولية المشتركة."),
    "02-architecture-services": ("البنية والخدمات في Azure", "المناطق ومناطق التوافر، والتسلسل الإداري، وخدمات الحوسبة والشبكات والتخزين والهوية."),
    "03-management-governance": ("الإدارة والحوكمة", "إدارة التكلفة، والحوكمة بـ Policy والأقفال، ونشر الموارد، والمراقبة بـ Azure Monitor."),
    "cheat-sheet": ("المرجع السريع", "مراجعة سريعة من صفحة واحدة تغطي كل النطاقات، اقرأها صباح الاختبار."),
    "labs": ("المختبرات العملية", "سبعة تمارين قصيرة في الحساب المجاني تجعل المفاهيم ملموسة، مع تنظيف في النهاية كي لا تُحاسب."),
    "exam-strategy": ("استراتيجية يوم الاختبار", "كيف تقرأ الأسئلة وتدير الدقائق الخمس والأربعين وتتجنب الفخاخ الشائعة، وماذا تفعل قبل الموعد وبعده."),
    "quiz": ("اختبار تدريبي بالعربية", "25 سؤالًا بنمط الاختبار عبر النطاقات الثلاثة، مع شرح لكل إجابة ونتيجة في النهاية."),
    "glossary": ("مسرد المصطلحات", "الاختصارات كما ستراها في الاختبار بالإنجليزية، ومعها الشرح المختصر بالعربية."),
    "resources": ("المصادر", "مسار Microsoft الرسمي وصفحة الاختبار والتقييم التجريبي المجاني وأدوات التجربة العملية."),
}

CHROME = ('<div class="progress" id="progress"></div>\n'
          '<button class="totop" id="totop" aria-label="Back to top">\u2191</button>\n')
THEME_INIT = "<script>(function(){try{var t=localStorage.getItem('az900-theme');if(t)document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>\n"


def esc(s):
    return html.escape(str(s))


def head(title, desc, css, rtl=False):
    arfont = ('<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">\n') if rtl else ""
    htmlopen = '<html lang="ar" dir="rtl">' if rtl else '<html lang="en">'
    return (
        '<!doctype html>\n' + htmlopen + '<head>\n'
        '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        + THEME_INIT +
        '<title>' + esc(title) + '</title>\n'
        '<meta name="description" content="' + esc(desc) + '">\n'
        '<meta property="og:title" content="' + esc(title) + '">\n'
        '<meta property="og:description" content="' + esc(desc) + '">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:image" content="https://siteq8.github.io/AZ-900-Azure-Fundamentals/og.png">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:image" content="https://siteq8.github.io/AZ-900-Azure-Fundamentals/og.png">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">\n'
        + arfont +
        '<link rel="stylesheet" href="' + css + '">\n'
        '</head>\n<body>\n' + CHROME
    )


def nav(home, links):
    ln = "".join('<a href="' + href + '">' + esc(text) + "</a>" for text, href in links)
    return ('<nav class="nav"><div class="wrap navrow">'
            '<a class="brand" href="' + home + '"><span class="mark">AZ-900</span>'
            '<span class="bt">Azure Fundamentals</span></a>'
            '<div class="navlinks">' + ln
            + '<button class="theme-toggle" id="theme-toggle" aria-label="Toggle theme">\U0001F319</button>'
            "</div></div></nav>\n")


def site_footer():
    js = open(os.path.join(HERE, "app.js"), encoding="utf-8").read()
    return ('<footer class="foot"><div class="wrap footin">'
            '<span>' + esc(COURSE) + '. Study material, open source.</span>'
            '<span>By <a href="https://github.com/SiteQ8">' + esc(INSTRUCTOR) + '</a> &middot; '
            '<a href="https://github.com/' + REPO + '">GitHub</a></span>'
            "</div></footer>\n<script>" + js + "</script>\n")


def md_body(path):
    text = open(path, encoding="utf-8").read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    body = body.replace("<h2>", '<h2 class="reveal">')
    body = body.replace("<table>", '<div class="tablewrap reveal"><table>').replace("</table>", "</table></div>")
    body = body.replace("<blockquote>", '<blockquote class="reveal">')
    return body


def page_footer(home="../", label="Back to all sections", arrow="&larr;"):
    return '<div class="pagefoot"><a href="' + home + '">' + arrow + ' ' + label + '</a></div>\n'


def build_page(page):
    out = head(page["title"] + " | " + COURSE, page["desc"], "../style.css")
    out += nav("../", [("Home", "../"), ("Quiz", "quiz.html"), ("Cheat sheet", "cheat-sheet.html")])
    out += '<main class="wrap prose" style="--cat:' + page["color"] + '">\n'
    badge = '<span class="wbadge">' + page["weight"] + " of the exam</span>" if page.get("weight") else ""
    out += '<div class="phead"><span class="pico">' + page["icon"] + "</span><h1>" + esc(page["title"]) + "</h1></div>\n"
    if badge:
        out += badge + "\n"
    if page["slug"] in AR:
        out += '<a class="langswitch" href="ar/' + page["slug"] + '.html">العربية</a>\n' 
    out += md_body(os.path.join(HERE, "content", page["file"])) + "\n"
    out += page_footer()
    out += "</main>\n" + site_footer() + "</body></html>\n"
    with open(os.path.join(HERE, "content", page["slug"] + ".html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def parse_quiz(relpath="quiz.md"):
    text = open(os.path.join(HERE, "content", relpath), encoding="utf-8").read()
    questions = []
    cur = None
    for line in text.splitlines():
        if line.startswith("## "):
            cur = {"q": line[3:].strip(), "opts": [], "why": ""}
            questions.append(cur)
        elif cur is not None and re.match(r"^\s*-\s*\[[ xX]\]", line):
            correct = "[x]" in line.lower()
            t = re.sub(r"^\s*-\s*\[[ xX]\]\s*", "", line).strip()
            cur["opts"].append({"t": t, "c": correct})
        elif cur is not None and line.startswith("> "):
            cur["why"] = line[2:].strip()
    return questions


def build_quiz(page):
    data = parse_quiz()
    out = head("Practice Quiz | " + COURSE, page["desc"], "../style.css")
    out += nav("../", [("Home", "../"), ("Cheat sheet", "cheat-sheet.html"), ("Resources", "resources.html")])
    out += '<main class="wrap prose quiz-page" style="--cat:#e11d48">\n'
    out += '<div class="phead"><span class="pico">\U0001F3AF</span><h1>Practice Quiz</h1></div>\n'
    out += '<a class="langswitch" href="ar/quiz.html">العربية</a>\n'
    out += ('<p class="quiz-intro">' + str(len(data)) + ' exam style questions across the three domains. '
            'Pick an answer to see whether it is right and why, then move to the next. '
            'Aim for 70 percent or more, the exam pass mark.</p>\n')
    out += '<div id="quiz">\n'
    out += '<div id="q-progwrap"><div class="q-progbar"><span id="q-bar"></span></div><span id="q-prog"></span></div>\n'
    out += '<div id="q-card" class="q-card"><div id="q-text" class="q-text"></div>'
    out += '<div id="q-opts" class="q-opts"></div>'
    out += '<div id="q-fb" class="q-fb"></div>'
    out += '<button id="q-next" class="q-next"></button></div>\n'
    out += '<div id="q-result" class="q-result"></div>\n'
    out += '<script id="quiz-data" type="application/json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"
    out += page_footer()
    out += "</main>\n" + site_footer() + "</body></html>\n"
    with open(os.path.join(HERE, "content", "quiz.html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def build_ar_page(slug):
    pg = next(p for p in PAGES if p["slug"] == slug)
    ar_title, ar_desc = AR[slug]
    out = head(ar_title + " | " + COURSE, ar_desc, "../../style.css", rtl=True)
    out += nav("../../", [("الرئيسية", "../../"), ("الاختبار", "../quiz.html")])
    out += '<main class="wrap prose" style="--cat:' + pg["color"] + '">\n'
    out += '<div class="phead"><span class="pico">' + pg["icon"] + "</span><h1>" + esc(ar_title) + "</h1></div>\n"
    out += '<a class="langswitch" href="../' + slug + '.html">English</a>\n'
    out += md_body(os.path.join(HERE, "content", "ar", slug + ".md")) + "\n"
    out += page_footer("../../", "العودة إلى كل الأقسام", "&rarr;")
    out += "</main>\n" + site_footer() + "</body></html>\n"
    with open(os.path.join(HERE, "content", "ar", slug + ".html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def build_ar_quiz():
    data = parse_quiz("ar/quiz.md")
    ar_title, ar_desc = AR["quiz"]
    i18n = {"letters": ["\u0623", "\u0628", "\u062c", "\u062f", "\u0647\u0640", "\u0648"],
            "prog": "السؤال {i} من {n}", "ok": "إجابة صحيحة.", "no": "ليست صحيحة.",
            "next": "السؤال التالي", "res": "شاهد نتيجتك",
            "pass": "هذه درجة نجاح، أنت جاهز فواصل على هذا المستوى.",
            "fail": "أقل من حد النجاح 70 بالمئة، راجع الملاحظات وحاول مجددًا.",
            "retry": "أعد المحاولة"}
    out = head(ar_title + " | " + COURSE, ar_desc, "../../style.css", rtl=True)
    out += nav("../../", [("الرئيسية", "../../"), ("الملاحظات", "01-cloud-concepts.html")])
    out += '<main class="wrap prose quiz-page" style="--cat:#e11d48">\n'
    out += '<div class="phead"><span class="pico">\U0001F3AF</span><h1>' + esc(ar_title) + "</h1></div>\n"
    out += '<a class="langswitch" href="../quiz.html">English</a>\n'
    out += '<p class="quiz-intro">' + str(len(data)) + ' سؤالًا بنمط الاختبار عبر النطاقات الثلاثة، اختر إجابة لترى صحتها وسببها ثم انتقل إلى التالي، واستهدف 70 بالمئة فأكثر وهو حد النجاح.</p>\n'
    out += '<div id="quiz">\n'
    out += '<div id="q-progwrap"><div class="q-progbar"><span id="q-bar"></span></div><span id="q-prog"></span></div>\n'
    out += '<div id="q-card" class="q-card"><div id="q-text" class="q-text"></div>'
    out += '<div id="q-opts" class="q-opts"></div>'
    out += '<div id="q-fb" class="q-fb"></div>'
    out += '<button id="q-next" class="q-next"></button></div>\n'
    out += '<div id="q-result" class="q-result"></div>\n'
    out += '<script id="quiz-i18n" type="application/json">' + json.dumps(i18n, ensure_ascii=False) + "</script>\n"
    out += '<script id="quiz-data" type="application/json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"
    out += page_footer("../../", "العودة إلى كل الأقسام", "&rarr;")
    out += "</main>\n" + site_footer() + "</body></html>\n"
    with open(os.path.join(HERE, "content", "ar", "quiz.html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def build_index():
    desc = ("Student resource for " + COURSE + ", a training by " + INSTRUCTOR + " on " + DATE
            + ". Complete study notes for all three exam domains, a cheat sheet, hands on labs, a glossary, an interactive practice quiz, and official resources.")
    modules = [p for p in PAGES if p.get("kind") == "module"]
    aids = [p for p in PAGES if p.get("kind") != "module"]

    out = head(COURSE + " | Student Resource", desc, "style.css")
    out += nav("./", [("Modules", "#modules"), ("Quiz", "content/quiz.html"), ("Agenda", "#agenda")])
    out += '<main class="wrap">\n<header class="hero">\n'
    out += '<span class="kicker">Microsoft Certified Fundamentals</span>\n'
    out += '<h1 class="htitle">' + esc(COURSE) + "</h1>\n"
    out += ('<p class="lede">A complete, free student resource for the AZ-900 exam. '
            'Study notes for every domain, hands on labs, a glossary, an interactive practice quiz, and the official resources, in one place.</p>\n')
    out += ('<div class="meta"><span class="mpill">\U0001F468\u200D\U0001F3EB Instructor: <b>' + esc(INSTRUCTOR) + '</b></span>'
            '<span class="mpill">\U0001F4C5 Training: <b>' + esc(DATE) + '</b></span></div>\n')
    out += '<div class="cta"><a class="btn btn-primary" href="#modules">Start studying &darr;</a>'
    out += '<a class="btn btn-ghost" href="content/quiz.html">Take the practice quiz</a>'
    out += '<a class="btn btn-ghost" href="AZ-900-Quick-Reference.pdf">\U0001F4C4 Printable one page PDF</a></div>\n'
    out += "</header>\n"
    # exam facts strip
    out += '<div class="facts reveal">'
    for c, lbl in FACTS:
        out += ('<div class="fact"><div class="fnum" data-count="' + str(c) + '">' + str(c) + "</div>"
                '<div class="flbl">' + lbl + "</div></div>")
    out += "</div>\n"
    out += '<p class="facts-note">No prerequisites, and no hands on labs in the exam itself. Just conceptual knowledge, which this resource covers end to end.</p>\n'
    # modules
    out += '<section id="modules"><div class="sec-head"><h2>Course modules</h2><p>The three exam domains, weighted by how much of the exam they represent. Study them in order.</p></div>\n'
    out += '<div class="cards">\n'
    for p in modules:
        out += ('<a class="card module reveal" style="--cat:' + p["color"] + '" href="content/' + p["slug"] + '.html">'
                '<div class="ctop"><span class="chip">' + p["icon"] + "</span>"
                '<span class="wtag">' + p["weight"] + "</span></div>"
                "<h3>" + esc(p["title"]) + "</h3><p>" + esc(p["desc"]) + "</p>"
                '<span class="go">Open notes &rarr;</span></a>\n')
    out += "</div></section>\n"
    # study aids
    out += '<section><div class="sec-head"><h2>Study and practice</h2><p>Everything else you need to prepare and to test yourself.</p></div>\n'
    out += '<div class="cards">\n'
    for p in aids:
        extra = " quizcard" if p.get("kind") == "quiz" else ""
        pill = '<span class="tagpill">Interactive</span>' if p.get("kind") == "quiz" else ""
        out += ('<a class="card reveal' + extra + '" style="--cat:' + p["color"] + '" href="content/' + p["slug"] + '.html">'
                '<span class="chip">' + p["icon"] + "</span>"
                "<h3>" + pill + esc(p["title"]) + "</h3><p>" + esc(p["desc"]) + "</p>"
                '<span class="go">Open &rarr;</span></a>\n')
    out += "</div></section>\n"
    # agenda
    out += '<section id="arabic"><div class="sec-head"><h2>Arabic study notes</h2><p>The core domain notes in Arabic, for Arabic speaking students. \u0627\u0644\u0645\u0644\u0627\u062d\u0638\u0627\u062a \u0627\u0644\u0623\u0633\u0627\u0633\u064a\u0629 \u0628\u0627\u0644\u0639\u0631\u0628\u064a\u0629. &middot; <a href="AZ-900-Quick-Reference-AR.pdf">\u0627\u0644\u0645\u0631\u062c\u0639 \u0627\u0644\u0633\u0631\u064a\u0639 \u0644\u0644\u0637\u0628\u0627\u0639\u0629 PDF</a></p></div>\n'
    out += '<div class="cards">\n'
    for slug in AR:
        apg = next(p for p in PAGES if p["slug"] == slug)
        at, ad = AR[slug]
        out += ('<a class="card reveal" dir="rtl" style="--cat:' + apg["color"] + '" href="content/ar/' + slug + '.html">'
                '<span class="chip">' + apg["icon"] + "</span>"
                "<h3>" + esc(at) + "</h3><p>" + esc(ad) + "</p>"
                '<span class="go">افتح الملاحظات &larr;</span></a>\n')
    out += "</div></section>\n"
    out += '<section id="agenda"><div class="sec-head"><h2>Training agenda</h2><p>A suggested plan for the session on ' + esc(DATE) + '. Times are a guide.</p></div>\n'
    out += '<div class="agenda reveal">\n'
    for t, act in AGENDA:
        out += '<div class="ag-row"><span class="ag-time">' + esc(t) + '</span><span class="ag-line"></span><span class="ag-act">' + esc(act) + "</span></div>\n"
    out += "</div></section>\n"
    out += "</main>\n" + site_footer() + "</body></html>\n"
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(out)


def build():
    for p in PAGES:
        if p.get("kind") == "quiz":
            build_quiz(p)
        else:
            build_page(p)
    for slug in AR:
        if slug == "quiz":
            build_ar_quiz()
        else:
            build_ar_page(slug)
    build_index()
    print("built index.html and", len(PAGES), "pages,", len(parse_quiz()), "quiz questions")


if __name__ == "__main__":
    build()
