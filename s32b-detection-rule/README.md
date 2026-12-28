English | [Русский](#русский)

# Lesson 39. Detection rules: who they wake for nothing and who they miss

## What it is

One week of logins, 2681 lines, and two thieves in it: a loud one and a quiet one. Three versions of a rule look for them. The first wakes the person on duty 93 times, the second misses the quiet thief, the third sends three alerts and finds both.

`week.log` is the journal, `rules.py` has the three rules, `truth.csv` says who really was a thief, `count.py` compares them, `letters.py` prints the alerts. `exception.py` and `tuesday.log` are about exceptions. A program made the journal, there are no real people in it.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. Nothing here goes out to the network.

## Level 1. Repeat the lesson

Three versions of one rule on the same week:

```sh
cd s32b-detection-rule
python3 count.py
```

```text
version  alarms  true  false  missed thieves
      1      93     1     92  203.0.113.50
      2       1     1      0  203.0.113.50
      3       3     2      1  nobody
```

What the third one sends to the person on duty:

```sh
python3 letters.py 3
```

```text
ALARM Thu 14.01 02:10  from 203.0.113.7: 120 wrong passwords, names: 1, got in: 0
   got in: nobody
ALARM Wed 13.01 15:00  from 198.51.100.10: 12 wrong passwords, names: 12, got in: 0
   got in: nobody
ALARM Fri 15.01 03:00  from 203.0.113.50: 39 wrong passwords, names: 39, got in: 1
   got in: boris
```

The quiet thief tried forty names, one password each. One of them worked:

```sh
grep -c 203.0.113.50 week.log
grep 203.0.113.50 week.log | grep '"ok"'
```

```text
40
{"time": "2027-01-15T03:38:45+00:00", "event": "login", "who": "boris", "from": "203.0.113.50", "result": "ok"}
```

Now change the limit of the third version from 10 names to 3, then to 50. How many false alarms are there, and who is missed?

```sh
python3 count.py 3
python3 count.py 50
```

The false alarm is Denis, who tests the login page every week. Two ways to make an exception for him:

```sh
python3 exception.py
```

If you exclude the whole office address, you also miss a thief who works from there:

```text
no exception: 2 alarms
   Tue 19.01 10:00  from 198.51.100.10: 12 names, test-01, test-02 ...
   Tue 19.01 14:00  from 198.51.100.10: 25 names, client-002, client-005 ...
the whole office address: 0 alarms
only names test-, until 2027-01-31: 1 alarms
   Tue 19.01 14:00  from 198.51.100.10: 25 names, client-002, client-005 ...
```

## Keep for the last lesson

Save the table of `python3 count.py` in `my-work/s32b-rule.txt`: 92 false alarms in the first line, one in the third. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

Break it and repair it.

1. In `exception.py` set `UNTIL` to `"2027-01-15"` and run it. What changes in the last exception, and why?
2. In `rules.py`, in `version3`, delete `- names(box, "ok")` and run `python3 count.py`. Who comes back as a false alarm?
3. Put both lines back. Check: three alerts and one false.
4. Think of a rule for your own program and write it in four parts: what, together with what, in how much time, from what number.

## How to clean up

The programs write nothing to the disk. Put the two changed lines back, that's all.

## If something goes wrong

| You see | What to do |
|---|---|
| `No module named 'rules'` | the files are in different folders, you need all of them in one |
| `IndexError: list index out of range` | `letters.py` needs the number of the version: `python3 letters.py 1` |
| `SyntaxError` after the change | a bracket or a minus was deleted together with the word |
| other numbers | `week.log` was changed: take it from the repository again |

---

<a id="русский"></a>

# Урок 39. Правило обнаружения: кого оно будит зря и кого пропускает

## Что это

Одна неделя входов, 2681 строка, и в ней два вора: громкий и тихий. Их ищут три версии одного правила. Первая будит дежурного 93 раза, вторая не видит тихого вора, третья присылает три письма и находит обоих.

`week.log` это журнал, в `rules.py` три правила, `truth.csv` говорит, кто на самом деле был вором, `count.py` их сравнивает, `letters.py` печатает тревоги. `exception.py` и `tuesday.log` про исключения. Журнал сделала программа, настоящих людей в нём нет.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. В сеть отсюда ничего не уходит.

## Уровень 1. Повторить показ

Три версии одного правила на одной неделе:

```sh
cd s32b-detection-rule
python3 count.py
```

```text
version  alarms  true  false  missed thieves
      1      93     1     92  203.0.113.50
      2       1     1      0  203.0.113.50
      3       3     2      1  nobody
```

Что третья присылает дежурному:

```sh
python3 letters.py 3
```

```text
ALARM Thu 14.01 02:10  from 203.0.113.7: 120 wrong passwords, names: 1, got in: 0
   got in: nobody
ALARM Wed 13.01 15:00  from 198.51.100.10: 12 wrong passwords, names: 12, got in: 0
   got in: nobody
ALARM Fri 15.01 03:00  from 203.0.113.50: 39 wrong passwords, names: 39, got in: 1
   got in: boris
```

Тихий вор попробовал сорок имён, по одному паролю на каждое. Один подошёл:

```sh
grep -c 203.0.113.50 week.log
grep 203.0.113.50 week.log | grep '"ok"'
```

```text
40
{"time": "2027-01-15T03:38:45+00:00", "event": "login", "who": "boris", "from": "203.0.113.50", "result": "ok"}
```

Теперь поменяйте порог третьей версии с 10 имён на 3, потом на 50. Сколько ложных тревог и кто пропущен?

```sh
python3 count.py 3
python3 count.py 50
```

Ложная тревога это Денис, он каждую неделю проверяет страницу входа. Два способа сделать для него исключение:

```sh
python3 exception.py
```

Если исключить весь адрес офиса, пропустите и вора, который работает оттуда:

```text
no exception: 2 alarms
   Tue 19.01 10:00  from 198.51.100.10: 12 names, test-01, test-02 ...
   Tue 19.01 14:00  from 198.51.100.10: 25 names, client-002, client-005 ...
the whole office address: 0 alarms
only names test-, until 2027-01-31: 1 alarms
   Tue 19.01 14:00  from 198.51.100.10: 25 names, client-002, client-005 ...
```

## В папку работ

Сохраните в `my-work/s32b-rule.txt` таблицу из `python3 count.py`: в первой строке 92 ложных, в третьей одна. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Сломайте и почините.

1. В `exception.py` поставьте `UNTIL = "2027-01-15"` и запустите. Что изменилось у последнего исключения и почему?
2. В `rules.py` в функции `version3` уберите `- names(box, "ok")` и запустите `python3 count.py`. Кто вернулся ложной тревогой?
3. Верните обе строки. Проверка: три письма и одна ложная.
4. Придумайте правило для своей программы и запишите его четырьмя частями: что, вместе с чем, за сколько, с какого числа.

## Как убрать за собой

Программы ничего не пишут на диск. Верните две изменённые строки, и всё.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `No module named 'rules'` | файлы разложены по разным папкам, нужны все в одной |
| `IndexError: list index out of range` | у `letters.py` не написан номер версии: `python3 letters.py 1` |
| `SyntaxError` после правки | вместе со словом удалили скобку или минус |
| числа другие | файл `week.log` изменён: возьмите его из репозитория ещё раз |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1: with 3 names there are 4 false alarms and nobody is missed, with 50 there are no false alarms and the quiet thief is missed.

Level 2:

1. Two alerts instead of one. The exception ran out before that Tuesday, so Denis is visible again. That's how it should be: an exception without a last day stays forever.
2. Four alerts, two of them false. A big client is back: thirty people behind one address made mistakes in the morning, and then all of them got in.

</details>

<details>
<summary>По-русски</summary>

Уровень 1: с порогом 3 ложных тревог 4 и никто не пропущен, с порогом 50 ложных нет, но пропущен тихий вор.

Уровень 2:

1. Две тревоги вместо одной. Срок исключения вышел раньше этого вторника, и Денис снова виден. Так и должно быть: исключение без последнего дня остаётся навсегда.
2. Четыре письма, два из них ложные. Вернулся крупный клиент: утром тридцать человек за одним адресом ошиблись, а потом все вошли.

</details>
