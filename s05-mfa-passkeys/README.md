English | [Русский](#русский)

# Lesson 9. MFA and Passkeys: What Stops Phishing and What Doesn't

## What it is

One phishing trick against four kinds of second step: a text message, a code from an app, a push with a number, and a passkey. Then two ways around the strong one: "your key doesn't work today, use a text message" and a call to support.

`shop.py` is the shop's sign-in, `relay.py` plays the scenes, `passkey.py` holds the check on the server and a pretend key for the terminal.

You need Python 3.9 or newer and `openssl`, nothing to install on a Mac. The key in this lesson can't work without `openssl`. On Windows use WSL, see the [main README](../README.md#windows).

Anna, the pretending page, the shop and the caller are all played by the files in this folder, on 127.0.0.1. There's no copy of a real site here and nothing that works against one. Never show such a page to other people.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s05-mfa-passkeys
python3 shop.py
```

Window 2, same folder, seven scenes. Read each one, it's a short conversation:

```sh
python3 relay.py stolen
python3 relay.py sms
python3 relay.py totp
python3 relay.py push
python3 relay.py passkey
python3 relay.py downgrade
python3 relay.py support
```

The last lines, in the same order. Five times somebody gets in:

```text
RESULT    the stranger got nothing
RESULT    the fake page got into Anna's account
RESULT    the fake page got into Anna's account
RESULT    the fake page got into Anna's account
RESULT    the fake page got nothing
RESULT    the fake page got into Anna's account
RESULT    the caller got into Anna's account
```

Press Ctrl+C in window 1. In the strict version whoever has a passkey signs in with the passkey only, and support calls back:

```sh
python3 shop.py --strict
```

Window 2, the two ways around, and Anna herself:

```sh
python3 relay.py downgrade
python3 relay.py support
python3 relay.py owner
```

```text
RESULT    the fake page got nothing
RESULT    the caller got nothing, and Anna knows somebody tried
RESULT    Anna sees her account: {'hello': 'anna', 'invoice': 1001, 'sum': 120}
```

You can try the key in Chrome too: open `http://shop.localhost:8805`, make a passkey, then open `http://shop-login.localhost:8806` and ask for the same key there.

## Level 2. Change one thing

Look at your own main account, usually it's your mail.

1. Open its security page. Write down which second step you use and which spare ones are turned on.
2. For each one, find its scene above: would the trick work?
3. Find out how this account is recovered when everything is lost.

Which of these ways in is the weakest?

Careful: don't turn off text messages until you have a second key or saved backup codes. Otherwise you lock yourself out.

## How to clean up

Press Ctrl+C in window 1. The folder stays as it was. The practice keys were in the system's temp folder, in `s05-...`, and each program deletes its own when it stops.

## If something goes wrong

| You see | What to do |
|---|---|
| `Address already in use` | the first shop is still running: Ctrl+C in its window, then `--strict` |
| the downgrade still works after `--strict` | that's the old shop, restart it in window 1 |
| no spare ways on your account's security page | look for "recovery" or "backup codes" |

---

<a id="русский"></a>

# Урок 9. MFA и passkey: что остановит фишинг, а что нет

## Что это

Один и тот же фишинг против четырёх вторых шагов: СМС, код из приложения, push с числом и passkey. Потом два обхода сильного: «ваш ключ сегодня не работает, возьмите СМС» и звонок в поддержку.

`shop.py` это вход в магазин, `relay.py` играет сцены, в `passkey.py` проверка на сервере и ключ для терминала.

Нужны Python 3.9 или новее и `openssl`, на Mac ставить ничего не надо. Без `openssl` ключ в этом уроке не заработает. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Анну, поддельную страницу, магазин и звонящего играют файлы этой папки, всё на 127.0.0.1. Копии настоящего сайта здесь нет, и против чужих сайтов эти файлы не годятся. Другим людям такую страницу не показывают.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s05-mfa-passkeys
python3 shop.py
```

Окно 2, та же папка, семь сцен. Прочитайте каждую, это короткий разговор:

```sh
python3 relay.py stolen
python3 relay.py sms
python3 relay.py totp
python3 relay.py push
python3 relay.py passkey
python3 relay.py downgrade
python3 relay.py support
```

Последние строки по порядку. Пять раз внутрь попадает чужой:

```text
RESULT    the stranger got nothing
RESULT    the fake page got into Anna's account
RESULT    the fake page got into Anna's account
RESULT    the fake page got into Anna's account
RESULT    the fake page got nothing
RESULT    the fake page got into Anna's account
RESULT    the caller got into Anna's account
```

Ctrl+C в окне 1. В строгой версии тот, у кого есть passkey, входит только с ним, а поддержка перезванивает:

```sh
python3 shop.py --strict
```

Окно 2, два обхода и сама Анна:

```sh
python3 relay.py downgrade
python3 relay.py support
python3 relay.py owner
```

```text
RESULT    the fake page got nothing
RESULT    the caller got nothing, and Anna knows somebody tried
RESULT    Anna sees her account: {'hello': 'anna', 'invoice': 1001, 'sum': 120}
```

Ключ можно попробовать и в Chrome: откройте `http://shop.localhost:8805`, сделайте passkey, потом откройте `http://shop-login.localhost:8806` и попросите там тот же ключ.

## Уровень 2. Изменить одно

Проверьте свой главный аккаунт, обычно это почта.

1. Откройте раздел безопасности. Выпишите, каким вторым способом вы входите и какие запасные включены.
2. Для каждого найдите сцену выше: сработал бы этот приём?
3. Узнайте, как этот аккаунт восстанавливают, если всё потеряно.

Какой из этих входов самый слабый?

Осторожно: не отключайте СМС, пока нет второго ключа или сохранённых резервных кодов. Иначе запрёте себя снаружи.

## Как убрать за собой

Ctrl+C в окне 1. В папке урока ничего не остаётся. Учебные ключи лежали во временной папке системы, в `s05-...`, и каждая программа удаляет свои, когда останавливается.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Address already in use` | первый магазин ещё работает: Ctrl+C в его окне, потом `--strict` |
| откат проходит и после `--strict` | это старый магазин, перезапустите его в окне 1 |
| в аккаунте не видно запасных способов | поищите «восстановление» или «резервные коды» |

---

## Answer / Ответ

<details>
<summary>English</summary>

A text message, a code from an app and a push with a number all pass through the fake page. A passkey doesn't: the browser won't use the key of one address on another.

Your sign-in is as strong as its weakest way in, not its best one. Usually that's a text message left "just in case" or the recovery by phone.

</details>

<details>
<summary>По-русски</summary>

СМС, код из приложения и push с числом проходят через поддельную страницу. Passkey не проходит: браузер не даст ключ одного адреса другому.

Вход настолько крепок, насколько крепок самый слабый способ, а не самый лучший. Чаще всего это СМС, оставленная «на всякий случай», или восстановление по телефону.

</details>
