English | [Русский](#русский)

# Lesson 19. Certificate Has Expired: What Happens and How to Fix It

## What it is

A site's certificate ended yesterday, and a program that takes a report every morning gets nothing. You issue a new one and still see the old error, because the server hasn't read the new file. Then you find out what else is checked besides the date.

`start.sh` makes the authority and an expired certificate and starts the site. `make.sh` issues certificates, `report.sh` is the program, `look.sh` asks the running site how long its certificate will live. `report-nocheck.sh` and `edit_date.py` show two bad ways out from the video: switching the check off, and changing the date by hand.

You need Python 3.9 or newer, `curl` and `openssl` 3 or newer. On Windows use WSL, see the [main README](../README.md#windows).

The certificate authority here is a training one. Only this folder trusts it. Never add its root to your system or browser.

## Level 1. Repeat the lesson

Window 1, a site with a certificate that ended yesterday:

```sh
cd s19-certificates-pki
sh start.sh
```

Window 2, same folder:

```sh
sh report.sh 2>&1 | head -1
```

```text
curl: (60) SSL certificate problem: certificate has expired
```

Issue a new certificate and try again:

```sh
sh make.sh site
sh report.sh 2>&1 | head -1
```

The file is new, the answer is the same. The server read its certificate once, when it started:

```text
ready: site.pem, chain.pem, 30 days
curl: (60) SSL certificate problem: certificate has expired
```

Press Ctrl+C in window 1 and run `sh start.sh` again. Then, in window 2:

```sh
sh report.sh
sh look.sh 10
```

```text
200  report: 9520 USD
notAfter=<date>
fine, more than 10 days left
```

## Level 2. Change one thing

In `names.cnf` change `DNS:invoices.localhost` to `DNS:billing.localhost` and issue the certificate again:

```sh
sh make.sh site
```

Restart the site in window 1. The chain is right, the date is fine. What will the program say now, and why?

```sh
sh report.sh 2>&1 | head -1
```

Then put the name back, issue once more, restart, and get the report.

## How to clean up

Press Ctrl+C in window 1, then:

```sh
rm *.pem *.csr errors.log
rm -r work
```

## If something goes wrong

| You see | What to do |
|---|---|
| the report arrives at once, no error | files from the last time are still here: clean up and start again |
| `expired` after the new certificate | the site wasn't restarted |
| `something went wrong, look into errors.log` | open that file, the reason is in its last lines |
| `Could not resolve host` | an old curl: `sh report.sh --resolve invoices.localhost:8019:127.0.0.1` |

---

<a id="русский"></a>

# Урок 19. Сертификат просрочен: что происходит и как чинить

## Что это

Сертификат сайта закончился вчера, и программа, которая каждое утро берёт отчёт, не получает ничего. Вы выпускаете новый и видите ту же ошибку, потому что сервер новый файл ещё не прочитал. Потом выясняете, что проверяется кроме срока.

`start.sh` делает центр сертификации, просроченный сертификат и запускает сайт. `make.sh` выпускает сертификаты, `report.sh` это программа, `look.sh` спрашивает у работающего сайта, сколько проживёт его сертификат. `report-nocheck.sh` и `edit_date.py` это два плохих выхода из ролика: выключить проверку и поправить дату руками.

Нужны Python 3.9 или новее, `curl` и `openssl` 3 или новее. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Центр сертификации здесь учебный, ему верит только эта папка. Никогда не добавляйте его корень в систему или браузер.

## Уровень 1. Повторить показ

Окно 1, сайт с сертификатом, который закончился вчера:

```sh
cd s19-certificates-pki
sh start.sh
```

Окно 2, та же папка:

```sh
sh report.sh 2>&1 | head -1
```

```text
curl: (60) SSL certificate problem: certificate has expired
```

Выпустите новый сертификат и попробуйте снова:

```sh
sh make.sh site
sh report.sh 2>&1 | head -1
```

Файл новый, ответ прежний. Сервер читает сертификат один раз, при запуске:

```text
ready: site.pem, chain.pem, 30 days
curl: (60) SSL certificate problem: certificate has expired
```

Нажмите Ctrl+C в окне 1 и снова запустите `sh start.sh`. Потом в окне 2:

```sh
sh report.sh
sh look.sh 10
```

```text
200  report: 9520 USD
notAfter=<date>
fine, more than 10 days left
```

## Уровень 2. Изменить одно

В `names.cnf` замените `DNS:invoices.localhost` на `DNS:billing.localhost` и выпустите сертификат снова:

```sh
sh make.sh site
```

Перезапустите сайт в окне 1. Цепочка верная, срок в порядке. Что теперь ответит программа и почему?

```sh
sh report.sh 2>&1 | head -1
```

Потом верните имя, выпустите сертификат ещё раз, перезапустите и получите отчёт.

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
rm *.pem *.csr errors.log
rm -r work
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| отчёт пришёл сразу, ошибки нет | остались файлы с прошлого раза: уберите за собой и начните снова |
| `expired` после нового сертификата | сайт не перезапустили |
| `something went wrong, look into errors.log` | откройте этот файл, причина в последних строках |
| `Could not resolve host` | старый curl: `sh report.sh --resolve invoices.localhost:8019:127.0.0.1` |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
curl: (60) SSL: no alternative certificate subject name matches target host name 'invoices.localhost'
```

The client checks three things: who signed, until when, and for which name. The first two are fine, the name belongs to somebody else. (An older curl says it in other words.)

</details>

<details>
<summary>По-русски</summary>

```text
curl: (60) SSL: no alternative certificate subject name matches target host name 'invoices.localhost'
```

Клиент проверяет три вещи: кто подписал, до какого числа и на какое имя. Первые две в порядке, а имя чужое. (Старый curl скажет это другими словами.)

</details>
