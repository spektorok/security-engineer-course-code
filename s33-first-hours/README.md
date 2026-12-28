English | [Русский](#русский)

# Lesson 41. Incident Response: The First Hours. Shut Down or Cut Off?

## What it is

Friday, 23:40. A thief sits in the service with the account of Denis and takes out clients, eight a minute. You can wait until morning, change the password, stop the server or cut off this one session. Write down your choice first, then look at the price of each one.

`night.log` is five lines of that night, `decide.py` counts the price of a decision, `clock.py` counts the 72 hours of the European rule.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

The night, the people and the log are made up. `decide.py` switches nothing off, it only counts. This isn't legal advice: a lawyer names the deadlines.

## Level 1. Repeat the lesson

Read the night:

```sh
cd s33-first-hours
cat night.log
```

Four decisions:

```sh
python3 decide.py wait
python3 decide.py password
python3 decide.py stop
python3 decide.py cut
```

A new password doesn't stop a stolen session, everything is gone by morning. A stopped server loses fewer clients, but also the memory with the traces and eight hours of work:

```text
decision: wait at 08:00
   clients taken:      1214 of 1214
...
decision: password at 23:45
   clients taken:      1214 of 1214
   service was down:   0 h 0 min
   traces:             kept
   who can come back:  denis (stolen session), support2
decision: stop at 23:45
   clients taken:      112 of 1214
   service was down:   8 h 15 min
   traces:             memory is gone
   who can come back:  support2, when the service is up again
decision: cut at 00:10
   clients taken:      312 of 1214
   service was down:   0 h 0 min
   traces:             kept
   who can come back:  nobody we know of
```

The same cut, fifteen minutes earlier. How many clients are saved?

```sh
python3 decide.py cut 23:55
```

```text
   clients taken:      192 of 1214
```

And the clock, which starts when you learned about it, not when the thief came in:

```sh
python3 clock.py 2027-01-22T23:45
```

```text
24 h: Saturday 23.01 23:45
48 h: Sunday 24.01 23:45
72 h: Monday 25.01 23:45
```

## Level 2. Change one thing

A fast thief. In `decide.py` change `PER_MINUTE` from 8 to 40 and compare two decisions again:

```sh
python3 decide.py stop
python3 decide.py cut
```

What would you choose now? Write in one sentence from what speed you stop the service at once.

Then put 8 back and write a phone list on paper: the director, the lawyer, the hosting, who repairs, who talks to the clients. Next to it one line: who may stop the service, and when.

## How to clean up

Put `PER_MINUTE` back to 8. Nothing else is left.

## If something goes wrong

| You see | What to do |
|---|---|
| `KeyError` | there are only four decisions: `wait`, `stop`, `password`, `cut` |
| `Invalid isoformat string` | write the minute as `23:55`, two digits and a colon |
| `IndexError: list index out of range` | there's no decision after the name of the program |
| with `cut 09:00` everybody is gone | that's right, the thief finished at night |

---

<a id="русский"></a>

# Урок 41. Инцидент: первые часы. Выключить сервер или отрезать вора

## Что это

Пятница, 23:40. Вор сидит в сервисе под записью Дениса и выносит клиентов, по восемь в минуту. Можно подождать до утра, сменить пароль, остановить сервер или отрезать одну эту сессию. Сначала запишите свой выбор, потом посмотрите на цену каждого.

`night.log` это пять строк той ночи, `decide.py` считает цену решения, `clock.py` считает 72 часа европейского правила.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Ночь, люди и журнал выдуманы. `decide.py` ничего не выключает, она только считает. Это не юридический совет: сроки называет юрист.

## Уровень 1. Повторить показ

Прочитайте ночь:

```sh
cd s33-first-hours
cat night.log
```

Четыре решения:

```sh
python3 decide.py wait
python3 decide.py password
python3 decide.py stop
python3 decide.py cut
```

Новый пароль не останавливает украденную сессию, к утру ушли все. Остановленный сервер теряет меньше клиентов, но с ним память со следами и восемь часов работы:

```text
decision: wait at 08:00
   clients taken:      1214 of 1214
...
decision: password at 23:45
   clients taken:      1214 of 1214
   service was down:   0 h 0 min
   traces:             kept
   who can come back:  denis (stolen session), support2
decision: stop at 23:45
   clients taken:      112 of 1214
   service was down:   8 h 15 min
   traces:             memory is gone
   who can come back:  support2, when the service is up again
decision: cut at 00:10
   clients taken:      312 of 1214
   service was down:   0 h 0 min
   traces:             kept
   who can come back:  nobody we know of
```

То же решение «отрезать», но на пятнадцать минут раньше. Сколько клиентов спасено?

```sh
python3 decide.py cut 23:55
```

```text
   clients taken:      192 of 1214
```

И часы. Они начинаются, когда вы узнали, а не когда вор вошёл:

```sh
python3 clock.py 2027-01-22T23:45
```

```text
24 h: Saturday 23.01 23:45
48 h: Sunday 24.01 23:45
72 h: Monday 25.01 23:45
```

## Уровень 2. Изменить одно

Быстрый вор. В `decide.py` поменяйте `PER_MINUTE` с 8 на 40 и ещё раз сравните два решения:

```sh
python3 decide.py stop
python3 decide.py cut
```

Что выберете теперь? Напишите одной фразой, с какой скорости вы останавливаете сервис сразу.

Потом верните 8 и напишите на бумаге лист телефонов: директор, юрист, хостинг, тот, кто чинит, тот, кто говорит с клиентами. Рядом одна строка: кому можно остановить сервис и когда.

## Как убрать за собой

Верните `PER_MINUTE` на 8. Других следов нет.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `KeyError` | решений только четыре: `wait`, `stop`, `password`, `cut` |
| `Invalid isoformat string` | минута пишется как `23:55`, две цифры и двоеточие |
| `IndexError: list index out of range` | нет решения после имени программы |
| при `cut 09:00` ушли все | так и должно быть, вор закончил ещё ночью |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1: 120 clients, 312 minus 192.

Level 2:

```text
decision: stop at 23:45
   clients taken:      560 of 1214
...
decision: cut at 00:10
   clients taken:      1214 of 1214
```

Now the cut comes too late and stopping the server is the better choice, even with eight hours without the service. The cut happens 39 minutes after the export began, and there are 1214 clients, so from 32 a minute it saves nobody.

</details>

<details>
<summary>По-русски</summary>

Уровень 1: 120 клиентов, 312 минус 192.

Уровень 2:

```text
decision: stop at 23:45
   clients taken:      560 of 1214
...
decision: cut at 00:10
   clients taken:      1214 of 1214
```

Теперь «отрезать» опаздывает, и лучше остановить сервер, даже ценой восьми часов без сервиса. Между началом выгрузки и этим решением 39 минут, а клиентов 1214, поэтому с 32 в минуту оно не спасает никого.

</details>
