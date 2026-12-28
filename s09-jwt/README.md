English | [Русский](#русский)

# Lesson 11. JWT: What's Inside a Token and the Five Checks It Needs

## What it is

A calendar that checks signed tokens itself. You open a token without any key, turn Anna's token into Boris's, and compare a calendar that does what the token says with one that makes five checks: the algorithm, who made it, the key, who it's for, and the time.

`tokens.py` makes new keys and five tokens, `change.py` makes two forged ones, `look.py` opens a token, `calendar_api.py` is the calendar, `table.sh` shows every token to both calendars.

You need Python 3.9 or newer, `curl` and `openssl` 3 or newer. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Make the keys and the tokens, look inside one:

```sh
cd s09-jwt
python3 tokens.py
python3 change.py
python3 look.py anna.token
```

```text
1. how it is signed: {"alg": "RS256", "typ": "JWT"}
2. what it says:     {
      "iss": "http://127.0.0.1:8071",
      "sub": "anna",
      "aud": "calendar",
      "scope": "calendar.read",
...
```

Window 1, the calendar that believes the token:

```sh
python3 calendar_api.py
```

Window 2, same folder, the one with five checks:

```sh
python3 calendar_api.py --fixed
```

Window 3. A forged token says "check me with HS256", and its tag is made with the public key:

```sh
curl -i -H "Authorization: Bearer $(cat alg.token)" http://127.0.0.1:8072/events
curl -i -H "Authorization: Bearer $(cat alg.token)" http://127.0.0.1:8074/events
```

The first calendar gives away Boris's events, the second refuses:

```text
HTTP/1.1 200 OK
...
{"events": ["Tue 11:00 bank, loan 9400"]}
HTTP/1.1 401 Unauthorized
...
{"error": "invalid_token"}
```

Now all seven tokens at once:

```sh
sh table.sh
```

```text
token          believes checks
anna.token     200      200
name.token     401      401
alg.token      200      401
photos.token   200      401
guest.token    200      401
stolen.token   200      401
old.token      200      401
```

The reason of every refusal is in window 2, the stranger doesn't get it:

```text
401  alg is HS256, only RS256 is allowed
```

## Level 2. Change one thing

Break one check. In `calendar_api.py`, in the function `check_fixed`, put `#` in front of the two lines about `aud`. Restart window 2 and run `sh table.sh` again. Which token gets in now?

Put the lines back and do the same with the two lines about `exp`. And what happens without the lines about `alg`? Guess first.

Extra: half of a fix. This calendar reads who made the token but takes any key from the list. Window 4:

```sh
python3 calendar_api.py --half
```

```sh
curl -i -H "Authorization: Bearer $(cat guest.token)" http://127.0.0.1:8076/events
curl -i -H "Authorization: Bearer $(cat stolen.token)" http://127.0.0.1:8076/events
```

## How to clean up

Press Ctrl+C in every window with a calendar, put the lines in `calendar_api.py` back, then:

```sh
rm *.token *.pem
```

## If something goes wrong

| You see | What to do |
|---|---|
| 401 for `anna.token` | tokens live for an hour: run `tokens.py`, then `change.py` again |
| 401 in every line | new keys and old tokens: delete `*.token *.pem` and start with `tokens.py` |
| `000` in the table | one of the calendars isn't running |

---

<a id="русский"></a>

# Урок 11. JWT: что внутри токена и какие пять проверок нужны

## Что это

Календарь, который сам проверяет подписанные токены. Вы открываете токен без всякого ключа, превращаете токен Анны в токен Бориса и сравниваете два календаря: один делает то, что велит токен, другой проверяет пять вещей: алгоритм, кто выдал, ключ, для кого выдан и срок.

`tokens.py` делает новые ключи и пять токенов, `change.py` делает два поддельных, `look.py` открывает токен, `calendar_api.py` это календарь, `table.sh` показывает все токены обоим календарям.

Нужны Python 3.9 или новее, `curl` и `openssl` 3 или новее. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Сделайте ключи и токены, загляните в один:

```sh
cd s09-jwt
python3 tokens.py
python3 change.py
python3 look.py anna.token
```

```text
1. how it is signed: {"alg": "RS256", "typ": "JWT"}
2. what it says:     {
      "iss": "http://127.0.0.1:8071",
      "sub": "anna",
      "aud": "calendar",
      "scope": "calendar.read",
...
```

Окно 1, календарь, который верит токену:

```sh
python3 calendar_api.py
```

Окно 2, та же папка, календарь с пятью проверками:

```sh
python3 calendar_api.py --fixed
```

Окно 3. Поддельный токен говорит «проверяй меня через HS256», а метка сделана открытым ключом:

```sh
curl -i -H "Authorization: Bearer $(cat alg.token)" http://127.0.0.1:8072/events
curl -i -H "Authorization: Bearer $(cat alg.token)" http://127.0.0.1:8074/events
```

Первый календарь отдаёт события Бориса, второй отказывает:

```text
HTTP/1.1 200 OK
...
{"events": ["Tue 11:00 bank, loan 9400"]}
HTTP/1.1 401 Unauthorized
...
{"error": "invalid_token"}
```

Теперь все семь токенов сразу:

```sh
sh table.sh
```

```text
token          believes checks
anna.token     200      200
name.token     401      401
alg.token      200      401
photos.token   200      401
guest.token    200      401
stolen.token   200      401
old.token      200      401
```

Причина каждого отказа видна в окне 2, чужой её не получает:

```text
401  alg is HS256, only RS256 is allowed
```

## Уровень 2. Изменить одно

Сломайте одну проверку. В `calendar_api.py`, в функции `check_fixed`, поставьте `#` перед двумя строками про `aud`. Перезапустите окно 2 и снова выполните `sh table.sh`. Какой токен теперь проходит?

Верните строки и сделайте то же с двумя строками про `exp`. А что будет без строк про `alg`? Сначала угадайте.

Дополнительно: половина починки. Этот календарь читает, кто выдал токен, но берёт любой ключ из списка. Окно 4:

```sh
python3 calendar_api.py --half
```

```sh
curl -i -H "Authorization: Bearer $(cat guest.token)" http://127.0.0.1:8076/events
curl -i -H "Authorization: Bearer $(cat stolen.token)" http://127.0.0.1:8076/events
```

## Как убрать за собой

Ctrl+C во всех окнах с календарём, строки в `calendar_api.py` верните, потом:

```sh
rm *.token *.pem
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `anna.token` отвечает 401 | токен живёт час: снова `tokens.py`, потом `change.py` |
| все строки 401 | ключи новые, а токены старые: удалите `*.token *.pem` и начните с `tokens.py` |
| `000` в таблице | один из календарей не запущен |

---

## Answer / Ответ

<details>
<summary>English</summary>

Without `aud`, `photos.token` gets 200: it's honest, but made for another program. Without `exp`, `old.token` gets 200.

Without `alg` nothing changes in the table, and that's right: the next door holds, the calendar takes only the key of its own sign-in service and checks it as RS256.

The half-fixed calendar refuses `guest.token` (401) and lets `stolen.token` in (200): the token says "made at work", but it's signed with the guests' key.

</details>

<details>
<summary>По-русски</summary>

Без `aud` проходит `photos.token`: он честный, но выдан для другой программы. Без `exp` проходит `old.token`.

Без `alg` в таблице ничего не меняется, и это правильно: держит следующая дверь, календарь берёт только ключ своего сервиса входа и проверяет его как RS256.

Календарь с половиной починки отказывает `guest.token` (401) и пускает `stolen.token` (200): в токене написано «выдан на работе», а подписан он ключом гостей.

</details>
