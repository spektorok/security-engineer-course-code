English | [Русский](#русский)

# Lesson 22. SQL Injection: How One Quote Mark Opens a Whole Database

## What it is

Search in an invoice service. The words of a person are glued into the query, so a search for a word with a quote breaks the page, and a search for the right words shows somebody else's invoice. The fix is to send the query and the words separately.

`before.py` glues, `quotes.py` throws the quotes away (a bad repair), `after.py` uses parameters. `ask.py` signs in and asks, `test_search.py` tries strange words, `sort_try.py` shows why the name of a column can't be a parameter. The database lives in memory.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

`before.py` and `quotes.py` are broken on purpose. Try these words only on your own service or where the owner allowed it in writing.

## Level 1. Repeat the lesson

Window 1, the old version. It prints every query it sends to the database:

```sh
cd s20-sql-injection
python3 before.py
```

Window 2, same folder. Anna searches in her own invoices:

```sh
python3 ask.py anna text "paper"
python3 ask.py anna text "O'Neil"
python3 ask.py anna text "' OR 1=1 --"
```

An ordinary word, a name with an apostrophe, and words that change the query. The second invoice in the last answer isn't Anna's:

```text
200 found: 1
    1001 anna 120
500 something broke
200 found: 2
    1001 anna 120
    1002 boris 9400
```

Window 1 shows what the database got the third time. Everything after `--` is a comment for it:

```text
SQL    SELECT id, owner, sum FROM invoices WHERE owner = 'anna' AND sum >= 0 AND note LIKE '%' OR 1=1 --%'
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Ask the same three questions. O'Neil is found, the stranger's invoice isn't:

```text
200 found: 1
    1001 anna 120
200 found: 1
    1001 anna 120
200 found: 0
```

## Keep for the last lesson

Save the answer to `' OR 1=1 --` twice in `my-work/s20-sql.txt`: `found: 2` from `before.py` and `found: 0` from `after.py`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

Olga, the accountant, wants her report sorted by owner, Z to A. The name of a column can't travel as a parameter, so `after.py` keeps a list of what may be asked. Add `owner` to it, restart, and check:

```sh
python3 ask.py olga sort owner
python3 test_search.py
```

Boris has to come first, then Anna, and the last line has to say `problems: 0`.

If you want more: put the hole back. Let the query take the word from the address as it is, remove the check next to it, restart, run the test. Will it notice? Then put everything back.

## How to clean up

Press Ctrl+C in window 1. The database was in memory and is gone.

## If something goes wrong

| You see | What to do |
|---|---|
| `found: 0` where you expected 2 | window 1 is running `after.py`, not `before.py` |
| the same answers after your edit | the service wasn't restarted |
| the shell waits with `quote>` or `>` | the quotes got changed on the way: copy the whole line, straight quotes only. Ctrl+C to get out |

---

<a id="русский"></a>

# Урок 22. SQL injection: как одна кавычка открывает всю базу

## Что это

Поиск в сервисе счетов. Слова человека вклеиваются прямо в запрос, поэтому поиск слова с кавычкой ломает страницу, а поиск правильно подобранных слов показывает чужой счёт. Починка: отправлять запрос и слова отдельно.

`before.py` вклеивает, `quotes.py` выбрасывает кавычки (плохая починка), `after.py` передаёт параметры. `ask.py` входит и спрашивает, `test_search.py` пробует странные слова, `sort_try.py` показывает, почему название колонки параметром не передать. База живёт в памяти.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py` и `quotes.py` сломаны нарочно. Такие слова пробуют только на своём сервисе или там, где владелец разрешил письменно.

## Уровень 1. Повторить показ

Окно 1, старая версия. Она печатает каждый запрос к базе:

```sh
cd s20-sql-injection
python3 before.py
```

Окно 2, та же папка. Анна ищет в своих счетах:

```sh
python3 ask.py anna text "paper"
python3 ask.py anna text "O'Neil"
python3 ask.py anna text "' OR 1=1 --"
```

Обычное слово, фамилия с апострофом и слова, которые меняют сам запрос. Второй счёт в последнем ответе не Анны:

```text
200 found: 1
    1001 anna 120
500 something broke
200 found: 2
    1001 anna 120
    1002 boris 9400
```

В окне 1 видно, что база получила в третий раз. Всё после `--` для неё комментарий:

```text
SQL    SELECT id, owner, sum FROM invoices WHERE owner = 'anna' AND sum >= 0 AND note LIKE '%' OR 1=1 --%'
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Задайте те же три вопроса. О'Нил нашёлся, чужой счёт нет:

```text
200 found: 1
    1001 anna 120
200 found: 1
    1001 anna 120
200 found: 0
```

## В папку работ

Сохраните в `my-work/s20-sql.txt` ответ на `' OR 1=1 --` дважды: `found: 2` от `before.py` и `found: 0` от `after.py`. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Бухгалтер Ольга хочет отчёт по владельцам, от Я до А. Название колонки параметром не передать, поэтому в `after.py` есть список того, что можно спросить. Добавьте в него `owner`, перезапустите и проверьте:

```sh
python3 ask.py olga sort owner
python3 test_search.py
```

Первым должен быть Борис, потом Анна, а в последней строке `problems: 0`.

Хотите труднее: верните дыру. Пусть запрос берёт слово из адреса как есть, уберите проверку рядом, перезапустите и запустите тест. Заметит ли он? Потом верните всё назад.

## Как убрать за собой

Ctrl+C в окне 1. База жила в памяти и исчезла.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `found: 0` там, где ждали 2 | в окне 1 работает `after.py`, а не `before.py` |
| после правки ответы прежние | сервис не перезапустили |
| терминал ждёт и пишет `quote>` или `>` | кавычки испортились при копировании: копируйте строку целиком, кавычки прямые. Выйти: Ctrl+C |

---

## Answer / Ответ

<details>
<summary>English</summary>

In `after.py`:

```python
SORTS = {"id": "id", "sum": "sum DESC", "owner": "owner DESC"}
```

```text
200 found: 2
    1002 boris 9400
    1001 anna 120
...
problems: 0
```

The extra step: in the query write `ORDER BY {asked.get('sort', 'id')}` and delete the two lines from `if order is None`. The test sees it, because a column that doesn't exist now reaches the database:

```text
BAD  500 sort no_such_column
problems: 1
```

</details>

<details>
<summary>По-русски</summary>

В `after.py`:

```python
SORTS = {"id": "id", "sum": "sum DESC", "owner": "owner DESC"}
```

```text
200 found: 2
    1002 boris 9400
    1001 anna 120
...
problems: 0
```

Дополнительный шаг: в запросе напишите `ORDER BY {asked.get('sort', 'id')}` и удалите две строки, начиная с `if order is None`. Тест это видит, потому что несуществующая колонка теперь доходит до базы:

```text
BAD  500 sort no_such_column
problems: 1
```

</details>
