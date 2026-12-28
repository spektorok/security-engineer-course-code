English | [Русский](#русский)

# Lesson 29. Threat Modeling: Find the Hole Before the First Line of Code

## What it is

A Pay button for the invoice service, written twice: in a week without a drawing, and after somebody drew the arrows and asked six questions (STRIDE). The table of threats is a program here: one row, one request, open or closed.

`before.py` and `after.py` are the two buttons, `common.py` is the rest of the service, `provider.py` is a toy payment company, `threats.py` is the table. It starts the service by itself on port 8032 and stops it.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

The payment company is a toy, the card, the people and the money are made up. `before.py` has six holes on purpose.

## Level 1. Repeat the lesson

The button without a drawing:

```sh
cd s31-threat-modeling
python3 threats.py before.py
```

```text
S  a stranger says: invoice 1002 is paid    OPEN
T  the browser says: the sum is 1           OPEN
R  a refund, and nobody knows whose         OPEN
I  Boris opens the payment of Anna          OPEN
D  a hundred clicks, a hundred orders       OPEN
E  a client presses Refund                  OPEN

honest payment: works
open: 6
```

The button after the drawing:

```sh
python3 threats.py after.py
```

```text
honest payment: works
open: 0
```

Open `after.py` and find the lines marked `S`, `T`, `R`, `I`, `D`, `E`. Every threat costs one or two lines of code.

You can also pay by hand. Window 1:

```sh
python3 after.py
```

Window 2, same folder. Anna's browser says that the sum is 1, and the service doesn't listen (this needs `curl`):

```sh
curl -s -c anna.jar http://127.0.0.1:8031/login -d '{"name":"anna","password":"anna-test"}'
curl -s -b anna.jar http://127.0.0.1:8031/pay -d '{"invoice":"1001","sum":1}'
python3 provider.py pay pay_1
```

```text
{"hello": "anna"}
{"order": "pay_1", "sum": 120}
payment page: card **** 4242 charged 120 USD
...
the service answered 200
```

Press Ctrl+C in window 1.

## Keep for the last lesson

Save the output of `python3 threats.py before.py` and `python3 threats.py after.py` in `my-work/s31-threats.txt`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

One payment, two parcels. The payment company may deliver the same message twice, that's normal. What does the warehouse do?

In `threats.py` put this check above the list `THREATS`:

```python
def the_same_notification_twice():
    order = call("anna", "/pay", {"invoice": "1001", "sum": 120})[1]["order"]
    provider.notify(order, PORT)
    provider.notify(order, PORT)
    return call("anna", "/invoices/1001")[1]["shipped"] != 1
```

And this line at the end of the list:

```python
    ("+", "one payment, two parcels", the_same_notification_twice),
```

Run `python3 threats.py after.py` again: now it says `open: 1`. Repair `after.py` so that it says `open: 0`, and the honest payment still works. A hint: every message has a number, `body["event"]`.

## How to clean up

If you paid by hand:

```sh
rm -r work
rm anna.jar
```

## If something goes wrong

| You see | What to do |
|---|---|
| `KeyError: event` | the number is checked before the tag. The order is: tag, number, "paid" |
| still `open: 1` after the repair | the memory of numbers is inside the function, or the check stands below `shipped` |
| `open: 7` | you ran `before.py` |
| `Address already in use` | another service is still running, press Ctrl+C in its window |

---

<a id="русский"></a>

# Урок 29. Threat modeling: найти дыру до первой строки кода

## Что это

Кнопка «Оплатить» для сервиса счетов, написанная дважды: за неделю без схемы и после того, как кто-то нарисовал стрелки и задал шесть вопросов (STRIDE). Таблица угроз здесь программа: одна строка, один запрос, открыто или закрыто.

`before.py` и `after.py` это две кнопки, `common.py` остальная часть сервиса, `provider.py` игрушечная платёжная компания, `threats.py` таблица. Она сама запускает сервис на порту 8032 и сама его останавливает.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Платёжная компания игрушечная, карта, люди и деньги выдуманы. В `before.py` шесть дыр нарочно.

## Уровень 1. Повторить показ

Кнопка без схемы:

```sh
cd s31-threat-modeling
python3 threats.py before.py
```

```text
S  a stranger says: invoice 1002 is paid    OPEN
T  the browser says: the sum is 1           OPEN
R  a refund, and nobody knows whose         OPEN
I  Boris opens the payment of Anna          OPEN
D  a hundred clicks, a hundred orders       OPEN
E  a client presses Refund                  OPEN

honest payment: works
open: 6
```

Кнопка после схемы:

```sh
python3 threats.py after.py
```

```text
honest payment: works
open: 0
```

Откройте `after.py` и найдите строки с буквами `S`, `T`, `R`, `I`, `D`, `E`. Каждая угроза стоит одну-две строки кода.

Можно заплатить и руками. Окно 1:

```sh
python3 after.py
```

Окно 2, та же папка. Браузер Анны говорит, что сумма 1, а сервис его не слушает (здесь нужен `curl`):

```sh
curl -s -c anna.jar http://127.0.0.1:8031/login -d '{"name":"anna","password":"anna-test"}'
curl -s -b anna.jar http://127.0.0.1:8031/pay -d '{"invoice":"1001","sum":1}'
python3 provider.py pay pay_1
```

```text
{"hello": "anna"}
{"order": "pay_1", "sum": 120}
payment page: card **** 4242 charged 120 USD
...
the service answered 200
```

Ctrl+C в окне 1.

## В папку работ

Сохраните в `my-work/s31-threats.txt` вывод `python3 threats.py before.py` и `python3 threats.py after.py`. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Одна оплата, две посылки. Платёжная компания может прислать одно и то же сообщение дважды, это нормально. Что сделает склад?

В `threats.py` поставьте эту проверку над списком `THREATS`:

```python
def the_same_notification_twice():
    order = call("anna", "/pay", {"invoice": "1001", "sum": 120})[1]["order"]
    provider.notify(order, PORT)
    provider.notify(order, PORT)
    return call("anna", "/invoices/1001")[1]["shipped"] != 1
```

А эту строку в конец списка:

```python
    ("+", "one payment, two parcels", the_same_notification_twice),
```

Снова запустите `python3 threats.py after.py`: теперь там `open: 1`. Почините `after.py` так, чтобы стало `open: 0`, а честная оплата по-прежнему работала. Подсказка: у каждого сообщения есть номер, `body["event"]`.

## Как убрать за собой

Если платили руками:

```sh
rm -r work
rm anna.jar
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `KeyError: event` | номер проверяется раньше метки. Порядок такой: метка, номер, «оплачен» |
| после починки всё ещё `open: 1` | память о номерах внутри функции, или проверка стоит ниже `shipped` |
| `open: 7` | вы запустили `before.py` |
| `Address already in use` | другой сервис ещё работает, нажмите Ctrl+C в его окне |

---

## Answer / Ответ

<details>
<summary>English</summary>

In `after.py`, above `def handle`:

```python
SEEN = set()
```

And after the check of the tag, above `invoice["status"] = "paid"`:

```python
        if body["event"] in SEEN:
            return 200, {"ok": True}
        SEEN.add(body["event"])
```

```text
+  one payment, two parcels                 closed

honest payment: works
open: 0
```

The answer to the second message is still `200`: otherwise the payment company would send it again and again.

</details>

<details>
<summary>По-русски</summary>

В `after.py`, над `def handle`:

```python
SEEN = set()
```

И после проверки метки, над `invoice["status"] = "paid"`:

```python
        if body["event"] in SEEN:
            return 200, {"ok": True}
        SEEN.add(body["event"])
```

```text
+  one payment, two parcels                 closed

honest payment: works
open: 0
```

На второе сообщение ответ всё равно `200`: иначе платёжная компания будет слать его снова и снова.

</details>
