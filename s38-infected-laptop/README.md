English | [Русский](#русский)

# Lesson 40. An infected laptop: EDR, ransomware, and backups that survive

## What it is

Olga opened an attachment, and by the evening the files on her laptop are spoiled. Two questions: could it have been seen earlier, and what can the program reach from her laptop? The answer to the second one is a table of rights, and it decides whether you still have backups in the morning.

`look.py` asks the events two ways, like an antivirus and like an EDR. `reach.py` reads the rights in `places.json`. `restore.py` picks a backup from `copies.csv`.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

There is no malware here in any form. `events.log` is an invented list of events, `places.json` is a table of rights. The programs only read them and change nothing.

## Level 1. Repeat the lesson

One laptop, two questions. The antivirus asks whether the name is on its list, the EDR asks who started whom:

```sh
cd s38-infected-laptop
python3 look.py antivirus
python3 look.py edr
```

The first finds nothing, the second shows the whole chain:

```text
updater.tmp    not on the list
excel          not on the list
09:10:04  mail           started
13:52:11  word           opened invoice-0119.docm
13:52:40  script-runner  started                                  <-- a document started a script
13:52:58  script-runner  connected to 203.0.113.80                <-- a document started a script
13:54:30  updater.tmp    started                                  <-- started by script-runner
14:05:00  updater.tmp    tried 25 names at the invoice service    <-- started by script-runner
14:12:09  excel          opened january.xlsx

chain: olga > mail > word > script-runner > updater.tmp
```

What can be spoiled from Olga's account, with three ways to keep backups:

```sh
python3 reach.py olga
```

The backups are lost only if they lie on the same server:

```text
same server
...
   LOST  COPIES in the next folder
...
   safe  COPIES on another server
...
   safe  COPIES with a lock for 30 days
```

And if the thief gets the account of Denis, the administrator:

```sh
python3 reach.py denis
```

```text
   LOST  COPIES in the next folder
...
   LOST  COPIES on another server
...
   safe  COPIES with a lock for 30 days
```

Now which backup do you take, and how much work has to be entered again?

```sh
python3 restore.py --pick
```

The newest one is already spoiled, only 212 invoices out of 1409 open:

```text
2027-01-19T02:00  invoices 1402, opened 1402
2027-01-19T15:00  invoices 1409, opened 212

take 2027-01-19T02:00, work to enter again: 12 h 50 min
```

## Keep for the last lesson

Save the answer of `python3 reach.py me` with your own places in `my-work/s38-copies.txt`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

Your own backups. In `places.json` put a comma after the block `"locked copies": {...}` and add yours:

```text
  "my home": {
    "my laptop": ["me"],
    "cloud folder that syncs": ["me"],
    "disk in the drawer": []
  }
```

Look at it:

```sh
python3 reach.py me
```

Then write in your real places. For each one ask: can it be erased from this laptop by somebody who is already signed in here? Which of your places are `safe`?

## How to clean up

Delete your block from `places.json`, and the comma before it. Nothing else is left.

## If something goes wrong

| You see | What to do |
|---|---|
| `JSONDecodeError` | a comma in `places.json`: it stands between the blocks, there's none after the last one |
| `IndexError: list index out of range` | the name is missing: `python3 reach.py olga` |
| `KeyError` in `look.py` | the word is `antivirus` or `edr` |
| `safe` everywhere | the name is written differently. In the table they're in small letters: `olga`, `denis`, `me` |

---

<a id="русский"></a>

# Урок 40. Заражён ноутбук: EDR, шифровальщик и копии, которые выживут

## Что это

Ольга открыла вложение, и к вечеру файлы на её ноутбуке испорчены. Два вопроса: можно ли было увидеть это раньше и до чего программа дотянется с её ноутбука? Ответ на второй это таблица прав, и от неё зависит, будут ли у вас утром копии.

`look.py` спрашивает события двумя способами, как антивирус и как EDR. `reach.py` читает права в `places.json`. `restore.py` выбирает копию из `copies.csv`.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Вредной программы здесь нет ни в каком виде. `events.log` это придуманный список событий, `places.json` это таблица прав. Программы только читают их и ничего не меняют.

## Уровень 1. Повторить показ

Один ноутбук, два вопроса. Антивирус спрашивает, есть ли имя в списке, EDR спрашивает, кто кого запустил:

```sh
cd s38-infected-laptop
python3 look.py antivirus
python3 look.py edr
```

Первый ничего не находит, второй показывает всю цепочку:

```text
updater.tmp    not on the list
excel          not on the list
09:10:04  mail           started
13:52:11  word           opened invoice-0119.docm
13:52:40  script-runner  started                                  <-- a document started a script
13:52:58  script-runner  connected to 203.0.113.80                <-- a document started a script
13:54:30  updater.tmp    started                                  <-- started by script-runner
14:05:00  updater.tmp    tried 25 names at the invoice service    <-- started by script-runner
14:12:09  excel          opened january.xlsx

chain: olga > mail > word > script-runner > updater.tmp
```

Что можно испортить от имени Ольги, если копии хранить тремя способами:

```sh
python3 reach.py olga
```

Копии потеряны только тогда, когда лежат на том же сервере:

```text
same server
...
   LOST  COPIES in the next folder
...
   safe  COPIES on another server
...
   safe  COPIES with a lock for 30 days
```

А если вору досталась запись Дениса, администратора:

```sh
python3 reach.py denis
```

```text
   LOST  COPIES in the next folder
...
   LOST  COPIES on another server
...
   safe  COPIES with a lock for 30 days
```

Какую копию берём и сколько работы ввести заново?

```sh
python3 restore.py --pick
```

Самая свежая уже испорчена, из 1409 счетов открываются 212:

```text
2027-01-19T02:00  invoices 1402, opened 1402
2027-01-19T15:00  invoices 1409, opened 212

take 2027-01-19T02:00, work to enter again: 12 h 50 min
```

## В папку работ

Сохраните в `my-work/s38-copies.txt` ответ `python3 reach.py me` с вашими местами. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Ваши копии. В `places.json` после блока `"locked copies": {...}` поставьте запятую и добавьте свой:

```text
  "my home": {
    "my laptop": ["me"],
    "cloud folder that syncs": ["me"],
    "disk in the drawer": []
  }
```

Посмотрите:

```sh
python3 reach.py me
```

Потом впишите свои настоящие места. Для каждого спросите: можно ли стереть это с ноутбука, если на нём уже вошли? Какие из ваших мест `safe`?

## Как убрать за собой

Удалите свой блок из `places.json` вместе с запятой перед ним. Других следов нет.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `JSONDecodeError` | запятая в `places.json`: она нужна между блоками, после последнего её нет |
| `IndexError: list index out of range` | не написано имя: `python3 reach.py olga` |
| `KeyError` у `look.py` | слово только `antivirus` или `edr` |
| везде `safe` | имя написано иначе. В таблице маленькими буквами: `olga`, `denis`, `me` |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
my home
   LOST  my laptop
   LOST  cloud folder that syncs
   safe  disk in the drawer
```

A folder that syncs isn't a backup: a spoiled file goes to the cloud as it is. If every line of yours says `LOST`, make one copy on a disk that isn't plugged in, and then open three files from it.

</details>

<details>
<summary>По-русски</summary>

```text
my home
   LOST  my laptop
   LOST  cloud folder that syncs
   safe  disk in the drawer
```

Папка, которая синхронизируется, это не копия: испорченный файл уедет в облако как есть. Если у вас все строки `LOST`, заведите одну копию на диске, который не подключён, а потом откройте с неё три файла.

</details>
