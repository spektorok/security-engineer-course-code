English | [Русский](#русский)

# Lesson 43. The Interview: One Problem, 45 Minutes

## What it is

The interview task: companies buy the invoice service, design the sign-in for them. The first sketch works and lets in five attacks. Five decisions in one file stop them. Then you do the same out loud, in forty-five minutes, with a problem of your own.

`service.py` is the service, `attacks.py` makes one usual visit and five attacks on it. The decisions are in `design/weak.json` and `design/strong.json`.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the first sketch:

```sh
cd s36-interview-45
python3 service.py weak
```

Window 2, same folder:

```sh
python3 attacks.py
```

```text
usual: olga signs in and opens her invoice           200  works

1 another company writes olga's email in its answer  200  GOT IN
2 a client of mugs opens an invoice of teapots       200  GOT IN
3 igor has left, his old tab is still open           200  GOT IN
4 a stolen password, past the login of the company   200  GOT IN
5 mugs says: teapots.example is my domain            200  GOT IN

5 of 5 attacks got in
```

Press Ctrl+C in window 1 and start the good design:

```sh
python3 service.py strong
```

The same command in window 2:

```sh
python3 attacks.py
```

```text
usual: olga signs in and opens her invoice           200  works

1 another company writes olga's email in its answer  403  stopped
2 a client of mugs opens an invoice of teapots       404  stopped
3 igor has left, his old tab is still open           401  stopped
4 a stolen password, past the login of the company   403  stopped
5 mugs says: teapots.example is my domain            403  stopped

0 of 5 attacks got in
```

What are the five decisions?

```sh
diff design/weak.json design/strong.json
```

Now your own design. Copy the weak one:

```sh
cp design/weak.json design/mine.json
```

In `design/mine.json` replace the first two lines with the ones from `strong.json`. Guess which attacks will be stopped, then Ctrl+C in window 1 and check:

```sh
python3 service.py mine
```

Restart `service.py` before every run of `attacks.py`: one of the attacks fires Igor.

## Level 2. Change one thing

Forty-five minutes out loud. Set a timer, record your voice and take one problem:

- sign-in and permissions for a clinic: a doctor, the front desk, a patient;
- receiving files from clients for an accounting office;
- an AI assistant that answers clients about their invoices;
- a pipeline that puts this service on the server.

Five steps by the clock: 0-5 questions, 5-12 the drawing, 12-27 break it, 27-37 what goes first, 37-42 how you'll find out, 42-45 the summary.

Then listen to the recording. How many questions did you ask, how many attacks did you name yourself, did you say what stays open? Four questions, three attacks and one sentence about what's open is good for the first time.

Take three files from your `my-work` folder and add four lines to each: what it was, what you fixed, how you checked it, what's left.

## How to clean up

Press Ctrl+C in window 1.

```sh
rm design/mine.json
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Address already in use` | port 8036 is taken by an old window: Ctrl+C there |
| `Connection refused` | the service isn't running, first window 1 |
| `KeyError: 'session'` on the second run | Igor is already fired: start `service.py` again |
| `KeyError` when `mine` starts | one of the five lines is missing in the file |
| `JSONDecodeError` | a comma is missing or extra: there's none after the last line |

---

<a id="русский"></a>

# Урок 43. Собеседование: задача на 45 минут

## Что это

Задача с собеседования: сервис счетов покупают компании, спроектируйте для них вход. Первый набросок работает и пропускает пять атак. Их останавливают пять решений в одном файле. Потом вы делаете то же вслух, за сорок пять минут, на своей задаче.

`service.py` это сервис, `attacks.py` делает один обычный вход и пять атак на него. Решения лежат в `design/weak.json` и `design/strong.json`.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, первый набросок:

```sh
cd s36-interview-45
python3 service.py weak
```

Окно 2, та же папка:

```sh
python3 attacks.py
```

```text
usual: olga signs in and opens her invoice           200  works

1 another company writes olga's email in its answer  200  GOT IN
2 a client of mugs opens an invoice of teapots       200  GOT IN
3 igor has left, his old tab is still open           200  GOT IN
4 a stolen password, past the login of the company   200  GOT IN
5 mugs says: teapots.example is my domain            200  GOT IN

5 of 5 attacks got in
```

Ctrl+C в окне 1, запустите сильный вариант:

```sh
python3 service.py strong
```

Та же команда в окне 2:

```sh
python3 attacks.py
```

```text
usual: olga signs in and opens her invoice           200  works

1 another company writes olga's email in its answer  403  stopped
2 a client of mugs opens an invoice of teapots       404  stopped
3 igor has left, his old tab is still open           401  stopped
4 a stolen password, past the login of the company   403  stopped
5 mugs says: teapots.example is my domain            403  stopped

0 of 5 attacks got in
```

Какие это пять решений?

```sh
diff design/weak.json design/strong.json
```

Теперь свой вариант. Скопируйте слабый:

```sh
cp design/weak.json design/mine.json
```

В `design/mine.json` замените две первые строки на строки из `strong.json`. Угадайте, какие атаки остановятся, потом Ctrl+C в окне 1 и проверьте:

```sh
python3 service.py mine
```

Перед каждым запуском `attacks.py` запускайте `service.py` заново: одна из атак увольняет Игоря.

## Уровень 2. Изменить одно

Сорок пять минут вслух. Поставьте таймер, включите запись голоса и возьмите одну задачу:

- вход и права для клиники: врач, регистратура, пациент;
- приём файлов от клиентов для бухгалтерии;
- помощник с ИИ, который отвечает клиентам по их счетам;
- конвейер, который выкладывает этот сервис на сервер.

Пять ходов по минутам: 0-5 вопросы, 5-12 рисунок, 12-27 ломаем, 27-37 порядок, 37-42 как узнаем, 42-45 итог.

Потом послушайте запись. Сколько вопросов вы задали, сколько атак назвали сами, сказали ли, что остаётся открытым? Для первого раза хорошо: четыре вопроса, три атаки и одна фраза об открытом.

Выберите три файла из папки `my-work` и допишите к каждому четыре строки: что было, что исправил, как проверил, что осталось.

## Как убрать за собой

Ctrl+C в окне 1.

```sh
rm design/mine.json
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Address already in use` | порт 8036 занят старым окном: Ctrl+C в нём |
| `Connection refused` | сервис не запущен, сначала окно 1 |
| `KeyError: 'session'` при втором запуске | Игорь уже уволен: запустите `service.py` заново |
| `KeyError` при запуске `mine` | в файле пропала одна из пяти строк |
| `JSONDecodeError` | лишняя или пропавшая запятая: после последней строки её нет |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1: `3 of 5 attacks got in`. Attacks 1 and 2 are stopped: the first line decides how the service finds a person, the second one who may open an invoice.

Level 2, a sample for the clinic. The other side's answers are made up.

- **Questions.** Who signs in? Doctors, the front desk, patients. With what? The staff through the clinic's own login, patients with an email and a password. What's inside? Appointments, records, test results. What must not happen? A stranger reads a record. And the second one: at night a doctor can't open a patient's record.
- **Drawing.** Person, the clinic's login, the appointment service, the records. Arrow 1 is a signed answer "this is doctor Vera", arrow 2 a session number, arrow 3 a record number.
- **Break it.** 1. A patient changes the record number in the address. 2. The front desk opens test results. 3. A doctor was fired, the tab is still open. 4. A patient's password was guessed. 5. A doctor opens the record of a friend who isn't their patient.
- **Order.** Before launch, 1 and 2: check on every request whose record it is, and the front desk sees the appointment but not the results. For two weeks, as a stopgap: staff sessions last one hour, a second factor for the patient before test results, somebody else's record opens only through an emergency door with a written reason. Open, and said out loud: one hour after somebody is fired, and a curious doctor whom we'll see but not stop.
- **How we find out.** The journal has when, who, from where, what, how it ended, and the record number. The rule: one employee opened ten records of other people's patients in an hour. First action: call them. Wasn't them? Change the password and close the sessions at once.

</details>

<details>
<summary>По-русски</summary>

Уровень 1: `3 of 5 attacks got in`. Остановлены атаки 1 и 2: первая строка решает, как сервис находит человека, вторая, кому открывается счёт.

Уровень 2, пример про клинику. Ответы собеседника придуманы.

- **Вопросы.** Кто входит? Врачи, регистратура, пациенты. Чем? Сотрудники через вход клиники, пациенты по почте и паролю. Что внутри? Записи на приём, карты, анализы. Что нельзя испортить? Чужой человек читает карту. И второе: врач ночью не может открыть карту больного.
- **Рисунок.** Человек, вход клиники, сервис записи, карты. Стрелка 1 это ответ с подписью «это врач Вера», стрелка 2 номер сессии, стрелка 3 номер карты.
- **Ломаем.** 1. Пациент меняет номер карты в адресе. 2. Регистратура открывает анализы. 3. Врач уволен, вкладка открыта. 4. Пароль пациента подобрали. 5. Врач открывает карту знакомой, она не его пациентка.
- **Порядок.** До запуска 1 и 2: на каждом запросе сверяем, чья карта, а регистратура видит время приёма, но не анализы. Временно, на две недели: сессии сотрудников один час, пациенту второй фактор перед анализами, не своя карта открывается через аварийную дверь с записанной причиной. Открыто и сказано вслух: час после увольнения и любопытный врач, которого мы увидим, но не остановим.
- **Как узнаем.** В журнале когда, кто, откуда, что, чем кончилось и номер карты. Правило: один сотрудник открыл десять не своих карт за час. Первое действие: позвонить ему. Не он? Сменить пароль и сразу закрыть сессии.

</details>
