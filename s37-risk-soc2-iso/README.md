English | [Русский](#русский)

# Lesson 36. Forty Yeses: How to Prove Security to a Client

## What it is

A client sends a security questionnaire, and all five answers on paper are "yes". The system says something else: a person who left in spring still has an account, two accounts have no second factor, nobody has ever tested a backup. You repair the system instead of the paper, and write one honest exception with a date.

The folder `start` is an export from a training company: people, accounts, logs. `check.py` compares the paper with the system, `fix.py` makes the repairs in `work`, `year.py` looks at the whole year like an auditor. The day of the lesson is always 26 December 2026, so the answers are the same whenever you run it.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. Nothing here goes out to the network.

## Level 1. Repeat the lesson

What the paper says and what the system says:

```sh
cd s37-risk-soc2-iso
python3 fix.py back
python3 check.py
```

```text
    paper  system
 3  yes    NO         igor
 8  yes    NO         olga, old-reports
14  yes    YES        http is sent to https
21  yes    NO         no restore test in the log
33  yes    YES        oldest line 2025-12-01
```

Find the reason for line 3 yourself:

```sh
grep igor work/people.csv work/accounts.csv
```

Igor left in April, his account is open:

```text
work/people.csv:igor,2026-04-17
work/accounts.csv:igor,yes,,yes,2026-04-16
```

Repair the system:

```sh
python3 fix.py
python3 check.py
```

One `NO` is left, the old program can't do a second factor:

```text
 3  yes    YES        2 people left, closed as of today
 8  yes    NO         old-reports
14  yes    YES        http is sent to https
21  yes    YES        2026-12-26 restore ok 1219 invoices 14 min
```

Write an exception: what, why, who answers for it and until when. Then look at the same check in February:

```sh
python3 fix.py exception
python3 check.py
python3 check.py 2027-02-02
```

After its last day the exception doesn't count any more:

```text
 8  yes    EXCEPTION  old-reports until 2027-02-01
...
 8  yes    NO         old-reports
```

And the year as an auditor sees it. Today's repair doesn't change the past:

```sh
python3 year.py
```

```text
maria  left 2026-09-30   closed 2026-09-30    0 days   ok
igor   left 2026-04-17   closed 2026-12-26  253 days   LATE
```

## Level 2. Change one thing

The client has one more question. Add it as the last line of `start/answers.csv`:

```text
40,Are accounts unused for 90 days closed?,yes
```

Then teach `check.py` to answer it. You need a function that returns two things, like its neighbors: a list of open accounts whose `last_login` is older than 90 days (earlier than `2026-09-27`), and a line of proof for the case when the list is empty. Connect it to the number 40 in `CHECKS`.

Run `python3 fix.py back` and `python3 check.py`, then `python3 fix.py` and `python3 check.py`. What does line 40 say before the repair, and after it?

## How to clean up

```sh
rm -r work
```

## If something goes wrong

| You see | What to do |
|---|---|
| `KeyError: '40'` | the question is in the questionnaire, but not in `CHECKS` |
| there's no line 40 | you changed `work/answers.csv`, and `fix.py` takes the file from `start` |
| `IndentationError` | the function starts at the very edge of the line, without an indent |

---

<a id="русский"></a>

# Урок 36. Сорок раз «да»: как доказать безопасность клиенту

## Что это

Клиент прислал анкету по безопасности, и на бумаге все пять ответов «да». Система говорит другое: у человека, который ушёл весной, ещё открыта учётная запись, у двух записей нет второго фактора, копии ни разу не проверяли. Вы чините систему, а не бумагу, и записываете одно честное исключение со сроком.

В папке `start` выгрузка учебной компании: люди, учётные записи, журналы. `check.py` сравнивает бумагу с системой, `fix.py` чинит в папке `work`, `year.py` смотрит на весь год, как аудитор. День урока всегда 26 декабря 2026, поэтому ответы одинаковы, когда бы вы ни запускали.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. В сеть отсюда ничего не уходит.

## Уровень 1. Повторить показ

Что говорит бумага и что говорит система:

```sh
cd s37-risk-soc2-iso
python3 fix.py back
python3 check.py
```

```text
    paper  system
 3  yes    NO         igor
 8  yes    NO         olga, old-reports
14  yes    YES        http is sent to https
21  yes    NO         no restore test in the log
33  yes    YES        oldest line 2025-12-01
```

Причину строки 3 найдите сами:

```sh
grep igor work/people.csv work/accounts.csv
```

Игорь ушёл в апреле, а запись открыта:

```text
work/people.csv:igor,2026-04-17
work/accounts.csv:igor,yes,,yes,2026-04-16
```

Почините систему:

```sh
python3 fix.py
python3 check.py
```

Осталось одно `NO`, старая программа второй фактор не умеет:

```text
 3  yes    YES        2 people left, closed as of today
 8  yes    NO         old-reports
14  yes    YES        http is sent to https
21  yes    YES        2026-12-26 restore ok 1219 invoices 14 min
```

Запишите исключение: что, почему, кто отвечает и до какого числа. И посмотрите на ту же проверку в феврале:

```sh
python3 fix.py exception
python3 check.py
python3 check.py 2027-02-02
```

После последнего дня исключение больше не считается:

```text
 8  yes    EXCEPTION  old-reports until 2027-02-01
...
 8  yes    NO         old-reports
```

А так год видит аудитор. Сегодняшняя починка прошлого не меняет:

```sh
python3 year.py
```

```text
maria  left 2026-09-30   closed 2026-09-30    0 days   ok
igor   left 2026-04-17   closed 2026-12-26  253 days   LATE
```

## Уровень 2. Изменить одно

У клиента ещё один вопрос. Добавьте его последней строкой в `start/answers.csv`:

```text
40,Are accounts unused for 90 days closed?,yes
```

Потом научите `check.py` на него отвечать. Нужна функция, которая, как соседние, возвращает две вещи: список открытых записей, где `last_login` старше 90 дней (раньше `2026-09-27`), и строку-доказательство на случай, если список пуст. Свяжите её с номером 40 в `CHECKS`.

Запустите `python3 fix.py back` и `python3 check.py`, потом `python3 fix.py` и `python3 check.py`. Что стоит в строке 40 до починки и что после?

## Как убрать за собой

```sh
rm -r work
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `KeyError: '40'` | вопрос в анкете есть, а в `CHECKS` его нет |
| строки 40 нет совсем | вы поправили `work/answers.csv`, а `fix.py` берёт файл из `start` |
| `IndentationError` | функция начинается с самого края строки, без отступа |

---

## Answer / Ответ

<details>
<summary>English</summary>

Above `CHECKS`:

```python
def unused_closed():
    old = [a["login"] for a in table("accounts.csv") if a["open"] == "yes" and a["last_login"] < "2026-09-27"]
    return old, "every open account was used in the last 90 days"
```

And in `CHECKS`:

```python
CHECKS = {"3": left_people_closed, "8": second_factor, "14": only_https, "21": backups_restored, "33": log_for_a_year,
          "40": unused_closed}
```

Before the repair:

```text
40  yes    NO         igor
```

After it:

```text
40  yes    YES        every open account was used in the last 90 days
```

</details>

<details>
<summary>По-русски</summary>

Над `CHECKS`:

```python
def unused_closed():
    old = [a["login"] for a in table("accounts.csv") if a["open"] == "yes" and a["last_login"] < "2026-09-27"]
    return old, "every open account was used in the last 90 days"
```

И в `CHECKS`:

```python
CHECKS = {"3": left_people_closed, "8": second_factor, "14": only_https, "21": backups_restored, "33": log_for_a_year,
          "40": unused_closed}
```

До починки:

```text
40  yes    NO         igor
```

После:

```text
40  yes    YES        every open account was used in the last 90 days
```

</details>
