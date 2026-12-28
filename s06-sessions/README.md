English | [Русский](#русский)

# Lesson 6. Sessions: What Really Happens When You Click Sign Out

## What it is

The life of one session: sign-in, theft, sign-out. On port 8841 the Sign out button erases the number only in the browser, and a stolen copy works forever. On port 8842 the server forgets the number itself, and time runs out on its own: 10 seconds without a request, 30 seconds in total. A real service has minutes and hours, here they're short so you can watch them.

`anna.jar` is the cookie in Anna's browser, `other.jar` is the thief's copy.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1:

```sh
cd s06-sessions
python3 sessions.py
```

Window 2, same folder. Anna signs in, the thief copies her number, Anna signs out, then both ask for her invoice:

```sh
curl -i -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8841/login
cp anna.jar other.jar
curl -i -b anna.jar -c anna.jar -X POST http://127.0.0.1:8841/logout
curl -i -b anna.jar http://127.0.0.1:8841/invoices/1001
curl -i -b other.jar http://127.0.0.1:8841/invoices/1001
```

Anna is out, the thief is still in:

```text
HTTP/1.1 401 Unauthorized
...
{"error": "sign in first"}
HTTP/1.1 200 OK
...
{"id": 1001, "owner": "anna", "sum": 120}
```

Window 1: press Ctrl+C and start the fixed version.

```sh
python3 sessions.py --fixed
```

Window 2. Paste all four commands at once, an idle number lives here for 10 seconds:

```sh
curl -i -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8842/login
cp anna.jar other.jar
curl -i -b anna.jar -c anna.jar -X POST http://127.0.0.1:8842/logout
curl -i -b other.jar http://127.0.0.1:8842/invoices/1001
```

```text
HTTP/1.1 401 Unauthorized
...
{"error": "sign in first"}
```

The proof is in window 1, the server has nothing left to accept:

```text
200  POST /logout   open sessions: 0
```

And the full time. This one asks every 5 seconds without a rest, and it takes 40 seconds:

```sh
sh knock.sh
```

```text
  0 s   200
...
 25 s   200
 30 s   401
 35 s   401
```

## Keep for the last lesson

Copy the two answers to the request with `other.jar` after the sign-out into `my-work/s06-logout.txt`: 200 from port 8841 (before) and 401 from 8842 (after). `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

**Your own account.** Open the list of devices or sessions in your mail account. In Google it's "Your devices", in Microsoft "Recent activity". Close the ones you don't recognize and the ones you haven't used for half a year. Don't send anybody a picture of that list.

**The code.** Which one number in `sessions.py` has to change so that Anna is still in after 12 idle seconds? Change it, restart with `--fixed` and check:

```sh
curl -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8842/login
sleep 12
curl -i -b anna.jar http://127.0.0.1:8842/invoices/1001
```

## How to clean up

Press Ctrl+C in window 1, put the number in `sessions.py` back, then:

```sh
rm anna.jar other.jar
```

---

<a id="русский"></a>

# Урок 6. Сессии: что происходит, когда вы нажали «Выйти»

## Что это

Жизнь одной сессии: вход, кража, выход. На порту 8841 кнопка «Выйти» стирает номер только в браузере, и украденная копия работает вечно. На порту 8842 номер забывает сам сервер, и время кончается само: 10 секунд без запросов, 30 секунд всего. В настоящем сервисе это минуты и часы, здесь сроки короткие, чтобы их было видно.

`anna.jar` это cookie в браузере Анны, `other.jar` копия у вора.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1:

```sh
cd s06-sessions
python3 sessions.py
```

Окно 2, та же папка. Анна входит, вор копирует её номер, Анна выходит, потом оба просят её счёт:

```sh
curl -i -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8841/login
cp anna.jar other.jar
curl -i -b anna.jar -c anna.jar -X POST http://127.0.0.1:8841/logout
curl -i -b anna.jar http://127.0.0.1:8841/invoices/1001
curl -i -b other.jar http://127.0.0.1:8841/invoices/1001
```

Анна вышла, вор всё ещё внутри:

```text
HTTP/1.1 401 Unauthorized
...
{"error": "sign in first"}
HTTP/1.1 200 OK
...
{"id": 1001, "owner": "anna", "sum": 120}
```

Окно 1: Ctrl+C и запустите исправленную версию.

```sh
python3 sessions.py --fixed
```

Окно 2. Вставьте все четыре команды сразу, номер без дела живёт здесь 10 секунд:

```sh
curl -i -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8842/login
cp anna.jar other.jar
curl -i -b anna.jar -c anna.jar -X POST http://127.0.0.1:8842/logout
curl -i -b other.jar http://127.0.0.1:8842/invoices/1001
```

```text
HTTP/1.1 401 Unauthorized
...
{"error": "sign in first"}
```

Доказательство в окне 1, серверу больше нечего принимать:

```text
200  POST /logout   open sessions: 0
```

И полный срок. Эта программа спрашивает каждые 5 секунд без отдыха и работает 40 секунд:

```sh
sh knock.sh
```

```text
  0 s   200
...
 25 s   200
 30 s   401
 35 s   401
```

## В папку работ

Скопируйте в `my-work/s06-logout.txt` два ответа на запрос с `other.jar` после выхода: 200 с порта 8841 (было) и 401 с порта 8842 (стало). Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

**Ваш аккаунт.** Откройте в своей почте список устройств или сеансов. В Google это «Ваши устройства», в Microsoft «Последние действия». Закройте незнакомые и те, которыми полгода не пользовались. Снимок списка никому не отправляйте.

**Код.** Какое одно число в `sessions.py` надо поменять, чтобы после 12 секунд без дела Анна была ещё внутри? Поменяйте, перезапустите с `--fixed` и проверьте:

```sh
curl -c anna.jar -d '{"name": "anna", "password": "anna-test"}' http://127.0.0.1:8842/login
sleep 12
curl -i -b anna.jar http://127.0.0.1:8842/invoices/1001
```

## Как убрать за собой

Ctrl+C в окне 1, число в `sessions.py` верните, потом:

```sh
rm anna.jar other.jar
```

---

## Answer / Ответ

<details>
<summary>English</summary>

`IDLE = 10` becomes `IDLE = 20`. After 12 seconds the invoice opens with 200, before the change it was 401.

In the mail account you did it right if only your own devices are left, and the closed one asks to sign in again.

</details>

<details>
<summary>По-русски</summary>

`IDLE = 10` поменять на `IDLE = 20`. Через 12 секунд счёт открывается с кодом 200, до изменения был 401.

В почте всё верно, если в списке остались только ваши устройства, а закрытое просит войти заново.

</details>
