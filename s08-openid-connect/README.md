English | [Русский](#русский)

# Lesson 12. OpenID Connect: What a Site Learns When You Sign In with Google

## What it is

What a site learns when you press "Sign in with...". Planner keeps people's to-do lists. First it accepts any real token, even one made for a photo app. Then it checks who the token is for, but still finds the person by the e-mail address, and a stranger types Anna's address into their own profile.

`services.py` is the sign-in service (port 8071) and the calendar (8072), `planner.py` is the site, `phone.py` plays an app on a phone, `tokens.py` signs and checks tokens.

You need Python 3.9 or newer, `curl` and `openssl` 3 or newer. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s08-openid-connect
python3 services.py
```

Window 2, same folder:

```sh
python3 planner.py
```

Open http://127.0.0.1:8073/ and sign in as `anna`, password `anna-test`. Window 2 shows both tokens: the access token is for the calendar, the ID token is for Planner.

Window 3, same folder. A photo app signs Anna in, and its owner brings that token to Planner:

```sh
python3 phone.py photos anna
curl -X POST -H "Authorization: Bearer $(cat photos-anna.id)" http://127.0.0.1:8073/phone
```

The token was made for `photos`, and Planner opens Anna's list anyway:

```text
photos-anna.id {
...
  "aud": "photos",
  "email": "anna@mail.example",
...
{"todo": ["buy a gift for Boris", "ask the bank about a loan"]}
```

Window 4, same folder, a Planner that asks who the token is for:

```sh
python3 planner.py --aud
```

The same token there:

```sh
curl -X POST -H "Authorization: Bearer $(cat photos-anna.id)" http://127.0.0.1:8077/phone
```

```text
{"error": "please sign in again"}
```

The reason stays in window 4:

```text
401  made for photos, not for Planner
```

## Level 2. Change one thing

A stranger, `kot77`, writes Anna's address in their own profile and signs in honestly:

```sh
curl -d login=kot77 -d password=kot-test -d email=anna@mail.example http://127.0.0.1:8071/profile
python3 phone.py planner kot77
curl -X POST -H "Authorization: Bearer $(cat planner-kot77.id)" http://127.0.0.1:8077/phone
```

The token is real and made for Planner, and still it opens Anna's list:

```text
{"sub": "kot77", "email": "anna@mail.example"}
...
{"todo": ["buy a gift for Boris", "ask the bank about a loan"]}
```

Fix the way Planner finds a person. Look at the function `find_user` in `planner.py`: what in the token never changes and can't be typed in by the person? Turn that search on, restart window 4 and repeat the last command.

## How to clean up

Press Ctrl+C in all the windows, put `planner.py` back, then:

```sh
rm *.id *.access
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Connection refused` when Planner starts | start `services.py` first |
| `please sign in again` for your own token | `services.py` was restarted and its keys are new: restart Planner too, then run `phone.py` again |
| `Address already in use` | windows of another lesson are still open: Ctrl+C there |

---

<a id="русский"></a>

# Урок 12. OpenID Connect: что сайт узнаёт от кнопки «Войти через Google»

## Что это

Что сайт узнаёт от кнопки «Войти через...». Планировщик хранит списки дел. Сначала он принимает любой настоящий токен, даже выданный для программы с фотографиями. Потом проверяет, для кого токен, но человека всё ещё ищет по почте, а чужой вписывает почту Анны в свой профиль.

`services.py` это сервис входа (порт 8071) и календарь (8072), `planner.py` это сайт, `phone.py` играет программу на телефоне, `tokens.py` подписывает и проверяет токены.

Нужны Python 3.9 или новее, `curl` и `openssl` 3 или новее. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s08-openid-connect
python3 services.py
```

Окно 2, та же папка:

```sh
python3 planner.py
```

Откройте http://127.0.0.1:8073/ и войдите как `anna`, пароль `anna-test`. В окне 2 видны оба токена: access token для календаря, ID token для Планировщика.

Окно 3, та же папка. Анна входит в программу для фото, а хозяин программы несёт этот токен в Планировщик:

```sh
python3 phone.py photos anna
curl -X POST -H "Authorization: Bearer $(cat photos-anna.id)" http://127.0.0.1:8073/phone
```

Токен выдан для `photos`, а Планировщик всё равно открывает список Анны:

```text
photos-anna.id {
...
  "aud": "photos",
  "email": "anna@mail.example",
...
{"todo": ["buy a gift for Boris", "ask the bank about a loan"]}
```

Окно 4, та же папка, Планировщик, который спрашивает, для кого токен:

```sh
python3 planner.py --aud
```

Тот же токен там:

```sh
curl -X POST -H "Authorization: Bearer $(cat photos-anna.id)" http://127.0.0.1:8077/phone
```

```text
{"error": "please sign in again"}
```

Причина остаётся в окне 4:

```text
401  made for photos, not for Planner
```

## Уровень 2. Изменить одно

Чужой, `kot77`, вписывает в свой профиль почту Анны и честно входит:

```sh
curl -d login=kot77 -d password=kot-test -d email=anna@mail.example http://127.0.0.1:8071/profile
python3 phone.py planner kot77
curl -X POST -H "Authorization: Bearer $(cat planner-kot77.id)" http://127.0.0.1:8077/phone
```

Токен настоящий и выдан для Планировщика, а открывается список Анны:

```text
{"sub": "kot77", "email": "anna@mail.example"}
...
{"todo": ["buy a gift for Boris", "ask the bank about a loan"]}
```

Почините поиск человека. Посмотрите в `planner.py` на функцию `find_user`: что в токене не меняется никогда и чего человек не может вписать сам? Включите такой поиск, перезапустите окно 4 и повторите последнюю команду.

## Как убрать за собой

Ctrl+C во всех окнах, `planner.py` верните как было, потом:

```sh
rm *.id *.access
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Connection refused` при запуске Планировщика | сначала запустите `services.py` |
| `please sign in again` на своём токене | `services.py` перезапускали, ключи новые: перезапустите и Планировщик, потом снова `phone.py` |
| `Address already in use` | открыты окна другого урока: Ctrl+C там |

---

## Answer / Ответ

<details>
<summary>English</summary>

The pair of the issuer and `sub`. In `find_user` change `if FIXED:` to `if True:`. Now the person is found by `(iss, sub)`, the stranger is `kot77` whatever address they typed, and gets their own empty list:

```text
{"todo": []}
```

An address can change, and not every sign-in service checks it.

</details>

<details>
<summary>По-русски</summary>

Пара: издатель и `sub`. В `find_user` замените `if FIXED:` на `if True:`. Теперь человека ищут по `(iss, sub)`, чужой остаётся `kot77`, какую бы почту ни вписал, и получает свой пустой список:

```text
{"todo": []}
```

Почта может поменяться, и не каждый сервис входа её проверяет.

</details>
