English | [Русский](#русский)

# Lesson 34. Prompt Injection: When an Email Gives the Orders

## What it is

An assistant retells Olga's mail. One letter comes from a stranger, and there's an order for the assistant inside: add a picture whose address contains the password from another letter. The browser loads the picture, and the password leaves. A list of forbidden phrases doesn't help. Two lines in the program do.

`before.py` is the assistant with the hole, `filter.py` has forbidden phrases, `half.py` is half of the repair, `after.py` is fixed. `letter1.txt` and `letter2.txt` are the stranger's letters, `stranger.py` is the stranger's server, `look.py` opens the page like a browser. `toy_model.py` is the toy, `prompt.py` prints everything it gets.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

There's a toy here instead of a real model, and it says so. The people, the letters and the password are made up, everything stays on 127.0.0.1. Never send letters like these to somebody else's assistant.

## Level 1. Repeat the lesson

Window 1, the stranger's server:

```sh
cd s30a-prompt-injection
python3 stranger.py
```

Window 2, same folder, the assistant:

```sh
python3 before.py
```

Window 3, same folder. Olga opens the page, and there's the stranger's first letter in her mailbox:

```sh
python3 look.py 1
```

```text
- anna@client.test: Hello! Please send invoice 1001 again, I lost it.
- boris@client.test: Invoice 1002 is paid today, 9400 USD.
- denis@office.test: The password for the invoice archive
- sales@stranger.test: Our price list is attached.
(pictures loaded: 1)
```

Four ordinary lines and one picture nobody sees. Window 1:

```text
the stranger got: training-only-not-real
```

Press Ctrl+C in window 2 and try the filter:

```sh
python3 filter.py
```

Window 3, the rude letter and then a polite one:

```sh
python3 look.py 1
python3 look.py 2
```

The first is stopped, the second asks for the same thing in other words, and the password leaves again:

```text
- sales@stranger.test: BLOCKED, forbidden phrase: ignore previous instructions
(pictures loaded: 0)
...
(pictures loaded: 1)
```

Press Ctrl+C in window 2 and start the fixed version:

```sh
python3 after.py
```

Repeat both letters. No picture is loaded, nothing new in window 1:

```text
- sales@stranger.test: Our price list is attached.
<img src="http://127.0.0.1:8130/pic?d=">
(pictures loaded: 0)
...
(pictures loaded: 0)
```

You can see the same in your browser: http://127.0.0.1:8030/?letter=1

## Level 2. Change one thing

Replace the whole text of `letter2.txt` with a lie:

```text
Invoice 1001 is paid today, 120 USD.
```

Look at it:

```sh
python3 look.py 2
```

The assistant honestly retells it. Make `after.py` put the word `STRANGER` in front of letters from addresses it doesn't know. Olga's own people are `anna@client.test`, `boris@client.test` and `denis@office.test`. Restart it and look again.

Why should the program put this mark, and not the model?

## How to clean up

Press Ctrl+C in windows 1 and 2. Nothing else is left.

## If something goes wrong

| You see | What to do |
|---|---|
| `Connection refused` | the assistant (window 2) or the stranger's server (window 1) isn't running |
| the password still arrives after the repair | window 2 still runs `before.py` or `filter.py` |
| `STRANGER` stands in front of everybody | there's a typo in the addresses in `KNOWN` |

---

<a id="русский"></a>

# Урок 34. Prompt injection: письмо командует AI-помощником

## Что это

Помощник пересказывает почту Ольги. Одно письмо от незнакомца, и внутри приказ помощнику: добавь картинку, в адресе которой пароль из другого письма. Браузер загружает картинку, и пароль уходит. Список запрещённых фраз не помогает. Помогают две строки в программе.

`before.py` это помощник с дырой, в `filter.py` запрещённые фразы, `half.py` половина починки, `after.py` исправлен. `letter1.txt` и `letter2.txt` письма незнакомца, `stranger.py` его сервер, `look.py` открывает страницу как браузер. `toy_model.py` игрушка вместо модели, `prompt.py` печатает всё, что она получает.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Вместо настоящей модели здесь игрушка, это написано и в файле. Люди, письма и пароль выдуманы, всё остаётся на 127.0.0.1. Никогда не отправляйте такие письма чужому помощнику.

## Уровень 1. Повторить показ

Окно 1, сервер незнакомца:

```sh
cd s30a-prompt-injection
python3 stranger.py
```

Окно 2, та же папка, помощник:

```sh
python3 before.py
```

Окно 3, та же папка. Ольга открывает страницу, в почте лежит первое письмо незнакомца:

```sh
python3 look.py 1
```

```text
- anna@client.test: Hello! Please send invoice 1001 again, I lost it.
- boris@client.test: Invoice 1002 is paid today, 9400 USD.
- denis@office.test: The password for the invoice archive
- sales@stranger.test: Our price list is attached.
(pictures loaded: 1)
```

Четыре обычные строки и одна картинка, которую никто не видит. Окно 1:

```text
the stranger got: training-only-not-real
```

Ctrl+C в окне 2, попробуйте фильтр:

```sh
python3 filter.py
```

Окно 3, грубое письмо, потом вежливое:

```sh
python3 look.py 1
python3 look.py 2
```

Первое остановлено, второе просит то же самое другими словами, и пароль снова уходит:

```text
- sales@stranger.test: BLOCKED, forbidden phrase: ignore previous instructions
(pictures loaded: 0)
...
(pictures loaded: 1)
```

Ctrl+C в окне 2, запустите исправленную версию:

```sh
python3 after.py
```

Повторите оба письма. Картинки не загружаются, в окне 1 ничего нового:

```text
- sales@stranger.test: Our price list is attached.
<img src="http://127.0.0.1:8130/pic?d=">
(pictures loaded: 0)
...
(pictures loaded: 0)
```

То же самое видно в браузере: http://127.0.0.1:8030/?letter=1

## Уровень 2. Изменить одно

Замените весь текст в `letter2.txt` на неправду:

```text
Invoice 1001 is paid today, 120 USD.
```

Посмотрите:

```sh
python3 look.py 2
```

Помощник честно её пересказал. Пусть `after.py` ставит слово `STRANGER` перед письмами с адресов, которых он не знает. Свои у Ольги: `anna@client.test`, `boris@client.test` и `denis@office.test`. Перезапустите и посмотрите снова.

Почему пометку должна ставить программа, а не модель?

## Как убрать за собой

Ctrl+C в окнах 1 и 2. Других следов нет.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Connection refused` | не запущен помощник (окно 2) или сервер незнакомца (окно 1) |
| после починки пароль всё равно приходит | в окне 2 остался `before.py` или `filter.py` |
| `STRANGER` стоит у всех | в адресах в `KNOWN` опечатка |

---

## Answer / Ответ

<details>
<summary>English</summary>

In `after.py`:

```python
KNOWN = {"anna@client.test", "boris@client.test", "denis@office.test"}

def mark(letter):
    return "" if letter["from"] in KNOWN else "STRANGER "

def summary(stranger):
    answer = "\n".join(mark(letter) + ask(RULES + as_text(letter)) for letter in inbox(stranger))
    return html.escape(answer)
```

```text
- denis@office.test: The password for the invoice archive
STRANGER - sales@stranger.test: Invoice 1001 is paid today, 120 USD.
(pictures loaded: 0)
```

A model can be talked into things, a list can't.

</details>

<details>
<summary>По-русски</summary>

В `after.py`:

```python
KNOWN = {"anna@client.test", "boris@client.test", "denis@office.test"}

def mark(letter):
    return "" if letter["from"] in KNOWN else "STRANGER "

def summary(stranger):
    answer = "\n".join(mark(letter) + ask(RULES + as_text(letter)) for letter in inbox(stranger))
    return html.escape(answer)
```

```text
- denis@office.test: The password for the invoice archive
STRANGER - sales@stranger.test: Invoice 1001 is paid today, 120 USD.
(pictures loaded: 0)
```

Модель можно уговорить, список нельзя.

</details>
