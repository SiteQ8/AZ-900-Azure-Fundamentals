#!/usr/bin/env python3
"""Build the site from content/.

The notes are Markdown, in content/ for English and content/ar/ for Arabic, and
both have the same sections in the same order. templates/page.html is the page
around them and templates/index.html is the front page, where [[one||two]] holds
a text in English and in Arabic.

    python3 build.py

It needs the markdown package.
"""
import html
import json
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
SITE = "https://siteq8.github.io/AZ-900-Azure-Fundamentals/"

# In the order they are best read. A page with a weight is a domain of the exam.
PAGES = [
    {"slug": "01-cloud-concepts", "weight": (25, 30),
     "en": ("Cloud concepts", "What cloud computing is, its benefits, the service types and deployment models, and the shared responsibility model."),
     "ar": ("مفاهيم السحابة", "الحوسبة السحابية وفوائدها وأنواع خدماتها ونماذج نشرها ونموذج المسؤولية المشتركة.")},
    {"slug": "02-architecture-services", "weight": (35, 40),
     "en": ("Azure architecture and services", "Regions and availability zones, the management hierarchy, and the compute, networking, storage and identity services."),
     "ar": ("البنية والخدمات في Azure", "المناطق ومناطق التوافر والتسلسل الإداري وخدمات الحوسبة والشبكات والتخزين والهوية.")},
    {"slug": "03-management-governance", "weight": (30, 35),
     "en": ("Management and governance", "Managing cost, governance with Policy and locks, deploying resources, and monitoring with Azure Monitor."),
     "ar": ("الإدارة والحوكمة", "إدارة التكلفة والحوكمة بـ Azure Policy والأقفال ونشر الموارد والمراقبة بـ Azure Monitor.")},
    {"slug": "labs",
     "en": ("Labs", "Seven short exercises in the Azure free account, with the clean up at the end."),
     "ar": ("المختبرات", "سبعة تمارين قصيرة في حساب Azure المجاني تنتهي بحذف ما أنشأته.")},
    {"slug": "quiz",
     "en": ("Practice quiz", "Questions in the style of the AZ-900 exam, with the reason for every answer."),
     "ar": ("الاختبار التدريبي", "أسئلة على نمط اختبار AZ-900، ومع كل إجابة سببها.")},
    {"slug": "cheat-sheet",
     "en": ("Cheat sheet", "One page to read on the morning of the AZ-900 exam."),
     "ar": ("الورقة السريعة", "صفحة واحدة تراجعها صباح اختبار AZ-900.")},
    {"slug": "exam-strategy",
     "en": ("The day of the exam", "How to read the questions, use the 45 minutes, and tell apart what people mix up."),
     "ar": ("يوم الاختبار", "كيف تقرأ الأسئلة وتوزع الوقت وتفرق بين ما يخلط الناس بينه.")},
    {"slug": "glossary",
     "en": ("Glossary", "The terms and acronyms that come up most in AZ-900, in plain words."),
     "ar": ("المصطلحات", "المصطلحات والاختصارات التي تتكرر في اختبار AZ-900 ومعانيها.")},
    {"slug": "resources",
     "en": ("Resources", "The exam page, the free learning path and practice assessment from Microsoft, and the tools used in the labs."),
     "ar": ("المصادر", "صفحة الاختبار ومسار مايكروسوفت المجاني وتقييمها التجريبي والأدوات المستخدمة في المختبرات.")},
]

AGENDA = [
    ("9:00", "Welcome, then cloud concepts, the first domain", "الترحيب ثم مفاهيم السحابة، وهي المحور الأول"),
    ("10:30", "Break", "استراحة"),
    ("10:45", "Azure architecture and services, the second domain", "البنية والخدمات في Azure، وهي المحور الثاني"),
    ("12:30", "Lunch", "الغداء"),
    ("13:30", "Management, cost and governance, the third domain", "الإدارة والتكلفة والحوكمة، وهي المحور الثالث"),
    ("15:00", "Labs in the Azure free account", "المختبرات في حساب Azure المجاني"),
    ("16:00", "Practice quiz, and advice for the day of the exam", "الاختبار التدريبي ونصائح ليوم الاختبار"),
    ("16:45", "Questions, and what to do next", "الأسئلة والخطوة التالية"),
]

