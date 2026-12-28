English | [Русский](#русский)

# Lesson 23. XSS: Someone Else's Code on Your Page

## What it is

A client leaves a note on an invoice, and the note turns out to be code. It runs in the accountant's browser, on the accountant's page, and reads a report that the client may not see. The fix is to write every word of a person in its safe form.

`before.py` glues notes into the page, `words.py` throws the word `script` away (a bad repair), `after.py` is fixed. `note.py` leaves a note as Anna, `test_page.py` tries strange words in every place on the page. `stranger.py` is a page from another origin: it asks for the same report, and the browser doesn't give it the answer.

You need Python 3.9 or newer and any browser. On Windows use WSL, see the [main README](../README.md#windows).

`before.py` and `words.py` are broken on purpose. Leave notes with code only on your own pages, never on somebody else's site.

## Level 1. Repeat the lesson

Window 1, the page with a hole:

```sh
cd s21-xss
python3 before.py
```

Window 2, same folder. Anna leaves a note with code in it:

```sh
python3 note.py code
```

The page gives it back as it is:

```text
Anna writes:  <script>fetch("/report").then(a => a.text()).then(t => document.body.append(t))</script>
Olga gets:    <i><script>fetch("/report").then(a => a.text()).then(t => document.body.append(t))</script></i>
```

Open http://127.0.0.1:8021 in the browser and sign in as `olga`, password `olga-test`. The code from the note has read Olga's report and put it at the bottom of the page:

```text
report: 9520 USD
```

A test sees the same without a browser:

```sh
python3 test_page.py
```

```text
problems: 6
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Run `python3 note.py code` again and sign in once more. Now the code is a text in the note, and there's no report at the bottom:

```text
Olga gets:    <i>&lt;script&gt;fetch(&quot;/report&quot;).then(a =&gt; a.text()).then(t =&gt; document.body.append(t))&lt;/script&gt;</i>
```

## Level 2. Change one thing

Add a new place for a person's words. In `after.py`, in the function `search_html`, put this at the end of the line, before the last quote:

```python
<p>You searched: {text}</p>
```

Restart the service and run the test:

```sh
python3 test_page.py
```

How many problems will it find, and in which place of the page? Fix the line so that the test says `problems: 0`.

## How to clean up

Press Ctrl+C in window 1 and close the tab. The notes were in memory and are gone.

## If something goes wrong

| You see | What to do |
|---|---|
| the page asks you to sign in | the service was restarted, sign in again |
| no report at the bottom of `before.py` | refresh the page, check that window 1 runs `before.py` without `--csp` |
| `You are anna` | Anna doesn't get the report. Sign in as `olga` in a private window |
| the test shows the old number | the file is saved, but the service wasn't restarted |

---

<a id="русский"></a>

# Урок 23. XSS: чужой код на вашей странице

## Что это

Клиент оставляет заметку к счёту, а заметка оказывается кодом. Он работает в браузере бухгалтера, на странице бухгалтера, и читает отчёт, который клиенту не положен. Починка: каждое слово человека писать в безопасном виде.

`before.py` вклеивает заметки в страницу, `words.py` выбрасывает слово `script` (плохая починка), `after.py` исправлен. `note.py` оставляет заметку от имени Анны, `test_page.py` пробует странные слова в каждом месте страницы. `stranger.py` это страница с другого адреса: она просит тот же отчёт, и браузер ей ответ не отдаёт.

Нужны Python 3.9 или новее и любой браузер. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py` и `words.py` сломаны нарочно. Заметки с кодом оставляйте только на своих страницах, никогда на чужом сайте.

## Уровень 1. Повторить показ

Окно 1, страница с дырой:

```sh
cd s21-xss
python3 before.py
```

Окно 2, та же папка. Анна оставляет заметку, в которой код:

```sh
python3 note.py code
```

Страница отдаёт его как есть:

```text
Anna writes:  <script>fetch("/report").then(a => a.text()).then(t => document.body.append(t))</script>
Olga gets:    <i><script>fetch("/report").then(a => a.text()).then(t => document.body.append(t))</script></i>
```

Откройте в браузере http://127.0.0.1:8021 и войдите: `olga`, пароль `olga-test`. Код из заметки прочитал отчёт Ольги и дописал его внизу страницы:

```text
report: 9520 USD
```

То же самое видит тест, без браузера:

```sh
python3 test_page.py
```

```text
problems: 6
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Снова `python3 note.py code` и ещё раз войдите. Теперь код это просто текст в заметке, а отчёта внизу нет:

```text
Olga gets:    <i>&lt;script&gt;fetch(&quot;/report&quot;).then(a =&gt; a.text()).then(t =&gt; document.body.append(t))&lt;/script&gt;</i>
```

## Уровень 2. Изменить одно

Добавьте на страницу ещё одно место для слов человека. В `after.py`, в функции `search_html`, допишите в конец строки, перед последней кавычкой:

```python
<p>You searched: {text}</p>
```

Перезапустите сервис и запустите тест:

```sh
python3 test_page.py
```

Сколько проблем он найдёт и в каком месте страницы? Исправьте строку так, чтобы тест сказал `problems: 0`.

## Как убрать за собой

Ctrl+C в окне 1, закройте вкладку. Заметки жили в памяти и исчезли.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| страница просит войти | сервис перезапускали, войдите ещё раз |
| в `before.py` внизу нет отчёта | обновите страницу, проверьте, что в окне 1 `before.py` без `--csp` |
| `You are anna` | Анне отчёт не дают. Войдите как `olga` в приватном окне |
| тест показывает прежнее число | файл сохранили, а сервис не перезапустили |

---

## Answer / Ответ

<details>
<summary>English</summary>

Three, all of them in the search line:

```text
HOLE search <b>urgent</b>
HOLE search <img src="x" onerror="1">
HOLE search " onmouseover="1
problems: 3
```

The fix is `{escape(text)}` instead of `{text}`:

```text
problems: 0
```

Every new place needs it. That's why real projects use a template engine that does it by default.

</details>

<details>
<summary>По-русски</summary>

Три, все в строках `search`:

```text
HOLE search <b>urgent</b>
HOLE search <img src="x" onerror="1">
HOLE search " onmouseover="1
problems: 3
```

Починка: `{escape(text)}` вместо `{text}`:

```text
problems: 0
```

Это нужно в каждом новом месте. Поэтому в настоящих проектах берут шаблоны, которые делают это сами.

</details>
