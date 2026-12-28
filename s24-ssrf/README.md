English | [Русский](#русский)

# Lesson 26. SSRF: Your Server Goes Wherever a Stranger Says

## What it is

A client gives the address of a logo, and the server goes there and puts what it finds into a PDF invoice. The client gives an internal address instead and gets the internal settings with a password in the invoice.

`before.py` goes anywhere, `words.py` forbids two words (a bad repair), `hosts.py` has a list but follows the store's link, `after.py` is fixed. `neighbors.py` plays the logo store and the internal settings, `ask.py` asks for an invoice, `test_logo.py` tries six addresses. `is_public.py` is for the case when any public address is allowed.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

`before.py`, `words.py` and `hosts.py` are broken on purpose. The "internal settings" and the password `TRAINING-ONLY` are made up. Never point such requests at somebody else's service.

## Level 1. Repeat the lesson

Window 1, the service:

```sh
cd s24-ssrf
python3 before.py
```

Window 2, same folder, the logo store and the internal settings:

```sh
python3 neighbors.py
```

Window 3, same folder. First an honest logo, then an address from inside:

```sh
python3 ask.py "http://127.0.0.1:8324/anna.txt"
python3 ask.py "http://127.0.0.1:8124/settings"
```

```text
*** ANNA FLOWERS ***
Invoice 1001, anna, 120 USD
INTERNAL SETTINGS
database 10.0.0.5
user     invoices
password TRAINING-ONLY
```

Open `invoice.pdf`, the password is there too. Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Run the same two commands. The logo still works, the settings don't:

```text
*** ANNA FLOWERS ***
Invoice 1001, anna, 120 USD
no: logos are taken from our store only
```

## Level 2. Change one thing

The test tries six addresses:

```sh
python3 test_logo.py
```

```text
problems: 0
```

In `hosts.py` replace the line that starts with `if (url.scheme` with this one, and keep the indent:

```python
    if url.hostname != "127.0.0.1":
```

We check the name of the store and forget something. Restart `after.py` (it reads `hosts.py` when it starts) and run the test. Which address got through? Then put the line back.

## How to clean up

Press Ctrl+C in windows 1 and 2, then:

```sh
rm invoice.pdf
```

## If something goes wrong

| You see | What to do |
|---|---|
| `no: the logo did not load` | `neighbors.py` isn't running in window 2 |
| your change in `hosts.py` does nothing | restart `after.py` |
| `no matches found` | an address with a question mark needs quotes around it |

---

<a id="русский"></a>

# Урок 26. SSRF: сервер идёт туда, куда сказал чужой

## Что это

Клиент даёт адрес логотипа, сервер идёт туда и вставляет найденное в счёт, в PDF. Клиент даёт вместо этого внутренний адрес и получает в счёте внутренние настройки с паролем.

`before.py` идёт куда угодно, `words.py` запрещает два слова (плохая починка), в `hosts.py` список, но он идёт дальше по ссылке склада, `after.py` исправлен. `neighbors.py` играет склад логотипов и внутренние настройки, `ask.py` просит счёт, `test_logo.py` пробует шесть адресов. `is_public.py` для случая, когда можно любой публичный адрес.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py`, `words.py` и `hosts.py` сломаны нарочно. «Внутренние настройки» и пароль `TRAINING-ONLY` выдуманы. Никогда не отправляйте такие запросы чужому сервису.

## Уровень 1. Повторить показ

Окно 1, сервис:

```sh
cd s24-ssrf
python3 before.py
```

Окно 2, та же папка, склад логотипов и внутренние настройки:

```sh
python3 neighbors.py
```

Окно 3, та же папка. Сначала честный логотип, потом адрес изнутри:

```sh
python3 ask.py "http://127.0.0.1:8324/anna.txt"
python3 ask.py "http://127.0.0.1:8124/settings"
```

```text
*** ANNA FLOWERS ***
Invoice 1001, anna, 120 USD
INTERNAL SETTINGS
database 10.0.0.5
user     invoices
password TRAINING-ONLY
```

Откройте `invoice.pdf`, пароль и там. Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Повторите те же две команды. Логотип работает, настройки нет:

```text
*** ANNA FLOWERS ***
Invoice 1001, anna, 120 USD
no: logos are taken from our store only
```

## Уровень 2. Изменить одно

Тест пробует шесть адресов:

```sh
python3 test_logo.py
```

```text
problems: 0
```

В `hosts.py` замените строку, которая начинается с `if (url.scheme`, на эту, отступ оставьте:

```python
    if url.hostname != "127.0.0.1":
```

Имя склада проверяем, а кое-что забыли. Перезапустите `after.py` (он читает `hosts.py` при старте) и запустите тест. Какой адрес прошёл? Потом верните строку.

## Как убрать за собой

Ctrl+C в окнах 1 и 2, потом:

```sh
rm invoice.pdf
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `no: the logo did not load` | в окне 2 не запущен `neighbors.py` |
| правка в `hosts.py` ничего не меняет | перезапустите `after.py` |
| `no matches found` | адрес со знаком вопроса нужно взять в кавычки |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
ok   http://127.0.0.1:8324/anna.txt -> *** ANNA FLOWERS ***
HOLE http://127.0.0.1:8124/settings -> INTERNAL SETTINGS
...
problems: 1
```

The port was forgotten: the settings live on the same host, one door further. Compare the scheme, the host and the port together.

</details>

<details>
<summary>По-русски</summary>

```text
ok   http://127.0.0.1:8324/anna.txt -> *** ANNA FLOWERS ***
HOLE http://127.0.0.1:8124/settings -> INTERNAL SETTINGS
...
problems: 1
```

Забыли порт: настройки живут на том же адресе, за соседней дверью. Сравнивайте схему, имя и порт вместе.

</details>