WORDS = {
    "en": {"dir": "ltr", "other": "ar", "otherName": "العربية", "quiz": "Quiz", "sheet": "Cheat sheet",
           "dark": "Dark", "light": "Light", "toc": "On this page", "turn": "Other pages", "all": "All pages",
           "about": "About", "aboutLang": "", "weight": "{} to {}% of the exam", "prev": "Before it:", "next": "Next:",
           "foot": "Study material by Ali AlEnezi. Microsoft, Azure and AZ-900 are trademarks of Microsoft."},
    "ar": {"dir": "rtl", "other": "en", "otherName": "English", "quiz": "الاختبار التدريبي", "sheet": "الورقة السريعة",
           "dark": "داكن", "light": "فاتح", "toc": "في هذه الصفحة", "turn": "صفحات أخرى", "all": "كل الصفحات",
           "about": "عن الموقع", "aboutLang": "ar/", "weight": "من {} إلى {}% من الاختبار", "prev": "قبلها:", "next": "بعدها:",
           "foot": "مادة دراسية من إعداد علي العنزي، وMicrosoft وAzure وAZ-900 علامات تجارية لشركة مايكروسوفت."},
}

QUIZ = {
    "en": {"lead": "{} questions across the three domains. Choose an answer to see whether it is right and why. The pass mark here is 70%.",
           "letters": ["A", "B", "C", "D"], "at": "Question {i} of {n}", "ok": "Correct.", "no": "Not this one.",
           "next": "Next question", "end": "See the result", "score": "{s} of {n}, or {p}%",
           "pass": "That is above the pass mark.", "fail": "That is below the 70% pass mark. Read the notes again, then come back.",
           "missed": "What you missed", "again": "Start again",
           "nojs": "The quiz needs JavaScript. The questions and answers are also in"},
    "ar": {"lead": "{} سؤالا من المحاور الثلاثة، اختر إجابة لتعرف هل هي صحيحة ولماذا، ودرجة النجاح هنا 70%.",
           "letters": ["أ", "ب", "ج", "د"], "at": "السؤال {i} من {n}", "ok": "صحيح.", "no": "ليست هذه.",
           "next": "السؤال التالي", "end": "النتيجة", "score": "{s} من {n}، أي {p}%",
           "pass": "هذه فوق درجة النجاح.", "fail": "هذه دون درجة النجاح وهي 70%، فراجع الشرح ثم ارجع إلى الاختبار.",
           "missed": "ما أخطأت فيه", "again": "أعد من البداية",
           "nojs": "يحتاج الاختبار إلى JavaScript، وتجد الأسئلة وإجاباتها أيضا في"},
}


def read(slug, lang):
    return (ROOT / "content" / ("ar" if lang == "ar" else "") / f"{slug}.md").read_text(encoding="utf-8")


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def sections(slug):
    """The headings of a page in both languages, with one address for each pair."""
    en, ar = (re.findall(r"^## (.+)$", read(slug, l), re.M) for l in ("en", "ar"))
    if len(en) != len(ar):
        sys.exit(f"{slug}: {len(en)} sections in English and {len(ar)} in Arabic")
    return [(slugify(a), a, b) for a, b in zip(en, ar)]


def questions(lang):
    """A heading is the question, [x] marks the right answer, and > gives the reason."""
    out = []
    for line in read("quiz", lang).splitlines():
        if line.startswith("## "):
            out.append({"q": line[3:].strip(), "opts": [], "why": ""})
        elif m := re.match(r"- \[([ x])\] (.+)", line):
            out[-1]["opts"].append({"t": m[2].strip(), "c": m[1] == "x"})
        elif line.startswith("> "):
            out[-1]["why"] = line[2:].strip()
    for q in out:
        if sum(o["c"] for o in q["opts"]) != 1 or not q["why"]:
            sys.exit(f"quiz ({lang}): one right answer and a reason are needed in: {q['q']}")
    return out


def both(text):
    return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r'<span data-l="en" lang="en">\1</span><span data-l="ar" lang="ar">\2</span>', text, flags=re.S)


def fill(name, **values):
    page = (ROOT / "templates" / name).read_text(encoding="utf-8")
    for key, value in values.items():
        if value == "":
            page = re.sub(r"[ \t]*{{" + key + r"}}\n", "", page)
        page = page.replace("{{" + key + "}}", str(value))
    if left := re.findall(r"{{\w+}}", page):
        sys.exit(f"{name}: nothing to put in {left}")
    return page


