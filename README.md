# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> AZ-900

<!-- film -->
![Ten seconds of the AZ-900 course: the table of the shared responsibility model, a wrong answer in the practice quiz with its reason, then a right one](about/flow.gif)

Start with the cloud: notes, labs and a practice exam.

**[Open it](https://siteq8.github.io/AZ-900-Azure-Fundamentals/)** | [How it works](https://siteq8.github.io/AZ-900-Azure-Fundamentals/about/) | [بالعربية](#بالعربية)
<!-- /film -->

A study site for AZ-900, the Microsoft Azure Fundamentals exam, in English and Arabic. It has notes on the three domains, seven labs, a practice quiz of 60 questions, a cheat sheet, advice for the day of the exam and a glossary. It was prepared for a one-day course on 3 September 2026.

## The exam

| Domain | Share of the exam |
| --- | --- |
| Cloud concepts | 25 to 30% |
| Azure architecture and services | 35 to 40% |
| Management and governance | 30 to 35% |

You have 45 minutes for what is usually 40 to 60 questions, and the pass mark is 700 out of 1000. The fee depends on the country you take it in and is 99 USD in the United States. There are no prerequisites and no hands-on labs.

The notes follow the [skills measured](https://learn.microsoft.com/credentials/certifications/resources/study-guides/az-900) as Microsoft published them on 20 July 2026. Check the [official exam page](https://learn.microsoft.com/credentials/certifications/exams/az-900/) before you book, because Microsoft changes these details.

## The order to study in

1. Read the three domains in order. Each one builds on the one before.
2. Do the labs in the Azure free account, and delete what you created at the end.
3. Take the quiz, then Microsoft's own practice assessment, until you pass both comfortably.
4. Read the cheat sheet on the morning of the exam. It is also a one-page PDF, in [English](AZ-900-Quick-Reference.pdf) and [Arabic](AZ-900-Quick-Reference-AR.pdf).

The quiz shuffles the options each time, explains every answer, and lists at the end what you missed.

## Changing the content

The notes are Markdown files in `content/` for English and `content/ar/` for Arabic. Both have the same sections in the same order, and the build stops when they do not. In `quiz.md` a heading is the question, `[x]` marks the right answer and the line that starts with `>` gives the reason.

```
pip install markdown
python3 build.py
```

`templates/` holds the two page layouts. The PDFs are the cheat sheet pages printed from a browser on A4.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Chapter 8 of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), takes from here the Azure services that carry out cloud controls, such as Azure Policy and resource locks. Chapter 6 takes the difference between Microsoft Entra ID and Active Directory, and chapter 21 sends newcomers to the seven labs.

AZ-900 is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
![عشر ثوان من دورة AZ-900، جدول المسؤولية المشتركة ثم إجابة خاطئة في الاختبار التدريبي وسببها ثم إجابة صحيحة](about/flow-ar.gif)

بدايتك مع السحابة، شرح ومختبرات واختبار تدريبي.

**[افتحها](https://siteq8.github.io/AZ-900-Azure-Fundamentals/)** | [شرحها](https://siteq8.github.io/AZ-900-Azure-Fundamentals/about/ar/)
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

يأخذ الفصل العاشر من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) من هنا خدمات Azure التي تنفذ ضوابط السحابة مثل Azure Policy وأقفال الموارد، ويأخذ الفصل السادس الفرق بين Microsoft Entra ID وActive Directory، ويدل الفصل التاسع عشر من يبدأ في المجال على المختبرات السبعة.

&rlm;AZ-900 من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT. Microsoft, Azure and AZ-900 are trademarks of Microsoft.
