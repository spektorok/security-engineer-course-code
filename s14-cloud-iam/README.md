English | [Русский](#русский)

# Lesson 17. A New Cloud: The First Ten Access Settings

## What it is

The first day of a new cloud account: thirteen attempts, three that must work and ten that must not. You turn on ten settings one by one and see which attempts each of them stops, and what breaks if you do them in the wrong order.

`cloud.py` is the model, `cloud.json` holds the settings.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

This is a teaching model. It never talks to a real cloud, there are no accounts, keys or money in it, and the people are made up.

## Level 1. Repeat the lesson

```sh
cd s14-cloud-iam
python3 cloud.py reset
python3 cloud.py try
```

Every line with an arrow is a wrong answer:

```text
need company sign-in is down, we still get in   yes    people sign in with: own passwords
need denis signs in and opens the invoices      yes
need the program saves a new invoice            yes
bad  stranger with the owner's password         yes <- owner second factor: no
...
wrong answers: 10
```

Turn on setting 3, one company sign-in for everybody, and look again:

```sh
python3 cloud.py set 3
python3 cloud.py try
```

One hole is closed and one thing we need is broken, so there are still ten wrong answers:

```text
need company sign-in is down, we still get in   no  <- emergency account: none
...
bad  igor, left in spring, old password         no     people sign in with: company sign-in
...
wrong answers: 10
```

Find the setting that repairs the `need` line. One command, and the last line has to say `wrong answers: 9`. This shows all ten:

```sh
python3 cloud.py list
```

## Level 2. Change one thing

Turn on the rest in your own order and run `python3 cloud.py try` after each one.

Then add an attempt of your own. In `cloud.py` find the list `ATTEMPTS` and put this line before its last bracket:

```python
    ("bad", "contractor, old password", "people sign in with", "own passwords"),
```

The third part is the setting that decides, the fourth is its bad value. What will `wrong answers` be after `python3 cloud.py reset`, and after all ten settings? Guess, then check.

If you have your own AWS account, `aws iam get-account-summary` only reads and costs nothing. Look for `"AccountMFAEnabled": 1` and `"AccountAccessKeysPresent": 0`: that's setting 1.

## How to clean up

Remove your line from `cloud.py` if you like, then:

```sh
python3 cloud.py reset
```

## If something goes wrong

| You see | What to do |
|---|---|
| another number | the program remembers old settings in `cloud.json`: `python3 cloud.py reset` |
| `KeyError` after your line | the third part has to match a name from `FIRST_DAY` letter for letter |
| `SyntaxError` | the line needs a comma at the end |

---

<a id="русский"></a>

# Урок 17. Новое облако: первые десять настроек доступа

## Что это

Первый день нового облака: тринадцать попыток, три должны получиться, десять не должны. Вы включаете десять настроек по одной и видите, какие попытки каждая останавливает и что ломается, если перепутать порядок.

`cloud.py` это модель, в `cloud.json` лежат настройки.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Это учебная модель. В настоящее облако она не ходит, ни аккаунтов, ни ключей, ни денег в ней нет, люди выдуманы.

## Уровень 1. Повторить показ

```sh
cd s14-cloud-iam
python3 cloud.py reset
python3 cloud.py try
```

Каждая строка со стрелкой это неверный ответ:

```text
need company sign-in is down, we still get in   yes    people sign in with: own passwords
need denis signs in and opens the invoices      yes
need the program saves a new invoice            yes
bad  stranger with the owner's password         yes <- owner second factor: no
...
wrong answers: 10
```

Включите настройку 3, единый вход компании для всех, и посмотрите снова:

```sh
python3 cloud.py set 3
python3 cloud.py try
```

Одна дыра закрылась, а одна нужная вещь сломалась, поэтому неверных ответов всё ещё десять:

```text
need company sign-in is down, we still get in   no  <- emergency account: none
...
bad  igor, left in spring, old password         no     people sign in with: company sign-in
...
wrong answers: 10
```

Найдите настройку, которая чинит строку `need`. Одна команда, и последняя строка должна сказать `wrong answers: 9`. Все десять видно так:

```sh
python3 cloud.py list
```

## Уровень 2. Изменить одно

Включите остальные в своём порядке и после каждой запускайте `python3 cloud.py try`.

Потом добавьте свою попытку. В `cloud.py` найдите список `ATTEMPTS` и вставьте перед его последней скобкой эту строку:

```python
    ("bad", "contractor, old password", "people sign in with", "own passwords"),
```

Третья часть это настройка, которая решает, четвёртая её плохое значение. Каким будет `wrong answers` после `python3 cloud.py reset` и каким после всех десяти настроек? Угадайте, потом проверьте.

Если есть свой аккаунт AWS, команда `aws iam get-account-summary` только читает и ничего не стоит. Ищите `"AccountMFAEnabled": 1` и `"AccountAccessKeysPresent": 0`: это настройка 1.

## Как убрать за собой

Свою строку из `cloud.py` можно убрать, потом:

```sh
python3 cloud.py reset
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| другое число | программа помнит прошлые настройки в `cloud.json`: `python3 cloud.py reset` |
| `KeyError` после своей строки | третья часть должна совпадать с названием из `FIRST_DAY` буква в букву |
| `SyntaxError` | в конце строки нужна запятая |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1. Setting 2, the emergency account. It has to exist before everybody moves to one sign-in:

```sh
python3 cloud.py set 2
python3 cloud.py try
```

```text
need company sign-in is down, we still get in   yes    emergency account: ready
...
wrong answers: 9
```

Level 2. After `reset` it's 11: your attempt is one more hole. After all ten settings it's 0, because setting 3 closes your line too:

```sh
python3 cloud.py set 1 2 3 4 5 6 7 8 9 10
python3 cloud.py try
```

```text
wrong answers: 0
```

</details>

<details>
<summary>По-русски</summary>

Уровень 1. Настройка 2, аварийный аккаунт. Он должен появиться раньше, чем все перейдут на единый вход:

```sh
python3 cloud.py set 2
python3 cloud.py try
```

```text
need company sign-in is down, we still get in   yes    emergency account: ready
...
wrong answers: 9
```

Уровень 2. После `reset` будет 11: ваша попытка это ещё одна дыра. После всех десяти настроек 0, потому что настройка 3 закрывает и вашу строку:

```sh
python3 cloud.py set 1 2 3 4 5 6 7 8 9 10
python3 cloud.py try
```

```text
wrong answers: 0
```

</details>
