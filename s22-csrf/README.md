English | [Русский](#русский)

# Lesson 24. CSRF: One Click on Their Page Sent Your Money

## What it is

Olga is signed in to the invoice service and clicks a button on a page with holiday photos. The button sends 9400 USD to a stranger's card, because the browser adds Olga's cookie by itself. You see the protection grow layer by layer.

`before.py` has no protection, `lax.py` adds `SameSite=Lax`, `tokens.py` adds a secret number to the form, `after.py` also asks the browser where the click was made. `stranger.py` is the page with the button, `test_refund.py` tries five requests. All the money and cards are made up.

You need Python 3.9 or newer and any browser. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, no protection:

```sh
cd s22-csrf
python3 before.py
```

Window 2, same folder, somebody else's page:

```sh
python3 stranger.py
```

1. Open http://127.0.0.1:8022 and sign in as `olga`, password `olga-test`.
2. In the same browser open http://127.0.0.1:8122 and click "Show the photos".

The money is gone:

```text
refund sent: 9400 USD to CARD-STRANGER
```

Window 1 knows where the click came from, it just doesn't ask:

```text
200 olga    refund sent: 9400 USD to CARD-STRANGER   | Sec-Fetch-Site: same-site, Origin: http://127.0.0.1:8122
```

Window 3, same folder, the same thing as a test:

```sh
python3 test_refund.py
```

```text
ok   200 our page
ok   200 our page, an old browser
HOLE 200 no number in the form
HOLE 200 a neighbor who knows the number
HOLE 200 a stranger, an old browser
problems: 3
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Sign in again and repeat the click:

```text
this request did not come from our page
```

## Level 2. Change one thing

In window 3 the test now says `problems: 0`:

```sh
python3 test_refund.py
```

In `after.py` change `== "same-origin"` to `!= "cross-site"`. It looks like the same thing. Restart the service in window 1 and run the test again. Which request got through, and why? Then put it back.

## How to clean up

Press Ctrl+C in windows 1 and 2 and close the tabs. Everything was in memory.

## If something goes wrong

| You see | What to do |
|---|---|
| `sign in first` instead of the money | sign in again in the same browser, the service may have been restarted |
| http://localhost:8122 doesn't work with `before.py` | your browser set `Lax` by itself. Use the neighbor, http://127.0.0.1:8122 |
| the test ends with `NoneType` | window 1 runs another program, not one of the four versions |

---

<a id="русский"></a>

# Урок 24. CSRF: чужая кнопка отправила ваши деньги

## Что это

Ольга вошла в сервис счетов и нажимает кнопку на странице с фотографиями из отпуска. Кнопка отправляет 9400 USD на чужую карту, потому что cookie Ольги браузер добавляет сам. Вы видите, как защита растёт слой за слоем.

`before.py` без защиты, `lax.py` добавляет `SameSite=Lax`, `tokens.py` секретный номер в форме, `after.py` ещё и спрашивает у браузера, где нажали. `stranger.py` это страница с кнопкой, `test_refund.py` пробует пять запросов. Деньги и карты выдуманы.

Нужны Python 3.9 или новее и любой браузер. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, защиты нет:

```sh
cd s22-csrf
python3 before.py
```

Окно 2, та же папка, чужая страница:

```sh
python3 stranger.py
```

1. Откройте http://127.0.0.1:8022 и войдите: `olga`, пароль `olga-test`.
2. В этом же браузере откройте http://127.0.0.1:8122 и нажмите "Show the photos".

Деньги ушли:

```text
refund sent: 9400 USD to CARD-STRANGER
```

Окно 1 знает, где нажали, просто не спрашивает:

```text
200 olga    refund sent: 9400 USD to CARD-STRANGER   | Sec-Fetch-Site: same-site, Origin: http://127.0.0.1:8122
```

Окно 3, та же папка, то же самое тестом:

```sh
python3 test_refund.py
```

```text
ok   200 our page
ok   200 our page, an old browser
HOLE 200 no number in the form
HOLE 200 a neighbor who knows the number
HOLE 200 a stranger, an old browser
problems: 3
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Войдите ещё раз и повторите щелчок:

```text
this request did not come from our page
```

## Уровень 2. Изменить одно

В окне 3 тест теперь говорит `problems: 0`:

```sh
python3 test_refund.py
```

В `after.py` замените `== "same-origin"` на `!= "cross-site"`. Кажется, что это одно и то же. Перезапустите сервис в окне 1 и снова запустите тест. Какой запрос прошёл и почему? Потом верните как было.

## Как убрать за собой

Ctrl+C в окнах 1 и 2, закройте вкладки. Всё жило в памяти.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `sign in first` вместо денег | войдите ещё раз в этом же браузере, сервис могли перезапустить |
| с `before.py` не срабатывает http://localhost:8122 | браузер сам поставил `Lax`. Возьмите соседа, http://127.0.0.1:8122 |
| тест падает с `NoneType` | в окне 1 другая программа, а не одна из четырёх версий |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
HOLE 200 a neighbor who knows the number
problems: 1
```

There's a third value, `same-site`: another port or another subdomain of the same site. It isn't `cross-site`, so the neighbor walks in. Say what you allow, not what you forbid.

</details>

<details>
<summary>По-русски</summary>

```text
HOLE 200 a neighbor who knows the number
problems: 1
```

Есть третье значение, `same-site`: другой порт или другой поддомен того же сайта. Это не `cross-site`, поэтому сосед проходит. Пишите, что разрешено, а не что запрещено.

</details>
