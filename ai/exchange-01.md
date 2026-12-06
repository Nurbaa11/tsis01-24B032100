---
id: 1
date: 2026-12-06
tool: Claude Code (CLI, Windows terminal)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

I gave Claude Code the TSIS #01 task PDF, the submission guide PDF, the
course template ZIP and screenshots of the Teams assignment and the
Microsoft Forms questions, and asked it to carry out TSIS #01.

## Exact prompt

```
[Image #2] [Image #3] [Image #4] "C:\Users\nurrr\Downloads\TSIS #01 Submission Guide 1.pdf" "C:\Users\nurrr\Downloads\Lesson 14 - Software Engineering - TSIS 01.pdf" "C:\Users\nurrr\Downloads\tsis01-template 1.zip"

клауд осыны орындау қажет
```

(Translation of the last line: "Claude, this needs to be done.")

## Complete response

The agent read both PDFs and extracted the template. Its visible answer,
before asking structured questions, was:

```
Тапсырма өте үлкен: үш тілді жеке сайт, InfinityFree-ге жариялау және
толық құжаттама керек, мерзімі бүгін 23:59. Алдымен уақытты тексеріп,
шаблонды бөлек қалтаға ашамын.
...
Шаблон оқылды, уақыт шамамен 4 сағат. Сайт мазмұны сіз туралы шынайы
болуы керек, оны мен ойдан шығара алмаймын. Бірнеше нақты дерек сұраймын.
Жауапты «Other» өрісіне қысқа жазыңыз. Жазбағаныңызды сайтқа қоспаймын.
```

It then asked four questions:

1. My major and year at KBTU and my previous school.
2. Hobbies, achievements and extracurricular activities ("if none, I will not invent them").
3. Completed subjects and future plans.
4. How to handle hosting: the agent stated that it cannot create accounts in my name. It proposed that I create the InfinityFree account and subdomain and an empty public GitHub repository `tsis01-24B032100` myself.

After my answers it wrote:

```
Жауаптарыңыздың өзі келмеді («Жазамын» таңдалды, бірақ мәтін жоқ).
Деректерді осы чатқа жаза беріңіз, мен жұмыс істеп жатқанда да хабарлама
жіберуге болады: 1) KBTU мамандығы мен курсыңыз, бітірген мектебіңіз
(аты, қаласы). 2) Хобби, жетістіктер, сабақтан тыс іс-шаралар.
3) Бітірген пәндер мен болашақ жоспар. 4) Байланыс үшін жария ете
алатын email немесе GitHub сілтемесі (телефон/мекенжай жазбаңыз).
Сонымен қатар InfinityFree аккаунтын ашып (тегін субдомен, мысалы
24b032100), GitHub-та бос public tsis01-24B032100 репосын ашыңыз.
Осы аралықта мен репозиторий құрылымын, сайттың кодын, құжаттар мен
диаграммаларды дайындаймын.
```

Its plan, as executed and visible in the commit history:

1. Repository from the course template.
2. T1 requirements.
3. T3 design and diagrams.
4. The exact initial prompt sent to a separate coding agent.
5. Browser tests.
6. The rest of the work.

## Output used

* The work plan and its order.
* The decision that only facts I confirm go on the site.
* The split of work: account creation and the manual test with another person are done by me, the rest by the agent.

## Problems found

* My first answers selected "I will write it" without writing the facts. The agent noticed the missing data and asked again instead of guessing.
* The agent cannot create hosting or GitHub accounts, so deployment depends on me.

## Changes made

* The requirements (`docs/01_requirements.md`) exclude photos, login and any unconfirmed claims.
* Placeholders for unconfirmed facts are marked `[TO CONFIRM: ...]` in the first version, so they are easy to find and remove.

## Verification sources

* Task PDF: "Use truthful information" and "Do not publish private identifiers, home address, phone number, grades or documents".
* Submission guide: "Report only real tests, real AI exchanges and real checkpoints."
* Commit history of this repository.
