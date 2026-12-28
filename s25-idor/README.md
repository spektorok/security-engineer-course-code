English | [Русский](#русский)

# Lesson 21. IDOR: How Someone Else's Invoice Opens by Its Number

## What it is

The invoice service from lesson s03, one version later. Its first door was closed there, and three more to the same invoice stayed open: the file, the copy by email and the address for the phone app. You find them with a test, see how one function closes them all, and add a fifth door.

`before.py` has the holes, `after.py` is fixed, `common.py` holds people, sign-in and the rule, `test_doors.py` knocks on every door as Boris, as Anna and as a guest.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

`before.py` is broken on purpose. Test only your own services this way, or somebody else's with their written permission.

## Level 1. Repeat the lesson

Window 1, the version with holes:

```sh
cd s25-idor
python3 before.py
```

Window 2, same folder. The test knocks on every door of Boris's invoice:

```sh
python3 test_doors.py
```

`200` for Anna means that she got somebody else's invoice:

```text
door of invoice 1002            boris   anna  guest
GET /invoices/1002                200    403    401   ok
GET /invoices/1002/file           200    200    401   HOLE
POST /invoices/1002/send          200    200    401   HOLE
GET /users/ME/invoices/1002       200    200    401   HOLE
holes: 3
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Window 2:

```sh
python3 test_doors.py
```

```text
GET /users/ME/invoices/1002       200    404    401   ok
holes: 0
```

## Keep for the last lesson

Keep the whole output of `python3 test_doors.py` twice, with `before.py` and with `after.py`, in `my-work/s25-doors.txt`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

The fifth door deletes an invoice.

1. In `before.py` add `DELETE /invoices/<number>` without a check: it removes the invoice from `INVOICES`. In `test_doors.py` add the line below as the last one in `DOORS`. Restart the server, run the test. You should get `holes: 4`.

```python
    ("DELETE", "/invoices/1002"),
```

2. Add the same door to `after.py`, this time through `get_invoice(user, "delete", number)`, and let the rule in `common.py` say that only the owner deletes. You should get `holes: 0`.

Restart the server before every test: a deleted invoice doesn't come back by itself.

## How to clean up

Press Ctrl+C in window 1. The files you changed can stay as they are, nothing else was made.

## If something goes wrong

| You see | What to do |
|---|---|
| Anna gets `200` on `DELETE` in `after.py` | your door takes the invoice past `get_invoice` |
| Boris gets `404` in `after.py` | the invoice was deleted by the last test: restart the server |
| `holes: 1` in `after.py` | the rule in `common.py` doesn't know `delete` yet, or there was no restart |
| `IndentationError` | use the same indent as the `if` lines around it |

---

<a id="русский"></a>

# Урок 21. IDOR: как чужой счёт открывают по номеру

## Что это

Сервис счетов из урока s03, на версию позже. Первую дверь там закрыли, а ещё три к тому же счёту остались открыты: файл, копия на почту и адрес для приложения в телефоне. Вы находите их тестом, видите, как их закрывает одна функция, и добавляете пятую дверь.

`before.py` с дырами, `after.py` исправлен, в `common.py` люди, вход и правило, `test_doors.py` стучит в каждую дверь от имени Бориса, Анны и гостя.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py` сломан нарочно. Так проверяют только свои сервисы или чужие, если владелец разрешил письменно.

## Уровень 1. Повторить показ

Окно 1, версия с дырами:

```sh
cd s25-idor
python3 before.py
```

Окно 2, та же папка. Тест стучит во все двери к счёту Бориса:

```sh
python3 test_doors.py
```

`200` у Анны значит, что она получила чужой счёт:

```text
door of invoice 1002            boris   anna  guest
GET /invoices/1002                200    403    401   ok
GET /invoices/1002/file           200    200    401   HOLE
POST /invoices/1002/send          200    200    401   HOLE
GET /users/ME/invoices/1002       200    200    401   HOLE
holes: 3
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Окно 2:

```sh
python3 test_doors.py
```

```text
GET /users/ME/invoices/1002       200    404    401   ok
holes: 0
```

## В папку работ

Сохраните в `my-work/s25-doors.txt` весь вывод `python3 test_doors.py` дважды: с `before.py` и с `after.py`. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Пятая дверь удаляет счёт.

1. В `before.py` добавьте `DELETE /invoices/<номер>` без проверки: она убирает счёт из `INVOICES`. В `test_doors.py` допишите эту строку последней в `DOORS`. Перезапустите сервер, запустите тест. Должно получиться `holes: 4`.

```python
    ("DELETE", "/invoices/1002"),
```

2. Добавьте ту же дверь в `after.py`, но через `get_invoice(user, "delete", number)`, а в правиле в `common.py` скажите, что удаляет только владелец. Должно получиться `holes: 0`.

Перед каждым тестом перезапускайте сервер: удалённый счёт сам не вернётся.

## Как убрать за собой

Ctrl+C в окне 1. Изменённые файлы можно оставить, больше ничего не создано.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| в `after.py` у Анны `200` на `DELETE` | дверь берёт счёт мимо `get_invoice` |
| в `after.py` у Бориса `404` | счёт удалил прошлый тест: перезапустите сервер |
| в `after.py` `holes: 1` | правило в `common.py` ещё не знает `delete`, или сервер не перезапустили |
| `IndentationError` | отступ такой же, как у соседних строк `if` |

---

## Answer / Ответ

<details>
<summary>English</summary>

`before.py`, above the line `# door 2`:

```python
    if m and method == "DELETE":
        return (200, INVOICES.pop(m[1])) if m[1] in INVOICES else NOT_FOUND
```

```text
DELETE /invoices/1002             404    200    401   HOLE
holes: 4
```

Boris gets `404` because Anna got there first and deleted his invoice. That is the hole.

`after.py`, above `if method == "POST"`:

```python
    if method == "DELETE" and not door:
        return (200, INVOICES.pop(number)) if get_invoice(user, "delete", number) else NOT_FOUND
```

`common.py`, the rule:

```python
    if action in ("send", "delete"):
```

```text
DELETE /invoices/1002             200    404    401   ok
holes: 0
```

And window 1 shows who tried:

```text
DENIED anna delete 1002
```

</details>

<details>
<summary>По-русски</summary>

`before.py`, над строкой `# door 2`:

```python
    if m and method == "DELETE":
        return (200, INVOICES.pop(m[1])) if m[1] in INVOICES else NOT_FOUND
```

```text
DELETE /invoices/1002             404    200    401   HOLE
holes: 4
```

У Бориса `404`, потому что Анна успела первой и удалила его счёт. Это и есть дыра.

`after.py`, над строкой `if method == "POST"`:

```python
    if method == "DELETE" and not door:
        return (200, INVOICES.pop(number)) if get_invoice(user, "delete", number) else NOT_FOUND
```

`common.py`, правило:

```python
    if action in ("send", "delete"):
```

```text
DELETE /invoices/1002             200    404    401   ok
holes: 0
```

А в окне 1 видно, кто пробовал:

```text
DENIED anna delete 1002
```

</details>
