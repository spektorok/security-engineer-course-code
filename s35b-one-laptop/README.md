English | [Русский](#русский)

# Lesson 42. One Hacked Laptop: How Far Can It Reach?

## What it is

One laptop is infected, and the question is how far the thief gets from it. You start a small office network with three sets of rules: everybody sees everybody, segments on paper, and a list of who needs what. Then you find infected machines in the DNS journal: they ask for the same strange name every five minutes.

`net.py` is the network, `look.py` stands behind one of the doors and knocks on all five machines. The rules are in the folder `rules`. `names.py` reads `dns.log`. The journal is invented, and names ending in `.example` never exist.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

The whole network lives on your computer: five machines and five doors are ports on 127.0.0.1. No administrator rights and no internet. Knock on these training machines only. In a network that isn't yours you need written permission first.

## Level 1. Repeat the lesson

Window 1, the network where everybody sees everybody:

```sh
cd s35b-one-laptop
python3 net.py flat
```

Window 2, same folder. What can you see from the office, from the guest Wi-Fi and from home?

```sh
python3 look.py office
python3 look.py guests
python3 look.py vpn
```

Everything, from everywhere:

```text
invoices     Invoices, please sign in
printer      Printer, paper is here
database     Database, clients: 1214
copies       Night copies, 14 files
old-reports  Old reports, password 1999

from office: 5 of 5 answer
```

Press Ctrl+C in window 1. Now there are segments, but the office may still do anything:

```sh
python3 net.py paper
```

Run the three `look.py` commands again. Then Ctrl+C, and the list of who needs what:

```sh
python3 net.py list
```

And the three commands once more. How many machines answer:

| Rules | office | guests | vpn |
|---|---|---|---|
| `flat` | 5 | 5 | 5 |
| `paper` | 5 | 0 | 5 |
| `list` | 2 | 0 | 1 |

Every refusal is in window 1, in the journal of the door:

```text
vpn      -> invoices     let through
vpn      -> printer      SILENCE
```

Now the DNS journal. Which names are new today, and who asked for the strange one?

```sh
python3 names.py
python3 names.py cdn-check.example
```

Three machines, and the third one is a TV in the meeting room:

```text
792 lines, 3 new names today
hotel-berlin.example   machines: 1  asked: 3    every 9 min
cdn-check.example      machines: 3  asked: 228  every 5 min
flowers.example        machines: 1  asked: 1    once
laptop-olga    first at 13:52:58, asked 7 times
laptop-denis   first at 14:31:10, asked 114 times
tv-meeting     first at 15:10:44, asked 107 times
```

## Level 2. Change one thing

Make a mistake on purpose. Stop the network and copy the rules:

```sh
cp rules/list.json rules/mine.json
```

In `rules/mine.json` delete `"printer"` from the line `office`, start the network in window 1:

```sh
python3 net.py mine
```

and look from the office in window 2:

```sh
python3 look.py office
```

Imagine that people only tell you "I can't print". Find the reason in window 1, and repair it with one word.

Then write the same table for your home or work: who, where to, what for.

## How to clean up

Press Ctrl+C in window 1.

```sh
rm rules/mine.json
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Address already in use` | the old network is still running: Ctrl+C in window 1 |
| `ConnectionRefusedError` in `look.py` | the network isn't running, start `net.py` first |
| `JSONDecodeError` | there's an extra comma in `mine.json` after the last word in the brackets |
| `FileNotFoundError: ... rules/...` | write the name without `.json`: `python3 net.py mine` |
| `KeyError` in `look.py` | the doors are `office`, `guests`, `vpn`, `admins` and `servers` |

---

<a id="русский"></a>

# Урок 42. Взломан один ноутбук: докуда он дойдёт

## Что это

Один ноутбук заражён, и вопрос, как далеко вор пройдёт с него. Вы запускаете маленькую офисную сеть с тремя наборами правил: каждый видит каждого, сегменты на бумаге и список, кому что нужно. Потом находите заражённые машины в журнале DNS: они каждые пять минут спрашивают одно и то же странное имя.

`net.py` это сеть, `look.py` встаёт за одну из дверей и стучится ко всем пяти машинам. Правила лежат в папке `rules`. `names.py` читает `dns.log`. Журнал придуман, а сайтов с именами на `.example` не бывает.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Вся сеть живёт на вашем компьютере: пять машин и пять дверей это порты на 127.0.0.1. Права администратора и интернет не нужны. Стучитесь только к этим учебным машинам. В чужой сети сначала нужно письменное разрешение.

## Уровень 1. Повторить показ

Окно 1, сеть, где каждый видит каждого:

```sh
cd s35b-one-laptop
python3 net.py flat
```

Окно 2, та же папка. Что видно из офиса, из гостевого Wi-Fi и из дома?

```sh
python3 look.py office
python3 look.py guests
python3 look.py vpn
```

Всё и отовсюду:

```text
invoices     Invoices, please sign in
printer      Printer, paper is here
database     Database, clients: 1214
copies       Night copies, 14 files
old-reports  Old reports, password 1999

from office: 5 of 5 answer
```

Ctrl+C в окне 1. Теперь сегменты есть, но офису по-прежнему можно всё:

```sh
python3 net.py paper
```

Повторите три команды `look.py`. Потом Ctrl+C и список, кому что нужно:

```sh
python3 net.py list
```

И те же три команды ещё раз. Сколько машин отвечает:

| Правила | office | guests | vpn |
|---|---|---|---|
| `flat` | 5 | 5 | 5 |
| `paper` | 5 | 0 | 5 |
| `list` | 2 | 0 | 1 |

Каждый отказ виден в окне 1, в журнале двери:

```text
vpn      -> invoices     let through
vpn      -> printer      SILENCE
```

Теперь журнал DNS. Какие имена сегодня новые и кто спрашивал странное?

```sh
python3 names.py
python3 names.py cdn-check.example
```

Три машины, и третья это телевизор в переговорной:

```text
792 lines, 3 new names today
hotel-berlin.example   machines: 1  asked: 3    every 9 min
cdn-check.example      machines: 3  asked: 228  every 5 min
flowers.example        machines: 1  asked: 1    once
laptop-olga    first at 13:52:58, asked 7 times
laptop-denis   first at 14:31:10, asked 114 times
tv-meeting     first at 15:10:44, asked 107 times
```

## Уровень 2. Изменить одно

Ошибитесь нарочно. Остановите сеть и скопируйте правила:

```sh
cp rules/list.json rules/mine.json
```

В `rules/mine.json` удалите `"printer"` из строки `office`, запустите сеть в окне 1:

```sh
python3 net.py mine
```

и посмотрите из офиса в окне 2:

```sh
python3 look.py office
```

Представьте, что вам сказали только «не печатает». Найдите причину в окне 1 и почините одним словом.

Потом напишите такую же таблицу для своего дома или работы: кто, к чему, зачем.

## Как убрать за собой

Ctrl+C в окне 1.

```sh
rm rules/mine.json
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Address already in use` | старая сеть ещё работает: Ctrl+C в окне 1 |
| `ConnectionRefusedError` у `look.py` | сеть не запущена, сначала `net.py` |
| `JSONDecodeError` | в `mine.json` лишняя запятая после последнего слова в скобках |
| `FileNotFoundError: ... rules/...` | имя пишется без `.json`: `python3 net.py mine` |
| `KeyError` у `look.py` | двери называются `office`, `guests`, `vpn`, `admins` и `servers` |

---

## Answer / Ответ

<details>
<summary>English</summary>

The office sees one machine out of five:

```text
invoices     Invoices, please sign in
printer      ... silence
...
from office: 1 of 5 answer
```

And the journal in window 1 names the reason:

```text
office   -> printer      SILENCE
```

One line of the journal, one word in the rule: put `"printer"` back into the line `office`.

</details>

<details>
<summary>По-русски</summary>

Офис видит одну машину из пяти:

```text
invoices     Invoices, please sign in
printer      ... silence
...
from office: 1 of 5 answer
```

А журнал в окне 1 называет причину:

```text
office   -> printer      SILENCE
```

Одна строка журнала, одно слово в правиле: верните `"printer"` в строку `office`.

</details>
