English | [Русский](#русский)

# Lesson 25. The CORS Error: What You Open When You Fix It

## What it is

Two pages on two other addresses want to read a report from the invoice service. One is our new panel, the other is an old promo page that a stranger has taken over. You decide which of them the browser gives the answer to, and see that a careless rule gives it to both.

`before.py` allows nobody, `star.py` answers `*`, `mirror.py` repeats whatever name it's given (the hole), `after.py` has a list. `pages.py` serves both pages, `test_cors.py` asks as six different origins.

You need Python 3.9 or newer and any browser. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the service that allows everybody by name:

```sh
cd s23-cors
python3 mirror.py
```

Window 2, same folder, both pages:

```sh
python3 pages.py
```

1. Open http://127.0.0.1:8023 and sign in as `olga`, password `olga-test`.
2. In the same browser open http://127.0.0.1:8223, the old promo page, and click "Read the report".

A stranger's page reads Olga's report:

```text
I can read: report: 9520 USD in 2 invoices
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Sign in again and click the same button:

```text
The browser did not give me the answer
```

Look into window 1: the server did answer. It's the browser that keeps the answer from the page:

```text
GET /report  200  report: 9520 USD in 2 invoices
    Origin: http://127.0.0.1:8223
    answer: Access-Control-Allow-Origin: -
```

On http://127.0.0.1:8123, our panel, the report can still be read.

## Level 2. Change one thing

Window 3, same folder. With `after.py` the test says `problems: 0`:

```sh
python3 test_cors.py
```

In `after.py` change the condition `if origin in FRIENDS` to `if origin.startswith("http://127.0.0.1:8123")`. The panel works, everything looks fine. Restart the service and run the test again. Who else gets in now? Then put it back.

## How to clean up

Press Ctrl+C in windows 1 and 2 and close the tabs. Everything was in memory.

## If something goes wrong

| You see | What to do |
|---|---|
| `the report is for the accountant only` | sign in again in the same browser: a restart signs you out |
| the report can't be read with `mirror.py` either | you opened `localhost` instead of `127.0.0.1`. For a browser that's another site, and the cookie isn't sent |

---

<a id="русский"></a>

# Урок 25. Ошибка CORS: что вы открываете, когда её чините

## Что это

Две страницы с двух других адресов хотят прочитать отчёт из сервиса счетов. Одна наша новая панель, другая старая страница акции, которой завладел чужой. Вы решаете, кому из них браузер отдаст ответ, и видите, что небрежное правило отдаёт его обеим.

`before.py` не разрешает никому, `star.py` отвечает `*`, `mirror.py` повторяет любое названное имя (это дыра), в `after.py` список. `pages.py` показывает обе страницы, `test_cors.py` спрашивает от имени шести разных адресов.

Нужны Python 3.9 или новее и любой браузер. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, сервис, который разрешает каждому по имени:

```sh
cd s23-cors
python3 mirror.py
```

Окно 2, та же папка, обе страницы:

```sh
python3 pages.py
```

1. Откройте http://127.0.0.1:8023 и войдите: `olga`, пароль `olga-test`.
2. В этом же браузере откройте http://127.0.0.1:8223, старую страницу акции, и нажмите "Read the report".

Чужая страница читает отчёт Ольги:

```text
I can read: report: 9520 USD in 2 invoices
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Войдите ещё раз и нажмите ту же кнопку:

```text
The browser did not give me the answer
```

Посмотрите в окно 1: сервер ответил. Ответ не отдаёт странице именно браузер:

```text
GET /report  200  report: 9520 USD in 2 invoices
    Origin: http://127.0.0.1:8223
    answer: Access-Control-Allow-Origin: -
```

На http://127.0.0.1:8123, в нашей панели, отчёт по-прежнему читается.

## Уровень 2. Изменить одно

Окно 3, та же папка. С `after.py` тест говорит `problems: 0`:

```sh
python3 test_cors.py
```

В `after.py` замените условие `if origin in FRIENDS` на `if origin.startswith("http://127.0.0.1:8123")`. Панель работает, на глаз всё хорошо. Перезапустите сервис и снова запустите тест. Кто ещё теперь проходит? Потом верните как было.

## Как убрать за собой

Ctrl+C в окнах 1 и 2, закройте вкладки. Всё жило в памяти.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `the report is for the accountant only` | войдите ещё раз в этом же браузере: после перезапуска вход пропадает |
| отчёт не читается и с `mirror.py` | открыли `localhost` вместо `127.0.0.1`. Для браузера это другой сайт, cookie туда не идёт |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
ok   http://127.0.0.1:8123 -> http://127.0.0.1:8123
ok   http://127.0.0.1:8223 -> no permission
HOLE http://127.0.0.1:81230 -> http://127.0.0.1:81230
HOLE http://127.0.0.1:8123.evil.example -> http://127.0.0.1:8123.evil.example
...
problems: 2
```

Both names start with the right letters and belong to somebody else: another port, and a domain that anyone can register. Compare the whole address with a list.

And CORS doesn't protect the server: `curl` reads the report with Olga's cookie whatever the rule says. It only tells a browser which pages may see the answer.

</details>

<details>
<summary>По-русски</summary>

```text
ok   http://127.0.0.1:8123 -> http://127.0.0.1:8123
ok   http://127.0.0.1:8223 -> no permission
HOLE http://127.0.0.1:81230 -> http://127.0.0.1:81230
HOLE http://127.0.0.1:8123.evil.example -> http://127.0.0.1:8123.evil.example
...
problems: 2
```

Оба имени начинаются с правильных букв, а принадлежат другим: другой порт и домен, который может зарегистрировать кто угодно. Сравнивайте адрес целиком, со списком.

И сервер CORS не защищает: `curl` с cookie Ольги прочитает отчёт при любом правиле. Он только говорит браузеру, каким страницам можно видеть ответ.

</details>