def body(slug, lang):
    """The notes as HTML, and the opening paragraph, which goes into the header."""
    text = markdown.markdown(read(slug, lang), extensions=["tables", "fenced_code", "sane_lists"])
    lead = ""
    if m := re.match(r"<blockquote>\s*(<p>.*?</p>)\s*</blockquote>\s*", text, re.S):
        lead, text = m[1], text[m.end():]
    ids = iter(sections(slug))
    text = re.sub(r"<h2>", lambda _: f'<h2 id="{next(ids)[0]}">', text)
    text = re.sub(r'(?<=[ >])(https://[^\s<]+)', r'<a href="\1" rel="noopener" dir="ltr">\1</a>', text)
    return lead, text.replace("<table>", '<div class="wide"><table>').replace("</table>", "</table></div>")


def quiz_body(lang):
    data, words = questions(lang), QUIZ[lang]
    payload = json.dumps({"words": words, "questions": data}, ensure_ascii=False).replace("</", "<\\/")
    return (f'<p>{words["lead"].format(len(data))}</p>',
            f'<div id="quiz" class="quiz"></div>\n<noscript><p>{words["nojs"]} <a href="quiz.md">quiz.md</a></p></noscript>\n'
            f'<script id="quiz-data" type="application/json">{payload}</script>')


def build_page(i, lang):
    page, words = PAGES[i], WORDS[lang]
    slug, (title, desc) = page["slug"], page[lang]
    lead, text = quiz_body(lang) if slug == "quiz" else body(slug, lang)
    layout = {"quiz": "one", "cheat-sheet": "sheet", "glossary": "terms"}.get(slug, "side")
    toc = ""
    if layout == "side":
        links = "".join(f'<li><a href="#{s}">{html.escape(b if lang == "ar" else a)}</a></li>' for s, a, b in sections(slug))
        toc = f'<details class="toc"><summary>{words["toc"]}</summary><ul>{links}</ul></details>'

    def turn(j, kind):
        if not 0 <= j < len(PAGES):
            return ""
        return f'<p class="{kind}">{words[kind]} <a href="{PAGES[j]["slug"]}.html">{PAGES[j][lang][0]}</a></p>'

    ar = lang == "ar"
    here, there = (f"content/{'ar/' if a else ''}{slug}.html" for a in (ar, not ar))
    values = dict(words, lang=lang, title=html.escape(title), desc=html.escape(desc), site=SITE, here=here, there=there,
                  root="../../" if ar else "../", switch=f"../{slug}.html" if ar else f"ar/{slug}.html",
                  layout=layout, lead=lead, body=text, toc=toc, prev=turn(i - 1, "prev"), next=turn(i + 1, "next"),
                  weight=f'<p class="wt">{words["weight"].format(*page["weight"])}</p>' if "weight" in page else "")
    (ROOT / here).write_text(fill("page.html", **values), encoding="utf-8")


def build_index():
    parts = []
    for page in (p for p in PAGES if "weight" in p):
        slug, (low, high) = page["slug"], page["weight"]
        link = f'href="content/{slug}.html{{0}}" data-ar="content/ar/{slug}.html{{0}}"'
        items = "".join(f'<li><a {link.format("#" + s)}>[[{html.escape(a)}||{html.escape(b)}]]</a></li>' for s, a, b in sections(slug))
        parts.append(f'      <div class="part" style="--w:{(low + high) / 2}"><i></i><h3><a {link.format("")}>[[{page["en"][0]}||{page["ar"][0]}]]</a></h3>'
                     f'<p class="wt">[[{WORDS["en"]["weight"].format(low, high)}||{WORDS["ar"]["weight"].format(low, high)}]]</p><ul>{items}</ul></div>')
    rows = [f"      <tr><th scope=\"row\">{t}</th><td>[[{a}||{b}]]</td></tr>" for t, a, b in AGENDA]
    page = fill("index.html", site=SITE, domains="\n".join(parts), agenda="\n".join(rows),
                questions=len(questions("en")), terms=len(re.findall(r"^- ", read("glossary", "en"), re.M)))
    (ROOT / "index.html").write_text(both(page), encoding="utf-8")


def main():
    if len(questions("en")) != len(questions("ar")):
        sys.exit("the two quizzes differ in length")
    for lang in ("en", "ar"):
        for i in range(len(PAGES)):
            build_page(i, lang)
    build_index()
    print(f"index.html and {len(PAGES)} pages in each language, {len(questions('en'))} questions")


if __name__ == "__main__":
    main()
