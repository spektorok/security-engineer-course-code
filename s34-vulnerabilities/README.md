English | [Русский](#русский)

# Lesson 37. Vulnerabilities: 300 Findings, and Time to Fix Ten

## What it is

A scanner brings 300 findings, and you can repair ten. If you take the ten biggest CVSS numbers, the thief still walks in through three doors. If you ask four questions about each finding (can it be seen from the internet, is it used in real attacks, can the attack be automated, what does it give), ten other repairs close all three.

`findings.csv` is what the scanner found, `servers.csv` says who can be seen from the internet, `table.csv` gives the deadlines. The table retells the CISA directive BOD 26-04. `by_cvss.py` and `order.py` are the two orders, `thief.py` checks them, `holes.py` does the counting.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

The findings are made up, that's why they are called `HOLE-001` and not CVE. The thief is a toy: it reads a table and doesn't touch the network.

## Level 1. Repeat the lesson

The usual way, the biggest number first:

```sh
cd s34-vulnerabilities
python3 by_cvss.py
python3 thief.py
python3 thief.py cvss
```

Ten repairs, and the thief gets in as before:

```text
300 findings, 24 of them critical (9.0 and more)
...
repaired: 0   open doors: 3
got in: HOLE-118 on vpn, cvss 7.5
got in: HOLE-213 on www, cvss 8.1
got in: HOLE-230 on www, cvss 7.3
repaired: 10   open doors: 3
```

Four questions first, then ten repairs:

```sh
python3 order.py
python3 thief.py questions
```

```text
   2  3 days + look inside
   2  3 days
   6  14 days
  43  60 days
 247  next big update
...
repaired: 10   open doors: 0
```

In the list from `order.py` find the hole with the lowest CVSS. Why is it in the top ten?

And if you close two servers from the internet without repairing anything:

```sh
python3 order.py www vpn
```

```text
   1  3 days + look inside
   1  3 days
   6  14 days
  30  60 days
 262  next big update
```

## Level 2. Change one thing

A colleague opened the wiki to the internet. In `servers.csv`, in the line `wiki`, change `no` to `yes`. Not a single new hole. Before you run this, guess how the five numbers will change:

```sh
python3 order.py
python3 thief.py cvss
```

What is the fastest repair here? Do it.

For a real one: open the file of CVE-2023-4966 in https://github.com/cisagov/vulnrichment, find the answers to three of the four questions and take the deadline from `table.csv` for a server that can be seen from outside.

## How to clean up

Put `no` back into the line `wiki` of `servers.csv`. Nothing else is left.

## If something goes wrong

| You see | What to do |
|---|---|
| `KeyError: ('Yes', ...` | write `yes` in small letters |
| the numbers don't change | the file isn't saved, or it's the line of another server |
| the table is broken into pieces | make the window wider, a line is about a hundred characters |
| no `Automatable` in the GitHub file | the file is long: click `Raw` and search there |

---

<a id="русский"></a>

# Урок 37. Уязвимости: 300 находок, а чинить можно десять

## Что это

Сканер принёс 300 находок, а починить можно десять. Если взять десять самых больших чисел CVSS, вор всё равно войдёт через три двери. Если о каждой находке задать четыре вопроса (видно ли её из интернета, пользуются ли ею в жизни, можно ли атаку автоматизировать, что она даёт), десять других починок закрывают все три.

`findings.csv` это то, что нашёл сканер, `servers.csv` говорит, кого видно из интернета, `table.csv` даёт сроки. Таблица пересказывает директиву CISA BOD 26-04. `by_cvss.py` и `order.py` это два порядка, `thief.py` их проверяет, `holes.py` считает.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Находки придуманы, поэтому они называются `HOLE-001`, а не CVE. Вор игрушечный: он читает таблицу и в сеть не ходит.

## Уровень 1. Повторить показ

Обычный способ, сначала самые большие числа:

```sh
cd s34-vulnerabilities
python3 by_cvss.py
python3 thief.py
python3 thief.py cvss
```

Десять починок, а вор входит, как и раньше:

```text
300 findings, 24 of them critical (9.0 and more)
...
repaired: 0   open doors: 3
got in: HOLE-118 on vpn, cvss 7.5
got in: HOLE-213 on www, cvss 8.1
got in: HOLE-230 on www, cvss 7.3
repaired: 10   open doors: 3
```

Сначала четыре вопроса, потом десять починок:

```sh
python3 order.py
python3 thief.py questions
```

```text
   2  3 days + look inside
   2  3 days
   6  14 days
  43  60 days
 247  next big update
...
repaired: 10   open doors: 0
```

В списке от `order.py` найдите дыру с самой маленькой оценкой CVSS. Почему она в десятке?

А если закрыть от интернета два сервера и ничего не чинить:

```sh
python3 order.py www vpn
```

```text
   1  3 days + look inside
   1  3 days
   6  14 days
  30  60 days
 262  next big update
```

## Уровень 2. Изменить одно

Коллега открыл вики в интернет. В `servers.csv`, в строке `wiki`, поменяйте `no` на `yes`. Ни одной новой дыры. До запуска угадайте, как изменятся пять чисел:

```sh
python3 order.py
python3 thief.py cvss
```

Какая починка здесь самая быстрая? Сделайте её.

На настоящей дыре: откройте файл CVE-2023-4966 в https://github.com/cisagov/vulnrichment, найдите ответы на три вопроса из четырёх и по `table.csv` назовите срок для сервера, который виден снаружи.

## Как убрать за собой

Верните `no` в строку `wiki` в `servers.csv`. Других следов нет.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `KeyError: ('Yes', ...` | пишите `yes` маленькими буквами |
| числа не изменились | файл не сохранён, или это строка другого сервера |
| таблица едет на экране | сделайте окно шире, в строке около ста знаков |
| на GitHub не находится `Automatable` | файл длинный: нажмите `Raw` и ищите там |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1: `HOLE-013`, CVSS 5.4. It's already used in real attacks, and the attack can be automated.

Level 2:

```text
   2  3 days + look inside
   3  3 days
  15  14 days
  58  60 days
 222  next big update
...
repaired: 10   open doors: 4
```

Twice as much work for two weeks, and one door more. The fastest repair is to take the server off the internet again: change `yes` back to `no`.

CVE-2023-4966: it's in KEV, the attack can be automated, and the impact is `total`, so the deadline is `3 days + look inside`.

</details>

<details>
<summary>По-русски</summary>

Уровень 1: `HOLE-013`, CVSS 5.4. Ею уже пользуются в жизни, и атаку можно автоматизировать.

Уровень 2:

```text
   2  3 days + look inside
   3  3 days
  15  14 days
  58  60 days
 222  next big update
...
repaired: 10   open doors: 4
```

Работы на две недели стало вдвое больше, и дверей на одну больше. Самая быстрая починка: снова убрать сервер из интернета, вернуть `no`.

CVE-2023-4966: она есть в KEV, атаку можно автоматизировать, последствия `total`, поэтому срок `3 days + look inside`.

</details>
