English | [Русский](#русский)

# Lesson 4. Authentication vs Authorization: Who You Are and What You May Do

## What it is

A tiny invoice service with two clients, Anna and Boris, and an accountant, Olga. Two questions, two functions: `who_are_you()` is authentication, `may_you()` is authorization. The version with the hole never asks the second one.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s03-authn-authz
python3 invoices.py
```

Window 2, same folder. Sign in as Anna and ask for her invoice, then for somebody else's:

```sh
curl -i -c anna.txt -d "@anna.json" http://127.0.0.1:8803/login
curl -i -b anna.txt http://127.0.0.1:8803/invoices/1001
curl -i -b anna.txt http://127.0.0.1:8803/invoices/1002
```

Both open. The second one is the hole:

```text
HTTP/1.1 200 OK
...
{"id": 1001, "owner": "anna", "sum": 120}
HTTP/1.1 200 OK
...
{"id": 1002, "owner": "boris", "sum": 9400}
```

The service itself sees nothing wrong, this is its log in window 1:

```text
200  anna   GET /invoices/1002
```

Window 3, same folder, the fixed version on port 8804:

```sh
python3 invoices.py --fixed
```

Repeat the same three requests there:

```sh
curl -i -c anna.txt -d "@anna.json" http://127.0.0.1:8804/login
curl -i -b anna.txt http://127.0.0.1:8804/invoices/1001
curl -i -b anna.txt http://127.0.0.1:8804/invoices/1002
```

```text
HTTP/1.1 403 Forbidden
...
{"error": "not your invoice"}
```

## Keep for the last lesson

Copy the two answers about invoice 1002 into `my-work/s03-rights.txt`: code 200 from the first service (before) and 403 from the fixed one (after). `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

In `invoices.py` make Anna the owner of invoice 1002: it's one word. Before you check, write down what Anna, Boris and Olga will see in the fixed service. Then restart it and sign in as each of them. The passwords are `anna-test`, `boris-test` and `olga-test`, for example:

```sh
curl -c boris.txt -d '{"name": "boris", "password": "boris-test"}' http://127.0.0.1:8804/login
curl -i -b boris.txt http://127.0.0.1:8804/invoices/1002
```

Was your guess right for all three?

## How to clean up

Press Ctrl+C in windows 1 and 3, put the word in `invoices.py` back, then:

```sh
rm anna.txt boris.txt
```

---

<a id="русский"></a>

# Урок 4. Аутентификация и авторизация: кто вы и что вам можно

## Что это

Маленький сервис счетов: клиенты Анна и Борис и бухгалтер Ольга. Два вопроса, две функции: `who_are_you()` это аутентификация, `may_you()` это авторизация. Версия с дырой второй вопрос не задаёт.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s03-authn-authz
python3 invoices.py
```

Окно 2, та же папка. Войдите Анной и попросите её счёт, потом чужой:

```sh
curl -i -c anna.txt -d "@anna.json" http://127.0.0.1:8803/login
curl -i -b anna.txt http://127.0.0.1:8803/invoices/1001
curl -i -b anna.txt http://127.0.0.1:8803/invoices/1002
```

Открываются оба. Второй это и есть дыра:

```text
HTTP/1.1 200 OK
...
{"id": 1001, "owner": "anna", "sum": 120}
HTTP/1.1 200 OK
...
{"id": 1002, "owner": "boris", "sum": 9400}
```

Сам сервис ничего плохого не видит, вот его журнал в окне 1:

```text
200  anna   GET /invoices/1002
```

Окно 3, та же папка, исправленная версия на порту 8804:

```sh
python3 invoices.py --fixed
```

Повторите там те же три запроса:

```sh
curl -i -c anna.txt -d "@anna.json" http://127.0.0.1:8804/login
curl -i -b anna.txt http://127.0.0.1:8804/invoices/1001
curl -i -b anna.txt http://127.0.0.1:8804/invoices/1002
```

```text
HTTP/1.1 403 Forbidden
...
{"error": "not your invoice"}
```

## В папку работ

Скопируйте в `my-work/s03-rights.txt` два ответа про счёт 1002: код 200 от первого сервиса (было) и 403 от исправленного (стало). Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

В `invoices.py` сделайте Анну владельцем счёта 1002: это одно слово. До проверки запишите, что увидят Анна, Борис и Ольга в исправленном сервисе. Потом перезапустите его и войдите каждым. Пароли `anna-test`, `boris-test` и `olga-test`, например:

```sh
curl -c boris.txt -d '{"name": "boris", "password": "boris-test"}' http://127.0.0.1:8804/login
curl -i -b boris.txt http://127.0.0.1:8804/invoices/1002
```

Угадали про всех троих?

## Как убрать за собой

Ctrl+C в окнах 1 и 3, слово в `invoices.py` верните, потом:

```sh
rm anna.txt boris.txt
```

---

## Answer / Ответ

<details>
<summary>English</summary>

Change `"owner": "boris"` to `"owner": "anna"` in the line of invoice 1002. Anna gets 200, because the invoice is hers now. Boris gets 403. Olga gets 200: she is an accountant, and her role doesn't depend on the owner.

A 401 after the restart is normal: the service has forgotten the old sign-ins, sign in again.

</details>

<details>
<summary>По-русски</summary>

В строке счёта 1002 поменяйте `"owner": "boris"` на `"owner": "anna"`. Анна получит 200: счёт теперь её. Борис получит 403. Ольга получит 200: она бухгалтер, её роль от владельца не зависит.

401 после перезапуска это нормально: сервис забыл прежние входы, войдите снова.

</details>
