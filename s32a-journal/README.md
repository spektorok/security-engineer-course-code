English | [Русский](#русский)

# Lesson 38. Security logs: what to write, what to never write, how long to keep it

## What it is

On Friday night somebody changed the bank account in invoice 1002. The same weekend is written into two journals. The bad one blames Denis, who did nothing, and keeps six passwords in plain text. The good one answers five questions: when, what, who, from where, how it ended.

`weekend.py` plays the weekend, `journal.py` writes both journals, `app.py` is the invoice service, `keep.py` shows what is left if you keep the journal for so many days.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

The people, passwords and invoices are made up, the addresses are from the ranges reserved for examples. The service listens on 127.0.0.1 only.

## Level 1. Repeat the lesson

Play the weekend and ask the bad journal who changed the invoice:

```sh
cd s32a-journal
python3 weekend.py
grep 1002 work/bad.log
```

Two lines, and the second one names Denis:

```text
03:14 /account invoice=1002 account=TRAINING-7781
03:14 /account invoice=1002 account=TRAINING-7781 user=denis
```

Passwords in the same journal:

```sh
grep -c password= work/bad.log
```

```text
6
```

Now the good journal. Who changed the account, and what else did this address do:

```sh
grep change_account work/good.log
grep 203.0.113.7 work/good.log
```

One change, by somebody who was signed in as Olga from a strange address:

```text
{"time": "2026-12-19T03:14:00+00:00", "event": "change_account", "who": "olga", "from": "203.0.113.7", "result": "ok", "invoice": "1002", "old_end": "3305", "new_end": "7781"}
```

Then five lines from that address: two refusals, a login, the change and an attempt with a fake line in the name. That's where Denis came from. And no passwords:

```sh
grep -c training-only work/good.log
```

```text
0
```

A month later. The journal was kept for two weeks, or for a year:

```sh
python3 keep.py 14 2027-01-19
python3 keep.py 365 2027-01-19
```

```text
kept 14 days, looking on 2027-01-19: 0 lines of 7
...
kept 365 days, looking on 2027-01-19: 7 lines of 7
```

If you want to write your own line, start the service in window 1:

```sh
python3 app.py
```

Window 2, same folder:

```sh
curl -d 'user=olga&password=training-only-7' http://127.0.0.1:8032/login
tail -1 work/bad.log
tail -1 work/good.log
```

The bad journal has your password, the good one doesn't:

```text
hello
<time> /login user=olga password=training-only-7
{"time": "<time>", "event": "login", "who": "olga", "from": "127.0.0.1", "result": "ok"}
```

Stop window 1 with Ctrl+C.

## Keep for the last lesson

Save two outputs in `my-work/s32a-journal.txt`: `grep 1002 work/bad.log`, where Denis is blamed, and `grep change_account work/good.log`, with five answers. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

Take the quotation marks away. In `journal.py`, in the function `good`, replace the last line with ordinary text:

```python
    add("good.log", f"{now.isoformat()} {event} who={who} from={ip} result={result}")
```

Run it again:

```sh
python3 weekend.py
cat work/good.log
```

How many lines are there now, and who is back? Put the old line with `json.dumps` back, play the weekend once more and check that there are seven again:

```sh
python3 weekend.py
wc -l < work/good.log
```

## How to clean up

```sh
rm -r work
```

## If something goes wrong

| You see | What to do |
|---|---|
| `work/good.log: No such file` | first `python3 weekend.py` |
| `Couldn't connect to server` | the service isn't running: `python3 app.py` in window 1 |
| lines of today in `good.log` | you signed in with `curl`. `weekend.py` starts both files again |
| `NameError: name 'event'` | the line went into the function `bad`, it belongs in `good` |
| `NameError: name 'now'` | the indent is lost, four spaces in front of `add` |

---

<a id="русский"></a>

# Урок 38. Журнал событий: что писать, чего не писать никогда и сколько хранить

## Что это

В ночь на субботу кто-то сменил в счёте 1002 банковский счёт. Одни и те же выходные записаны в два журнала. Плохой обвиняет Дениса, который ничего не делал, и хранит шесть паролей открытым текстом. Хороший отвечает на пять вопросов: когда, что, кто, откуда, чем кончилось.

`weekend.py` разыгрывает выходные, `journal.py` пишет оба журнала, `app.py` это сервис счетов, `keep.py` показывает, что останется, если хранить журнал столько-то дней.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Люди, пароли и счета выдуманы, адреса взяты из наборов, которые отведены для примеров. Сервис слушает только 127.0.0.1.

## Уровень 1. Повторить показ

Разыграйте выходные и спросите плохой журнал, кто менял счёт:

```sh
cd s32a-journal
python3 weekend.py
grep 1002 work/bad.log
```

Две строки, и во второй Денис:

```text
03:14 /account invoice=1002 account=TRAINING-7781
03:14 /account invoice=1002 account=TRAINING-7781 user=denis
```

Пароли в том же журнале:

```sh
grep -c password= work/bad.log
```

```text
6
```

Теперь хороший журнал. Кто сменил счёт и что ещё делали с этого адреса:

```sh
grep change_account work/good.log
grep 203.0.113.7 work/good.log
```

Смена одна, её сделал кто-то, кто вошёл как Ольга с чужого адреса:

```text
{"time": "2026-12-19T03:14:00+00:00", "event": "change_account", "who": "olga", "from": "203.0.113.7", "result": "ok", "invoice": "1002", "old_end": "3305", "new_end": "7781"}
```

Дальше пять строк с этого адреса: два отказа, вход, смена и попытка с поддельной строкой внутри имени. Вот откуда взялся Денис. И ни одного пароля:

```sh
grep -c training-only work/good.log
```

```text
0
```

Прошёл месяц. Журнал хранили две недели или год:

```sh
python3 keep.py 14 2027-01-19
python3 keep.py 365 2027-01-19
```

```text
kept 14 days, looking on 2027-01-19: 0 lines of 7
...
kept 365 days, looking on 2027-01-19: 7 lines of 7
```

Если хотите записать свою строку, запустите сервис в окне 1:

```sh
python3 app.py
```

Окно 2, та же папка:

```sh
curl -d 'user=olga&password=training-only-7' http://127.0.0.1:8032/login
tail -1 work/bad.log
tail -1 work/good.log
```

В плохом журнале ваш пароль, в хорошем его нет:

```text
hello
<time> /login user=olga password=training-only-7
{"time": "<time>", "event": "login", "who": "olga", "from": "127.0.0.1", "result": "ok"}
```

Остановите окно 1: Ctrl+C.

## В папку работ

Сохраните в `my-work/s32a-journal.txt` два вывода: `grep 1002 work/bad.log`, где виноват Денис, и `grep change_account work/good.log`, где пять ответов. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Уберите кавычки. В `journal.py` в функции `good` замените последнюю строку на обычный текст:

```python
    add("good.log", f"{now.isoformat()} {event} who={who} from={ip} result={result}")
```

Запустите ещё раз:

```sh
python3 weekend.py
cat work/good.log
```

Сколько теперь строк и кто вернулся? Верните старую строку с `json.dumps`, разыграйте выходные ещё раз и убедитесь, что строк опять семь:

```sh
python3 weekend.py
wc -l < work/good.log
```

## Как убрать за собой

```sh
rm -r work
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `work/good.log: No such file` | сначала `python3 weekend.py` |
| `Couldn't connect to server` | сервис не запущен: `python3 app.py` в окне 1 |
| в `good.log` строки за сегодня | вы входили через `curl`. `weekend.py` начинает оба файла заново |
| `NameError: name 'event'` | строка попала в функцию `bad`, а нужно в `good` |
| `NameError: name 'now'` | потерян отступ, перед `add` четыре пробела |

---

## Answer / Ответ

<details>
<summary>English</summary>

Eight lines instead of seven, and there's a line with `user=denis` again. The stranger put a line break into the name, and in ordinary text it starts a new line. `json.dumps` writes it as `\n` inside the quotation marks, so one action is always one line.

</details>

<details>
<summary>По-русски</summary>

Восемь строк вместо семи, и снова есть строка с `user=denis`. Незнакомец вставил в имя перенос строки, и в обычном тексте с него начинается новая строка. `json.dumps` записывает его как `\n` внутри кавычек, поэтому одно действие это всегда одна строка.

</details>
