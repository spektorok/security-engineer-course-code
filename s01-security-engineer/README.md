English | [Русский](#русский)

# Lesson 1. What a Security Engineer Does: What to Protect and What to Fix First

## What it is

A tiny teapot shop. Somebody left the list of orders in the public folder, and any passer-by can download it. You find the file, fix the hole the wrong way, then the right way, and prove that it's closed.

`shop.py` is the shop. `order.py` puts a list of findings in order: likelihood times impact, the cheap fix first when equal. `findings.csv` is the shop's list.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1. Start the shop, each start begins with a clean sheet:

```sh
cd s01-security-engineer
python3 shop.py
```

Window 2, in the same folder. Look at the shop the way a stranger does:

```sh
curl http://127.0.0.1:8801/
curl http://127.0.0.1:8801/robots.txt
curl http://127.0.0.1:8801/backup/orders-2026-11.csv
```

You see the customers' orders:

```text
User-agent: *
Disallow: /backup/
invoice,name,phone,address,sum
1001,Anna Test,+000 555 0101,Test street 1,120
1002,Boris Test,+000 555 0102,Test street 2,9400
```

The wrong fix: remove the hint from `robots.txt`.

```sh
rm run/site/robots.txt
curl http://127.0.0.1:8801/backup/orders-2026-11.csv
```

The file is still there:

```text
1002,Boris Test,+000 555 0102,Test street 2,9400
```

The right fix: move the folder out of the public one. Then the same request, the home page and the log.

```sh
mv run/site/backup run/backup
curl -i http://127.0.0.1:8801/backup/orders-2026-11.csv
curl -i http://127.0.0.1:8801/
grep backup run/access.log
```

The file is gone, the shop is alive, and the log shows that a stranger took the file three days before us:

```text
HTTP/1.0 404 Not Found
...
HTTP/1.0 200 OK
...
<day> 03:41:19  203.0.113.77   200  GET /backup/orders-2026-11.csv
...
```

Now decide what to fix next:

```sh
python3 order.py
```

```text
   risk  hours  finding
1.   25    0.2  Orders file in the public folder
2.   20      4  Admin panel: password only
3.   15     16  Script on the payment page: nobody watches changes
4.   10      8  Backup never restored
5.    4      1  Server version in the reply header
6.    4     24  Old library with a known hole (code never calls it)
```

## Level 2. Change one thing

Make the same kind of list for your own phone or mailbox.

```sh
cp findings.csv my.csv
```

Open `my.csv` and replace the rows with five of your own: what can happen, likelihood 1 to 5, impact 1 to 5, hours of work, why. No commas inside the text.

```sh
python3 order.py my.csv
```

Fix the top row today. For the bottom row write down who decided to leave it, why, and until what date.

## How to clean up

Press Ctrl+C in window 1, then:

```sh
rm -r run
rm my.csv
```

---

<a id="русский"></a>

# Урок 1. Что делает security engineer: что бережём, от кого и что чинить первым

## Что это

Маленький магазин чайников. Кто-то оставил список заказов в открытой папке, и его может скачать любой прохожий. Вы находите файл, чините дыру сначала неверно, потом верно и доказываете, что она закрыта.

`shop.py` это магазин. `order.py` расставляет находки по порядку: вероятность умножить на вред, при равных сначала дешёвая починка. `findings.csv` это список находок магазина.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1. Запустите магазин, каждый запуск начинает с чистого листа:

```sh
cd s01-security-engineer
python3 shop.py
```

Окно 2, та же папка. Посмотрите на магазин глазами чужого:

```sh
curl http://127.0.0.1:8801/
curl http://127.0.0.1:8801/robots.txt
curl http://127.0.0.1:8801/backup/orders-2026-11.csv
```

Видны заказы покупателей:

```text
User-agent: *
Disallow: /backup/
invoice,name,phone,address,sum
1001,Anna Test,+000 555 0101,Test street 1,120
1002,Boris Test,+000 555 0102,Test street 2,9400
```

Неверная починка: убрать подсказку из `robots.txt`.

```sh
rm run/site/robots.txt
curl http://127.0.0.1:8801/backup/orders-2026-11.csv
```

Файл всё ещё отдаётся:

```text
1002,Boris Test,+000 555 0102,Test street 2,9400
```

Верная починка: унести папку из открытой. Потом тот же запрос, главная страница и журнал.

```sh
mv run/site/backup run/backup
curl -i http://127.0.0.1:8801/backup/orders-2026-11.csv
curl -i http://127.0.0.1:8801/
grep backup run/access.log
```

Файла нет, магазин жив, а в журнале видно, что чужой забрал файл за три дня до нас:

```text
HTTP/1.0 404 Not Found
...
HTTP/1.0 200 OK
...
<day> 03:41:19  203.0.113.77   200  GET /backup/orders-2026-11.csv
...
```

Теперь решите, что чинить дальше:

```sh
python3 order.py
```

```text
   risk  hours  finding
1.   25    0.2  Orders file in the public folder
2.   20      4  Admin panel: password only
3.   15     16  Script on the payment page: nobody watches changes
4.   10      8  Backup never restored
5.    4      1  Server version in the reply header
6.    4     24  Old library with a known hole (code never calls it)
```

## Уровень 2. Изменить одно

Сделайте такой же список для своего телефона или почты.

```sh
cp findings.csv my.csv
```

Откройте `my.csv` и впишите вместо готовых пять своих строк: что может случиться, вероятность от 1 до 5, вред от 1 до 5, часы работы, почему. Запятых внутри текста не ставьте.

```sh
python3 order.py my.csv
```

Верхнюю строку почините сегодня. Для нижней запишите, кто решил её оставить, почему и до какого числа.

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
rm -r run
rm my.csv
```

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 2 has no single right answer. You did it right if the order surprised you at least once and the bottom row has a date. If every row scores 25, ask about each one: "has this happened to anyone I know?"

</details>

<details>
<summary>По-русски</summary>

У уровня 2 нет одного верного ответа. Получилось, если порядок хотя бы раз вас удивил, а у нижней строки есть срок. Если у всех строк оценка 25, спросите про каждую: «это уже случалось с кем-то из знакомых?»

</details>
