<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="AZ-900">
  </picture>
</p>
<!-- /logo -->

# AZ-900

A study site for AZ-900, the Microsoft Azure Fundamentals exam, in English and Arabic. It has notes on the three domains, seven labs, a practice quiz of 60 questions, a cheat sheet, advice for the day of the exam and a glossary. It was prepared for a one-day course on 3 September 2026.

Open it at https://siteq8.github.io/AZ-900-Azure-Fundamentals/.

![The front page of the AZ-900 site](about/shot-en.webp)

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
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

AZ-900 is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). The names of Azure services change over time, as Azure Active Directory became Microsoft Entra ID. When the book names one of them, it takes the current name from here. It adds:

- How Microsoft Entra ID differs from Active Directory Domain Services, and where MFA, conditional access and roles fit (chapter 6, Identity, Access and National Digital Identity)
- The Azure services that carry out cloud controls, such as Azure Policy, resource locks and private endpoints (chapter 8, Network and Cloud Security, Residency and Sovereignty)
- Seven labs on a free account for someone entering the field (chapter 21, People, Culture and Workforce)

The [About page](https://siteq8.github.io/AZ-900-Azure-Fundamentals/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

موقع للاستعداد لاختبار AZ-900 بالعربية والإنجليزية، فيه شرح للمحاور الثلاثة وسبعة مختبرات واختبار تدريبي من 60 سؤالا، وهو لمن يبدأ في الحوسبة السحابية.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

تتغير أسماء خدمات Azure مع الوقت، فقد صار اسم Azure Active Directory مثلا Microsoft Entra ID، فإذا ذكر الكتاب خدمة منها أخذ اسمها الحالي من هذا الموقع.

- الفرق بين Microsoft Entra ID وActive Directory Domain Services، وموضع المصادقة متعددة العوامل والوصول المشروط والأدوار (الفصل 6، الهوية والمصادقة وإدارة الصلاحيات)
- خدمات Azure التي تنفذ ضوابط السحابة، مثل Azure Policy وأقفال الموارد ونقاط الاتصال الخاصة (الفصل 10، أمن الحوسبة السحابية)
- سبعة مختبرات على حساب مجاني لمن يبدأ في المجال (الفصل 19، المسيرة المهنية في أمن المعلومات)

في [صفحة عن الأداة](https://siteq8.github.io/AZ-900-Azure-Fundamentals/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## License

MIT. Microsoft, Azure and AZ-900 are trademarks of Microsoft.
