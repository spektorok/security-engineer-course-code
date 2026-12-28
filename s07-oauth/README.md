English | [Русский](#русский)

# Lesson 10. OAuth: Give an App Access Without Giving It Your Password

## What it is

Planner, a program on Anna's laptop, wants to read her calendar and must not see her password. The whole OAuth exchange, step by step: the link, the consent page, a one-time code, a token. Then a thief steals the code, first without PKCE, then with it.

`services.py` is the sign-in service (port 8071) and the calendar (8072), `planner.py` is the program that asks for access.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

You need three terminal windows in this folder and a browser. Window 1:

```sh
cd s07-oauth
python3 services.py
```

Window 2:

```sh
python3 planner.py
```

Open the link it prints, sign in as `anna` with the password `anna-test`, and allow. Then press Enter in window 2 after every step:

```text
step 3. The browser brought a one-time code: ...
step 4. 200 {"access_token": ...
step 5. 200 {'events': ['Mon 10:00 dentist', 'Wed 19:00 yoga']}
step 6. 403 {'error': 'insufficient_scope', 'need': 'calendar.write'}
step 7. 200 {'events': ['Mon 10:00 dentist', 'Wed 19:00 yoga']}
```

Planner reads the calendar but can't write to it: Anna allowed only reading.

**Now the thief.** Put this command into window 3 in advance, the code lives for one minute:

```sh
curl -i -d grant_type=authorization_code -d client_id=planner -d redirect_uri=http://127.0.0.1:8073/back -d code=YOUR_CODE http://127.0.0.1:8071/token
```

Start `python3 planner.py` again, open the new link and sign in. Copy the code from window 2 into the command, send it, and only then press Enter in window 2. The thief gets `200` and the token, Planner is late:

```text
step 4. 400 {"error": "invalid_grant", "error_description": "the code is unknown, used or too old"}
Planner is left without access.
```

**The fix.** Do the same with PKCE:

```sh
python3 planner.py --pkce
```

This time the thief is refused, and Planner gets its token:

```text
HTTP/1.1 400 Bad Request
...
{"error": "invalid_grant", "error_description": "the secret does not match"}
```

Anna can take the access back at any moment, her password stays the same:

```sh
curl -i -d login=anna -d password=anna-test -d app=planner http://127.0.0.1:8071/remove
```

```text
{"removed": "planner"}
```

## Level 2. Change one thing

Look at the real permissions you've given.

1. Google: myaccount.google.com, Security, connections to third-party apps. Microsoft: account.microsoft.com, Privacy, app access.
2. For each app answer: do I use it, what can it read, what can it change?
3. Remove the ones you don't use. If an app needs access again, it'll ask.

## How to clean up

Press Ctrl+C in windows 1 and 2. No files are left.

## If something goes wrong

| You see | What to do |
|---|---|
| `invalid_grant` for the right code | more than 60 seconds passed, or the code is already used: start with a new link |
| `unknown app or a wrong return address` | the link was copied only in part: copy it again as one line |
| an error about `&` in the thief's command | you need only the code: from `code=` to `&` |
| `Connection refused` in window 2 | start `services.py` first |

---

<a id="русский"></a>

# Урок 10. OAuth: как дать программе доступ и не отдать пароль

## Что это

Планировщик, программа на ноутбуке Анны, хочет читать её календарь и не должен видеть её пароль. Весь обмен OAuth по шагам: ссылка, страница согласия, одноразовый код, токен. Потом вор крадёт код, сначала без PKCE, потом с ним.

`services.py` это сервис входа (порт 8071) и календарь (8072), `planner.py` это программа, которая просит доступ.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Нужны три окна терминала в этой папке и браузер. Окно 1:

```sh
cd s07-oauth
python3 services.py
```

Окно 2:

```sh
python3 planner.py
```

Откройте ссылку, которую он напечатал, войдите как `anna` с паролем `anna-test` и разрешите. Потом нажимайте Enter в окне 2 после каждого шага:

```text
step 3. The browser brought a one-time code: ...
step 4. 200 {"access_token": ...
step 5. 200 {'events': ['Mon 10:00 dentist', 'Wed 19:00 yoga']}
step 6. 403 {'error': 'insufficient_scope', 'need': 'calendar.write'}
step 7. 200 {'events': ['Mon 10:00 dentist', 'Wed 19:00 yoga']}
```

Планировщик читает календарь, но записать туда не может: Анна разрешила только чтение.

**Теперь вор.** Команду заранее вставьте в окно 3, код живёт одну минуту:

```sh
curl -i -d grant_type=authorization_code -d client_id=planner -d redirect_uri=http://127.0.0.1:8073/back -d code=YOUR_CODE http://127.0.0.1:8071/token
```

Снова запустите `python3 planner.py`, откройте новую ссылку и войдите. Скопируйте код из окна 2 в команду, отправьте её и только потом нажмите Enter в окне 2. Вор получает `200` и токен, Планировщик опоздал:

```text
step 4. 400 {"error": "invalid_grant", "error_description": "the code is unknown, used or too old"}
Planner is left without access.
```

**Починка.** То же самое с PKCE:

```sh
python3 planner.py --pkce
```

Теперь отказ получает вор, а Планировщик получает свой токен:

```text
HTTP/1.1 400 Bad Request
...
{"error": "invalid_grant", "error_description": "the secret does not match"}
```

Анна может забрать доступ в любой момент, пароль остаётся прежним:

```sh
curl -i -d login=anna -d password=anna-test -d app=planner http://127.0.0.1:8071/remove
```

```text
{"removed": "planner"}
```

## Уровень 2. Изменить одно

Посмотрите на свои настоящие разрешения.

1. Google: myaccount.google.com, «Безопасность», подключения к сторонним приложениям. Microsoft: account.microsoft.com, «Конфиденциальность», доступ приложений.
2. Для каждой программы ответьте: пользуюсь ли я ею, что она читает, что может менять?
3. Уберите те, которыми не пользуетесь. Если доступ понадобится снова, программа попросит.

## Как убрать за собой

Ctrl+C в окнах 1 и 2. Файлов не остаётся.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `invalid_grant`, хотя код верный | прошло больше 60 секунд или код уже использован: начните с новой ссылки |
| `unknown app or a wrong return address` | ссылка скопировалась не целиком: скопируйте её заново одной строкой |
| в команде вора ошибка про `&` | нужен только код: от `code=` до `&` |
| `Connection refused` в окне 2 | сначала запустите `services.py` |

---

## Answer / Ответ

<details>
<summary>English</summary>

Without PKCE the code is enough by itself, so whoever brings it first gets the token. With PKCE the link carries only a hash of Planner's secret. The secret stays on the laptop, and a code without it is worth nothing.

Level 2 is done when you understand every line of the list and can say why it's there.

</details>

<details>
<summary>По-русски</summary>

Без PKCE хватает одного кода, поэтому токен получает тот, кто принёс его первым. С PKCE в ссылке идёт только хеш секрета Планировщика. Сам секрет остаётся на ноутбуке, и код без него ничего не стоит.

Уровень 2 сделан, когда вам понятна каждая строка списка и вы можете сказать, зачем она там.

</details>
