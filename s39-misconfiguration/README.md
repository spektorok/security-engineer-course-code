English | [Русский](#русский)

# Lesson 28. Nobody Hacked Anything: Security Misconfiguration

## What it is

Nobody breaks anything here. The admin panel has no lock, its password comes from the installation guide, the error page shows the code and the database password, and when the rights service falls down, the site lets everybody in. Four settings, four fixes.

`before.py` and `after.py` differ only in those four places, `common.py` is the site, `rights.py` is a small service that says who may see what. `ask.py` asks for a page under a name, `test_site.py` checks all four.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

`before.py` is open on purpose. All names, sums and passwords are made up, the "database address" leads nowhere. Trying default passwords on somebody else's panel is a break-in, even if it isn't locked.

## Level 1. Repeat the lesson

Window 1, the site:

```sh
cd s39-misconfiguration
python3 before.py
```

Window 2, same folder, the rights service:

```sh
python3 rights.py
```

Window 3, same folder. The panel, the password from the guide, and an error page:

```sh
python3 ask.py nobody /admin
python3 ask.py admin /admin/export
python3 ask.py anna /invoices/1003
```

All three say too much:

```text
200 ADMIN PANEL
...
200 1001 anna 120
...
500 KeyError: 'sum'
...
  DATABASE = db://invoices:TRAINING-ONLY@10.0.0.5
```

Now Anna asks for Boris's invoice:

```sh
python3 ask.py anna /invoices/1004
```

```text
403 this invoice is not yours
```

Press Ctrl+C in window 2, the rights service is down. Ask again:

```text
200 invoice 1004: 2750 USD
```

Press Ctrl+C in window 1 and start the fixed version, the rights service is still down:

```sh
python3 after.py
```

The same question:

```text
503 cannot check your rights now, try again later
```

And window 1 calls for help:

```text
ALARM  the rights service does not answer
```

Start `python3 rights.py` in window 2 again, and the answer is an honest `403`.

## Level 2. Change one thing

Stop `rights.py` in window 2 and run the test:

```sh
python3 test_site.py
```

It says `problems: 0`. Now in `after.py` change `raise DoNotKnow` to `return False`. The door is shut, it even looks stricter. Restart `after.py` and run the test again. What's wrong with it? Then put it back.

## How to clean up

Press Ctrl+C in windows 1 and 2. The invoices and the password were in memory.

## If something goes wrong

| You see | What to do |
|---|---|
| invoice 1004 opens at once | `rights.py` isn't running, so the site has already "opened when broken" |
| `401 wrong name or password` for `admin` | that's right for `after.py`. The password is printed in window 1, add it as the third word: `python3 ask.py admin /admin/export PASSWORD` |

---

<a id="русский"></a>

# Урок 28. Ничего не взламывали: неверная настройка

## Что это

Здесь никто ничего не взламывает. Панель администратора не заперта, пароль к ней из инструкции по установке, страница ошибки показывает код и пароль базы, а когда падает сервис прав, сайт пускает всех. Четыре настройки, четыре починки.

`before.py` и `after.py` отличаются только этими четырьмя местами, `common.py` это сайт, `rights.py` маленький сервис, который говорит, кому что можно. `ask.py` просит страницу под нужным именем, `test_site.py` проверяет все четыре места.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py` открыт нарочно. Имена, суммы и пароли выдуманы, «адрес базы» никуда не ведёт. Пробовать пароли по умолчанию в чужой панели это взлом, даже если она не заперта.

## Уровень 1. Повторить показ

Окно 1, сайт:

```sh
cd s39-misconfiguration
python3 before.py
```

Окно 2, та же папка, сервис прав:

```sh
python3 rights.py
```

Окно 3, та же папка. Панель, пароль из инструкции и страница ошибки:

```sh
python3 ask.py nobody /admin
python3 ask.py admin /admin/export
python3 ask.py anna /invoices/1003
```

Все три говорят лишнее:

```text
200 ADMIN PANEL
...
200 1001 anna 120
...
500 KeyError: 'sum'
...
  DATABASE = db://invoices:TRAINING-ONLY@10.0.0.5
```

Теперь Анна просит счёт Бориса:

```sh
python3 ask.py anna /invoices/1004
```

```text
403 this invoice is not yours
```

Ctrl+C в окне 2, сервис прав упал. Спросите ещё раз:

```text
200 invoice 1004: 2750 USD
```

Ctrl+C в окне 1, запустите исправленную версию, сервис прав всё ещё лежит:

```sh
python3 after.py
```

Тот же вопрос:

```text
503 cannot check your rights now, try again later
```

А окно 1 зовёт на помощь:

```text
ALARM  the rights service does not answer
```

Снова запустите `python3 rights.py` в окне 2, и ответ будет честным `403`.

## Уровень 2. Изменить одно

Остановите `rights.py` в окне 2 и запустите тест:

```sh
python3 test_site.py
```

Он говорит `problems: 0`. Теперь в `after.py` замените `raise DoNotKnow` на `return False`. Дверь закрыта, кажется, так даже строже. Перезапустите `after.py` и снова запустите тест. Что с этим не так? Потом верните как было.

## Как убрать за собой

Ctrl+C в окнах 1 и 2. Счета и пароль жили в памяти.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| счёт 1004 открылся сразу | не запущен `rights.py`, и сайт уже «открылся при поломке» |
| `401 wrong name or password` у `admin` | для `after.py` так и должно быть. Пароль напечатан в окне 1, добавьте его третьим словом: `python3 ask.py admin /admin/export ПАРОЛЬ` |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
HOLE 403 anna and her own invoice
problems: 1
```

Anna was told that her own invoice isn't hers. That's a lie: the site doesn't know. "No" and "I don't know" are different answers. The second one keeps the door shut, tells the truth and raises an alarm.

</details>

<details>
<summary>По-русски</summary>

```text
HOLE 403 anna and her own invoice
problems: 1
```

Анне сказали, что её собственный счёт не её. Это неправда: сайт просто не знает. «Нет» и «не знаю» это разные ответы. Второй тоже держит дверь закрытой, но говорит правду и поднимает тревогу.

</details>
