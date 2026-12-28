English | [Русский](#русский)

# Lesson 20. What Happens When You Open HTTPS: TLS and mTLS Step by Step

## What it is

One request through a cafe Wi-Fi, first in the open and then with TLS 1.3. You sit in the Wi-Fi's seat and see the password, and then only the name of the site and noise. After that both sides show a certificate (mTLS), and you find out why a certificate alone isn't enough.

`start.sh` starts the site and the Wi-Fi, `wire.py` is the Wi-Fi, `site.py` is the site, `report.py` is the program, `make.sh` issues training certificates.

You need a recent Python 3 and `openssl`. Check with `python3 -c "import ssl; print(ssl.OPENSSL_VERSION)"`. If it says `LibreSSL 2`, your Python only speaks TLS 1.2 as a server, and level 1 will look different: take a newer one from python.org. On Windows use WSL, see the [main README](../README.md#windows).

`wire.py` plays the cafe Wi-Fi. It listens on 127.0.0.1 and passes everything only to the training site next to it, no other address can be set. Listening to other people's traffic is a crime in most countries. The certificates are training ones, don't add their root to your system.

## Level 1. Repeat the lesson

Window 1, no protection. This window shows what the Wi-Fi sees:

```sh
cd s18-tls
sh start.sh http
```

Window 2, same folder:

```sh
python3 report.py http
```

```text
200  report: 9520 USD
```

Find the password in window 1:

```text
program >  plain text                 47 bytes
    GET /report HTTP/1.0
    X-Password: demo-olga
```

Press Ctrl+C in window 1 and start it with TLS:

```sh
sh start.sh https
```

Window 2:

```sh
python3 report.py https
```

The answer is the same `200`. In window 1 the Wi-Fi now reads only the name of the site. Your sizes may differ:

```text
program >  hello from the program   1550 bytes   I can read: invoices.localhost
site    >  hello from the site      1210 bytes
site    >  noise                      23 bytes
site    >  noise                    1640 bytes
...
```

## Level 2. Change one thing

Now the programs show certificates too. Restart window 1:

```sh
sh start.sh mtls
```

Window 2, Olga's program and the delivery program:

```sh
python3 report.py olga-report
python3 report.py delivery
```

```text
200  report: 9520 USD
200  report: 9520 USD
```

The delivery reads a report that isn't for it: the site checked the certificate and didn't look at the name in it. Restart window 1 once more:

```sh
sh start.sh mtls-names
```

Run the same two commands:

```text
200  report: 9520 USD
403  I know you, but this report is not for you
```

Make a third program and come with it:

```sh
sh make.sh program audit
python3 report.py audit
```

```text
ready: audit-chain.pem, audit-key.pem
403  I know you, but this report is not for you
```

Let `audit` read the report and keep the delivery out. Where is that decided?

## How to clean up

Press Ctrl+C in window 1, then:

```sh
rm *.pem *.csr site.log errors.log
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Training Issuer` in the https window | your Python only speaks TLS 1.2, take a newer one |
| `CERTIFICATE_VERIFY_FAILED` | files from different runs got mixed: clean up and start again |
| `ConnectionRefusedError` | window 1 isn't running |
| `something went wrong, look into errors.log` | open that file, the reason is in its last line |

---

<a id="русский"></a>

# Урок 20. Что происходит, пока открывается HTTPS: TLS и mTLS по шагам

## Что это

Один запрос через Wi-Fi в кафе, сначала открытый, потом через TLS 1.3. Вы сидите на месте этого Wi-Fi и видите пароль, а потом только имя сайта и шум. Дальше сертификат показывают обе стороны (mTLS), и вы узнаёте, почему одного сертификата мало.

`start.sh` запускает сайт и Wi-Fi, `wire.py` это Wi-Fi, `site.py` это сайт, `report.py` это программа, `make.sh` выпускает учебные сертификаты.

Нужны свежий Python 3 и `openssl`. Проверьте: `python3 -c "import ssl; print(ssl.OPENSSL_VERSION)"`. Если ответ `LibreSSL 2`, ваш Python как сервер умеет только TLS 1.2, и уровень 1 будет выглядеть иначе: возьмите новый с python.org. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`wire.py` играет Wi-Fi в кафе. Он слушает 127.0.0.1 и передаёт всё только учебному сайту рядом, другой адрес в нём не задать. Слушать чужой трафик почти везде преступление. Сертификаты учебные, их корень в систему не добавляйте.

## Уровень 1. Повторить показ

Окно 1, без защиты. Здесь видно то, что видит Wi-Fi:

```sh
cd s18-tls
sh start.sh http
```

Окно 2, та же папка:

```sh
python3 report.py http
```

```text
200  report: 9520 USD
```

Найдите пароль в окне 1:

```text
program >  plain text                 47 bytes
    GET /report HTTP/1.0
    X-Password: demo-olga
```

Ctrl+C в окне 1, запустите с TLS:

```sh
sh start.sh https
```

Окно 2:

```sh
python3 report.py https
```

Ответ тот же, `200`. А Wi-Fi в окне 1 читает теперь только имя сайта. Размеры у вас могут быть другими:

```text
program >  hello from the program   1550 bytes   I can read: invoices.localhost
site    >  hello from the site      1210 bytes
site    >  noise                      23 bytes
site    >  noise                    1640 bytes
...
```

## Уровень 2. Изменить одно

Теперь сертификат показывают и программы. Перезапустите окно 1:

```sh
sh start.sh mtls
```

Окно 2, программа Ольги и программа доставки:

```sh
python3 report.py olga-report
python3 report.py delivery
```

```text
200  report: 9520 USD
200  report: 9520 USD
```

Доставка читает чужой отчёт: сайт проверил сертификат, а на имя в нём не посмотрел. Ещё раз перезапустите окно 1:

```sh
sh start.sh mtls-names
```

Повторите те же две команды:

```text
200  report: 9520 USD
403  I know you, but this report is not for you
```

Сделайте третью программу и придите с ней:

```sh
sh make.sh program audit
python3 report.py audit
```

```text
ready: audit-chain.pem, audit-key.pem
403  I know you, but this report is not for you
```

Пустите к отчёту `audit`, а доставку не пускайте. Где это решается?

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
rm *.pem *.csr site.log errors.log
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Training Issuer` в окне https | ваш Python умеет только TLS 1.2, возьмите новый |
| `CERTIFICATE_VERIFY_FAILED` | смешались файлы разных запусков: уберите за собой и начните снова |
| `ConnectionRefusedError` | окно 1 не запущено |
| `something went wrong, look into errors.log` | откройте этот файл, причина в последней строке |

---

## Answer / Ответ

<details>
<summary>English</summary>

In `site.py`, in the list of names:

```python
MAY_READ_REPORT = {"olga-report", "audit"}
```

Restart window 1. `audit` gets `200`, the delivery still gets `403`. The certificate says who came, the list says what they may do.

</details>

<details>
<summary>По-русски</summary>

В `site.py`, в списке имён:

```python
MAY_READ_REPORT = {"olga-report", "audit"}
```

Перезапустите окно 1. `audit` получит `200`, доставка по-прежнему `403`. Сертификат говорит, кто пришёл, а список говорит, что ему можно.

</details>
