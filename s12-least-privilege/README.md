English | [Русский](#русский)

# Lesson 15. Least Privilege: Cut Extra Rights Without Breaking Anything

## What it is

A backup program that may do everything in the storage. If its key is stolen, the thief may do everything too. You cut the rights to what it used in two weeks, and on the last day of the month the archive isn't written. A longer look at the journal shows the rare right.

`storage.py` is the storage, `backup.py` works at night, `used.py` reads from the journal which rights were really used. The rights are in `all.txt`, `cut.txt` and `fixed.txt`, one per line. The date is in `clock.txt`.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the storage with the rights cut down to two weeks of use:

```sh
cd s12-least-privilege
echo 2026-11-24 > clock.txt
python3 storage.py cut.txt
```

Window 2, same folder. Six ordinary nights and the last night of the month:

```sh
python3 backup.py 8089 2026-11-24 2026-11-29
python3 backup.py 8089 2026-11-30
```

Everything is fine until the 30th:

```text
2026-11-24  finished, 3 done, 0 failed
...
2026-11-29  finished, 3 done, 0 failed
200  list the files
200  write the copy 2026-11-30
200  delete the old copy 2026-10-30
403  write the archive 2026-11: no right archive.write
2026-11-30  finished, 3 done, 1 failed
```

Press Ctrl+C in window 1, put the date back and start the storage with one more right, `archive.write`:

```sh
echo 2026-11-24 > clock.txt
python3 storage.py fixed.txt
```

Window 2, the same nights on port 8091, and then a thief with the program's key:

```sh
python3 backup.py 8091 2026-11-24 2026-11-29
python3 backup.py 8091 2026-11-30
sh ask.sh 8091 backup DELETE files/contracts
```

The archive is written, and the thief still can't delete anything:

```text
200  write the archive 2026-11
2026-11-30  finished, 4 done, 0 failed
no right files.delete
[403]
```

How to find that right before it breaks? Window 3, same folder, the storage where everything is allowed:

```sh
echo 2026-10-15 > clock.txt
python3 storage.py all.txt
```

Window 2. Live forty nights and look at the journal, first two weeks, then forty days:

```sh
python3 backup.py 8088 2026-10-15 2026-11-23
python3 used.py 14 2026-11-23
python3 used.py 40 2026-11-23
```

```text
from 2026-11-10 to 2026-11-23
...
    0  archive.write
...
from 2026-10-15 to 2026-11-23
...
    1  archive.write
```

## Level 2. Change one thing

The storage on port 8091 is still running, no need to restart it. Delete the line `copies.delete.old` from `fixed.txt`. Before you run the night, write down which of its lines becomes `403`:

```sh
python3 backup.py 8091 2026-12-01
```

Who would notice it, and when? Then put the line back and run the next night:

```sh
python3 backup.py 8091 2026-12-02
```

## How to clean up

Press Ctrl+C in all windows with a storage, then:

```sh
rm -f journal-*.txt
echo 2026-10-15 > clock.txt
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Connection refused` | the storage isn't running or the port is wrong: `all.txt` 8088, `cut.txt` 8089, `fixed.txt` 8091 |
| `no right copies.replace` | this night has run already and its copy exists: take the next day or restart the storage |
| extra lines `delete the old copy` | the storage was started with another date: fix `clock.txt` and restart it |

---

<a id="русский"></a>

# Урок 15. Минимум прав: убрать лишнее и ничего не сломать

## Что это

Программа резервных копий, которой в хранилище можно всё. Если украдут её ключ, вору тоже можно всё. Вы урезаете права до того, чем она пользовалась две недели, и в последний день месяца не записывается архив. Более длинный взгляд в журнал показывает редкое право.

`storage.py` это хранилище, `backup.py` работает по ночам, `used.py` читает в журнале, какими правами программа пользовалась на самом деле. Права лежат в `all.txt`, `cut.txt` и `fixed.txt`, по одному в строке. День записан в `clock.txt`.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, хранилище с правами, которые урезали по двум неделям работы:

```sh
cd s12-least-privilege
echo 2026-11-24 > clock.txt
python3 storage.py cut.txt
```

Окно 2, та же папка. Шесть обычных ночей и последняя ночь месяца:

```sh
python3 backup.py 8089 2026-11-24 2026-11-29
python3 backup.py 8089 2026-11-30
```

Всё хорошо до 30-го числа:

```text
2026-11-24  finished, 3 done, 0 failed
...
2026-11-29  finished, 3 done, 0 failed
200  list the files
200  write the copy 2026-11-30
200  delete the old copy 2026-10-30
403  write the archive 2026-11: no right archive.write
2026-11-30  finished, 3 done, 1 failed
```

Ctrl+C в окне 1, верните день и запустите хранилище, где прав на одно больше, `archive.write`:

```sh
echo 2026-11-24 > clock.txt
python3 storage.py fixed.txt
```

Окно 2, те же ночи на порту 8091, а потом вор с ключом программы:

```sh
python3 backup.py 8091 2026-11-24 2026-11-29
python3 backup.py 8091 2026-11-30
sh ask.sh 8091 backup DELETE files/contracts
```

Архив записан, а вор по-прежнему ничего не может удалить:

```text
200  write the archive 2026-11
2026-11-30  finished, 4 done, 0 failed
no right files.delete
[403]
```

Как найти это право до поломки? Окно 3, та же папка, хранилище, где можно всё:

```sh
echo 2026-10-15 > clock.txt
python3 storage.py all.txt
```

Окно 2. Проживите сорок ночей и посмотрите в журнал, сначала за две недели, потом за сорок дней:

```sh
python3 backup.py 8088 2026-10-15 2026-11-23
python3 used.py 14 2026-11-23
python3 used.py 40 2026-11-23
```

```text
from 2026-11-10 to 2026-11-23
...
    0  archive.write
...
from 2026-10-15 to 2026-11-23
...
    1  archive.write
```

## Уровень 2. Изменить одно

Хранилище на порту 8091 работает, перезапускать его не нужно. Удалите из `fixed.txt` строку `copies.delete.old`. До запуска ночи запишите, какая из её строк станет `403`:

```sh
python3 backup.py 8091 2026-12-01
```

Кто это заметит и когда? Потом верните строку и запустите следующую ночь:

```sh
python3 backup.py 8091 2026-12-02
```

## Как убрать за собой

Ctrl+C во всех окнах с хранилищем, потом:

```sh
rm -f journal-*.txt
echo 2026-10-15 > clock.txt
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Connection refused` | хранилище не запущено или порт другой: `all.txt` 8088, `cut.txt` 8089, `fixed.txt` 8091 |
| `no right copies.replace` | эту ночь уже запускали, копия есть: возьмите следующий день или перезапустите хранилище |
| лишние строки `delete the old copy` | хранилище запустили с другим днём: поправьте `clock.txt` и перезапустите |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
200  list the files
200  write the copy 2026-12-01
403  delete the old copy 2026-10-31: no right copies.delete.old
2026-12-01  finished, 2 done, 1 failed
```

The copy is made, the old ones are no longer deleted. Nobody notices it until the disk is full. With the line back, the next night deletes both old copies:

```text
200  delete the old copy 2026-11-01
200  delete the old copy 2026-10-31
2026-12-02  finished, 4 done, 0 failed
```

</details>

<details>
<summary>По-русски</summary>

```text
200  list the files
200  write the copy 2026-12-01
403  delete the old copy 2026-10-31: no right copies.delete.old
2026-12-01  finished, 2 done, 1 failed
```

Копия сделана, а старые больше не удаляются. Заметят это, когда кончится место. Строка вернулась, и следующая ночь удаляет обе старые копии:

```text
200  delete the old copy 2026-11-01
200  delete the old copy 2026-10-31
2026-12-02  finished, 4 done, 0 failed
```

</details>
