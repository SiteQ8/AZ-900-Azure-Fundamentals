# AZ-900: Microsoft Azure Fundamentals, Student Resource

A complete, free study resource for the **AZ-900** exam, built for a training by **Ali AlEnezi** on **September 03, 2026**.

**Study online: https://siteq8.github.io/AZ-900-Azure-Fundamentals/**

## What is inside

- **Domain notes** for all three exam areas:
  - Domain 1: Cloud Concepts (25 to 30%)
  - Domain 2: Azure Architecture and Services (35 to 40%)
  - Domain 3: Azure Management and Governance (30 to 35%)
- **Cheat sheet**, a one page memory refresher for exam day.
- **Hands on labs**, seven short exercises in the Azure free account.
- **Practice quiz**, 25 interactive exam style questions with explanations.
- **Glossary** of the acronyms and terms that matter.
- **Resources**, the official Microsoft learning path, exam page, and free practice assessment.

## Exam facts

| | |
|---|---|
| Domains | 3 |
| Pass score | 700 out of 1000 |
| Length | about 45 minutes, roughly 40 to 60 questions |
| Cost | 99 USD in the United States, varies by country |
| Prerequisites | none, and no hands on labs in the exam |

Always confirm current details on the [official exam page](https://learn.microsoft.com/credentials/certifications/exams/az-900/).

## How to use it

1. Read the three domain notes in order, they build on each other.
2. Do the labs to make the concepts real.
3. Take the quiz, then Microsoft's official practice assessment, until you pass comfortably.
4. Skim the cheat sheet the morning of the exam.

The site has a light and a dark theme, a reading progress bar, and an interactive quiz.

## How it is built

Every page is written in Markdown in [`content/`](content/). A small generator, [`build.py`](build.py), renders the notes (with tables), builds the landing and the agenda, and generates the quiz. Shared behavior lives in [`app.js`](app.js).

```
pip install markdown
python3 build.py
```

Zero framework. The only build dependency is the `markdown` package.

## License

MIT. Study material for educational use. Microsoft, Azure, and AZ-900 are trademarks of Microsoft.
