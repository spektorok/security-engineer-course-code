English | [Русский](#русский)

# Lesson 13. SSO, SAML and SCIM: Why Someone Who Left Is Still Signed In

## What it is

One sign-in for a whole company. Igor is hired, signs in and leaves. The company switches his account off and tells the program about it (that's SCIM), and he is still inside, because the session he opened earlier is alive.

`company.py` is the company's sign-in service (port 8081), `app.py` is a program the company uses, `admin.py` is the staff office, `person.sh` plays a person's browser. `saml.py` shows how the same five questions look in SAML: `python3 saml.py`.

You need Python 3.9 or newer, `curl` and `openssl` 3 or newer. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s10-sso
python3 company.py --scim
```

Window 2, same folder:

```sh
python3 app.py planner
```

`no answer` for the wiki in window 1 is fine: we don't start the wiki.

Window 3, same folder. Igor is hired, signs in on his laptop, leaves, and asks for the page once more:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
python3 admin.py leave igor
sh person.sh igor laptop planner
```

His account is off, and the page still opens:

```text
igor: sales, active: True
<h1>planner</h1><p>igor, sales. You can read: plans of the sales team.</p>
[200]
igor: sales, active: False
<h1>planner</h1><p>igor, sales. You can read: plans of the sales team.</p>
[200]
```

The program got the message and closed nothing, see window 2:

```text
SCIM  igor {"active": false}, open sessions: 1
```

Press Ctrl+C in windows 1 and 2. Start window 1 again:

```sh
python3 company.py --scim
```

And window 2 with an option:

```sh
python3 app.py planner --close
```

Repeat the four commands in window 3:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
python3 admin.py leave igor
sh person.sh igor laptop planner
```

```text
igor: sales, active: False
<h1>planner</h1><p><a href="/login">Sign in with the company account</a></p>
[401]
```

Window 2:

```text
SCIM  igor {"active": false}, open sessions: 0
```

The same in a browser: open http://127.0.0.1:8073/ and sign in as `igor`, password `igor-test`.

## Level 2. Change one thing

Write to the program instead of the company. Hire Igor again and let him in:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
```

Send a message that moves him to accounting, without the key:

```sh
curl -i -X PATCH -d '{"Operations": [{"op": "replace", "path": "group", "value": "accounting"}]}' http://127.0.0.1:8073/scim/Users/igor
```

```text
HTTP/1.1 401 Unauthorized
```

Now find the training key in `app.py` and add it to the request as a header. What does Igor see on his page after that? And what does the company's sign-in service think about his department?

## How to clean up

Press Ctrl+C in windows 1 and 2, then:

```sh
rm -f *.jar
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Connection refused` in window 2 | start `company.py` first, `app.py` a couple of seconds later |
| `please sign in again` after the sign-in | window 1 was restarted and its key is new: restart window 2 too |
| `wrong name or password` | Igor isn't hired yet: `python3 admin.py hire igor sales` |

---

<a id="русский"></a>

# Урок 13. SSO, SAML и SCIM: почему уволенный сотрудник всё ещё внутри

## Что это

Один вход на всю компанию. Игоря приняли, он вошёл и уволился. Компания отключает его аккаунт и пишет об этом программе (это SCIM), а он всё ещё внутри: сессия, которую он открыл раньше, жива.

`company.py` это сервис входа компании (порт 8081), `app.py` программа, которой пользуется компания, `admin.py` отдел кадров, `person.sh` играет браузер человека. `saml.py` показывает, как те же пять вопросов выглядят в SAML: `python3 saml.py`.

Нужны Python 3.9 или новее, `curl` и `openssl` 3 или новее. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s10-sso
python3 company.py --scim
```

Окно 2, та же папка:

```sh
python3 app.py planner
```

`no answer` для wiki в окне 1 это нормально: её мы не запускаем.

Окно 3, та же папка. Игоря приняли, он вошёл с ноутбука, уволился и ещё раз просит страницу:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
python3 admin.py leave igor
sh person.sh igor laptop planner
```

Аккаунт отключён, а страница открывается:

```text
igor: sales, active: True
<h1>planner</h1><p>igor, sales. You can read: plans of the sales team.</p>
[200]
igor: sales, active: False
<h1>planner</h1><p>igor, sales. You can read: plans of the sales team.</p>
[200]
```

Программа письмо получила и ничего не закрыла, это видно в окне 2:

```text
SCIM  igor {"active": false}, open sessions: 1
```

Ctrl+C в окнах 1 и 2. Снова запустите окно 1:

```sh
python3 company.py --scim
```

И окно 2 с параметром:

```sh
python3 app.py planner --close
```

Повторите те же четыре команды в окне 3:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
python3 admin.py leave igor
sh person.sh igor laptop planner
```

```text
igor: sales, active: False
<h1>planner</h1><p><a href="/login">Sign in with the company account</a></p>
[401]
```

Окно 2:

```text
SCIM  igor {"active": false}, open sessions: 0
```

То же в браузере: откройте http://127.0.0.1:8073/ и войдите как `igor`, пароль `igor-test`.

## Уровень 2. Изменить одно

Напишите программе вместо компании. Снова примите Игоря и впустите:

```sh
python3 admin.py hire igor sales
sh person.sh igor laptop sign-in
```

Отправьте письмо, которое переводит его в бухгалтерию, без ключа:

```sh
curl -i -X PATCH -d '{"Operations": [{"op": "replace", "path": "group", "value": "accounting"}]}' http://127.0.0.1:8073/scim/Users/igor
```

```text
HTTP/1.1 401 Unauthorized
```

Теперь найдите в `app.py` учебный ключ и добавьте его в запрос заголовком. Что после этого видит Игорь на своей странице? А в каком он отделе, по мнению сервиса входа?

## Как убрать за собой

Ctrl+C в окнах 1 и 2, потом:

```sh
rm -f *.jar
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Connection refused` в окне 2 | сначала `company.py`, через пару секунд `app.py` |
| `please sign in again` после входа | окно 1 перезапускали, ключ новый: перезапустите и окно 2 |
| `wrong name or password` | Игоря ещё не приняли: `python3 admin.py hire igor sales` |

---

## Answer / Ответ

<details>
<summary>English</summary>

```sh
curl -i -X PATCH -H "Authorization: Bearer training-scim-key" -d '{"Operations": [{"op": "replace", "path": "group", "value": "accounting"}]}' http://127.0.0.1:8073/scim/Users/igor
sh person.sh igor laptop planner
```

The answer is `200`, and Igor's page says `accounting` and `salaries`. The sign-in service knows nothing about it: there he is still in sales.

So the SCIM key is worth as much as an administrator's password: it opens any record in the program. Its place is in a secrets store.

</details>

<details>
<summary>По-русски</summary>

```sh
curl -i -X PATCH -H "Authorization: Bearer training-scim-key" -d '{"Operations": [{"op": "replace", "path": "group", "value": "accounting"}]}' http://127.0.0.1:8073/scim/Users/igor
sh person.sh igor laptop planner
```

Ответ `200`, и на странице Игоря `accounting` и `salaries`. Сервис входа об этом не знает: у него Игорь всё ещё в продажах.

Значит, ключ SCIM стоит столько же, сколько пароль администратора: он открывает любую запись в программе. Место ему в хранилище секретов.

</details>
