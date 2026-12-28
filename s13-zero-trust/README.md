English | [Русский](#русский)

# Lesson 18. Zero Trust: Stop Trusting the Network

## What it is

One laptop in three places: in the office, at home, and stolen. First the network decides, and anyone who sits in the office gets the accounting. Then a gate checks the person and the device on every request.

`gate.py` is the gate: port 8013 plays the office network, 8014 plays the internet. `desk.py` is what the help desk can press. `state.json` holds people, devices, sessions and apps, the gate reads it on every request. The `.txt` files hold request headers, so the commands stay short.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the network decides:

```sh
cd s13-zero-trust
cp state.json start.json
python3 gate.py place
```

Window 2, same folder. Anybody from the office, without a name, and then Olga from home:

```sh
curl 127.0.0.1:8013/accounting
curl -K olga-work.txt 127.0.0.1:8014/accounting
```

```text
200  came from the office
403  not from the office
```

Press Ctrl+C in window 1 and start the gate that checks every request:

```sh
python3 gate.py every
```

Window 2. Olga from the office, from home, and from her home computer:

```sh
curl -K olga-work.txt 127.0.0.1:8013/accounting
curl -K olga-work.txt 127.0.0.1:8014/accounting
curl -K olga-home-pc.txt 127.0.0.1:8014/accounting
```

The place no longer matters, the person and the device do:

```text
200  olga + lap-17
200  olga + lap-17
403  not a company device
```

The laptop is stolen. Report it lost, then try it, and then a cookie the thief copied to another computer:

```sh
python3 desk.py lap-17 lost yes
curl -K olga-work.txt 127.0.0.1:8014/accounting
curl -K thief-copied-cookie.txt 127.0.0.1:8014/wiki
```

The laptop is refused, the copied cookie still opens the wiki:

```text
lap-17: lost = yes
403  lap-17 is reported lost
200  olga + unknown device
```

End all of Olga's sessions:

```sh
python3 desk.py olga revoke
curl -K thief-copied-cookie.txt 127.0.0.1:8014/wiki
```

```text
olga: 2 sessions ended
401  who are you?
```

## Level 2. Change one thing

Put everything back:

```sh
cp start.json state.json
```

Add an app `/reports` to `apps` in `state.json`: the group is `finance`, a company device isn't required. The gate doesn't need a restart. First write down what it'll answer to Olga from her home computer and to Denis, then check:

```sh
curl -K olga-home-pc.txt 127.0.0.1:8014/reports
curl -K denis.txt 127.0.0.1:8014/reports
```

One more question to yourself: the laptop is reported lost, and the thief has the copied cookie. What does your new app give them?

## How to clean up

Press Ctrl+C in window 1, then:

```sh
cp start.json state.json
rm start.json
```

## If something goes wrong

| You see | What to do |
|---|---|
| not the answer you expected | read the reason: it names the fact that didn't fit |
| `403` everywhere | old marks are still there: `cp start.json state.json` |
| the gate breaks after your edit | `state.json` needs a comma after the line above yours and no comma after the last one |

---

<a id="русский"></a>

# Урок 18. Zero Trust: не верить сети

## Что это

Один ноутбук в трёх местах: в офисе, дома и украден. Сначала решает сеть, и бухгалтерию получает любой, кто сидит в офисе. Потом ворота проверяют человека и устройство на каждом запросе.

`gate.py` это ворота: порт 8013 играет сеть офиса, 8014 играет интернет. `desk.py` это кнопки службы поддержки. В `state.json` люди, устройства, сессии и приложения, ворота читают его при каждом запросе. В файлах `.txt` лежат заголовки запроса, чтобы команды были короткими.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, решает сеть:

```sh
cd s13-zero-trust
cp state.json start.json
python3 gate.py place
```

Окно 2, та же папка. Кто угодно из офиса, без имени, а потом Ольга из дома:

```sh
curl 127.0.0.1:8013/accounting
curl -K olga-work.txt 127.0.0.1:8014/accounting
```

```text
200  came from the office
403  not from the office
```

Ctrl+C в окне 1, запустите ворота, которые проверяют каждый запрос:

```sh
python3 gate.py every
```

Окно 2. Ольга из офиса, из дома и с домашнего компьютера:

```sh
curl -K olga-work.txt 127.0.0.1:8013/accounting
curl -K olga-work.txt 127.0.0.1:8014/accounting
curl -K olga-home-pc.txt 127.0.0.1:8014/accounting
```

Место больше не важно, важны человек и устройство:

```text
200  olga + lap-17
200  olga + lap-17
403  not a company device
```

Ноутбук украли. Отметьте его потерянным, попробуйте с него, а потом с cookie, которую вор скопировал на другой компьютер:

```sh
python3 desk.py lap-17 lost yes
curl -K olga-work.txt 127.0.0.1:8014/accounting
curl -K thief-copied-cookie.txt 127.0.0.1:8014/wiki
```

Ноутбуку отказ, а скопированная cookie всё ещё открывает wiki:

```text
lap-17: lost = yes
403  lap-17 is reported lost
200  olga + unknown device
```

Закройте все сессии Ольги:

```sh
python3 desk.py olga revoke
curl -K thief-copied-cookie.txt 127.0.0.1:8014/wiki
```

```text
olga: 2 sessions ended
401  who are you?
```

## Уровень 2. Изменить одно

Верните всё как было:

```sh
cp start.json state.json
```

Добавьте в `state.json`, в `apps`, приложение `/reports`: группа `finance`, рабочее устройство не требуется. Ворота перезапускать не нужно. Сначала запишите, что они ответят Ольге с домашнего компьютера и Денису, потом проверьте:

```sh
curl -K olga-home-pc.txt 127.0.0.1:8014/reports
curl -K denis.txt 127.0.0.1:8014/reports
```

И ещё вопрос самому себе: ноутбук отмечен потерянным, а у вора скопированная cookie. Что даст ему ваше новое приложение?

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
cp start.json state.json
rm start.json
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| не тот ответ | прочитайте причину: она называет факт, который не сошёлся |
| везде `403` | остались прошлые отметки: `cp start.json state.json` |
| ворота сломались после вашей правки | в `state.json` нужна запятая после строки перед вашей и не нужна после последней |

---

## Answer / Ответ

<details>
<summary>English</summary>

The new line, with a comma after the line above it:

```text
    "/reports": {"group": "finance", "company_device": false}
```

```text
200  olga + unknown device
403  denis is not in finance
```

Now the thief:

```sh
python3 desk.py lap-17 lost yes
curl -K thief-copied-cookie.txt 127.0.0.1:8014/reports
```

```text
200  olga + unknown device
```

The cookie opens the reports, because you didn't ask for a company device. Reporting the laptop lost doesn't stop a copied cookie, `python3 desk.py olga revoke` does. The accounting stays closed for the thief.

</details>

<details>
<summary>По-русски</summary>

Новая строка, после предыдущей нужна запятая:

```text
    "/reports": {"group": "finance", "company_device": false}
```

```text
200  olga + unknown device
403  denis is not in finance
```

Теперь вор:

```sh
python3 desk.py lap-17 lost yes
curl -K thief-copied-cookie.txt 127.0.0.1:8014/reports
```

```text
200  olga + unknown device
```

Cookie открывает отчёты, потому что рабочее устройство вы не потребовали. Отметка «потерян» скопированную cookie не останавливает, её останавливает `python3 desk.py olga revoke`. Бухгалтерия для вора закрыта.

</details>
