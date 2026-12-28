English | [Русский](#русский)

# Lesson 3. Networking From Scratch: Address, Port, DNS, NAT and Firewall

## What it is

One server with two programs: a shop on port 8830 and an orders panel on 8831 that somebody forgot. You see three different answers of a network: a page, a refusal and silence.

A real firewall lives in the system or in the cloud and needs an administrator. Here `server.py --firewall` plays its part.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s35a-network
python3 server.py
```

Window 2: the shop, the forgotten panel, a port where nobody listens, and a name that doesn't exist.

```sh
curl http://127.0.0.1:8830/
curl http://127.0.0.1:8831/
curl http://127.0.0.1:8832/
curl http://shop.invalid/
```

```text
Teapot shop. Clay teapot, 120
Orders panel, for our own people
1001  Anna Test   120
1002  Boris Test  9400
curl: (7) Failed to connect to 127.0.0.1 port 8832 after <n> ms: Couldn't connect to server
curl: (6) Could not resolve host: shop.invalid
```

Error 7 means "I'm here, but this door is closed". Error 6 means the name wasn't found.

Press Ctrl+C in window 1 and start the server with the firewall:

```sh
python3 server.py --firewall
```

Window 2, the same panel again:

```sh
curl -m 5 http://127.0.0.1:8831/
curl http://127.0.0.1:8830/
```

Five seconds of silence for the panel, the shop answers as before:

```text
curl: (28) Operation timed out after <n> milliseconds with 0 bytes received
Teapot shop. Clay teapot, 120
```

## Level 2. Change one thing

**Two addresses of yours.** Find the home one: on a Mac in System Settings, Wi-Fi, Details; on Windows with `ipconfig` in plain PowerShell (even if you work in WSL); on Linux with `hostname -I`. Then ask what address the sites see, it's the `ip=` line:

```sh
curl https://cloudflare.com/cdn-cgi/trace
```

Why are they different? This is the only command here that goes to the internet.

**One rule.** Let strangers knock on port 8831 too: change one line in `server.py`, restart it with `--firewall` and ask for the panel again. Which line is it?

## How to clean up

Press Ctrl+C in window 1 and put the line in `server.py` back. The server leaves no files. Don't show your outside address to anybody.

---

<a id="русский"></a>

# Урок 3. Сеть с нуля: адрес, порт, DNS, NAT и firewall

## Что это

Один сервер с двумя программами: магазин на порту 8830 и забытая панель заказов на 8831. Вы увидите три разных ответа сети: страницу, отказ и тишину.

Настоящий firewall стоит в системе или в облаке, и для него нужны права администратора. Здесь его изображает `server.py --firewall`.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s35a-network
python3 server.py
```

Окно 2: магазин, забытая панель, порт, на котором никого нет, и имя, которого не существует.

```sh
curl http://127.0.0.1:8830/
curl http://127.0.0.1:8831/
curl http://127.0.0.1:8832/
curl http://shop.invalid/
```

```text
Teapot shop. Clay teapot, 120
Orders panel, for our own people
1001  Anna Test   120
1002  Boris Test  9400
curl: (7) Failed to connect to 127.0.0.1 port 8832 after <n> ms: Couldn't connect to server
curl: (6) Could not resolve host: shop.invalid
```

Ошибка 7 значит «я здесь, но эта дверь закрыта». Ошибка 6 значит, что имя не нашлось.

Ctrl+C в окне 1, запустите сервер с firewall:

```sh
python3 server.py --firewall
```

Окно 2, снова та же панель:

```sh
curl -m 5 http://127.0.0.1:8831/
curl http://127.0.0.1:8830/
```

На панель пять секунд тишины, магазин отвечает как раньше:

```text
curl: (28) Operation timed out after <n> milliseconds with 0 bytes received
Teapot shop. Clay teapot, 120
```

## Уровень 2. Изменить одно

**Два ваших адреса.** Найдите домашний: на Mac в Системных настройках, Wi-Fi, «Подробнее»; на Windows командой `ipconfig` в обычном PowerShell (даже если работаете в WSL); на Linux командой `hostname -I`. Потом спросите, какой адрес видят сайты, это строка `ip=`:

```sh
curl https://cloudflare.com/cdn-cgi/trace
```

Почему они разные? Это единственная команда здесь, которая ходит в интернет.

**Одно правило.** Пустите чужих и на порт 8831: поменяйте в `server.py` одну строку, перезапустите с `--firewall` и снова попросите панель. Какая это строка?

## Как убрать за собой

Ctrl+C в окне 1, строку в `server.py` верните как было. Файлов сервер не оставляет. Внешний адрес никому не показывайте.

---

## Answer / Ответ

<details>
<summary>English</summary>

The home address starts with 192.168, 10, or 172.16 to 172.31. Sites see the address of your router: it swaps yours for its own, and that is NAT. If both are the same, the computer is connected without a router, which is common on servers. If the outside one is from another city, a VPN is on.

The line is `ALLOW = {8830}`. With `ALLOW = {8830, 8831}` the panel answers again.

</details>

<details>
<summary>По-русски</summary>

Домашний адрес начинается с 192.168, 10 или с 172.16-172.31. Сайты видят адрес вашего роутера: он подставляет свой вместо вашего, это и есть NAT. Если адреса одинаковые, компьютер подключён без роутера, так бывает на серверах. Если внешний из другого города, включён VPN.

Строка `ALLOW = {8830}`. С `ALLOW = {8830, 8831}` панель снова отвечает.

</details>
