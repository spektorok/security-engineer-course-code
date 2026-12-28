English | [Русский](#русский)

# Lesson 2. How a Request Works: HTTP, Headers, Cookies and Status Codes

## What it is

The sign-in page of the teapot shop, twice. On port 8802 the cookie holds the name of the person, and anyone can write another name there. On port 8812 the cookie holds a long random number, and the name stays on the server. The server's window shows every request exactly as it arrived.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the version with the hole:

```sh
cd s02-http-request
python3 login.py
```

Window 2, same folder, the fixed version:

```sh
python3 login.py --fixed
```

Window 3, same folder. Sign in as Anna, open her account, then change one word in the cookie:

```sh
curl -i -d 'login=anna&password=anna-test' http://127.0.0.1:8802/login
curl -i -b 'user=anna' http://127.0.0.1:8802/account
curl -i -b 'user=boris' http://127.0.0.1:8802/account
```

Boris's invoice opens without his password:

```text
HTTP/1.1 303 See Other
Location: /account
Set-Cookie: user=anna; Path=/
...
<h1>Hello, anna</h1><p>Invoice 1001, sum 120</p>
...
<h1>Hello, boris</h1><p>Invoice 1002, sum 9400</p>
```

The same trick on the fixed version, then an honest sign-in:

```sh
curl -i -b 'user=boris' http://127.0.0.1:8812/account
curl -i -c anna.jar -d 'login=anna&password=anna-test' http://127.0.0.1:8812/login
curl -i -b anna.jar http://127.0.0.1:8812/account
```

Boris's name no longer works, Anna gets in as before:

```text
HTTP/1.1 303 See Other
Location: /
...
HTTP/1.1 303 See Other
Location: /account
...
<h1>Hello, anna</h1><p>Invoice 1001, sum 120</p>
```

Three more requests: a password in the address (look at window 1, that's what a log would keep), a typo and a breakdown on the server.

```sh
curl 'http://127.0.0.1:8802/?login=anna&password=anna-test'
curl -i http://127.0.0.1:8802/acount
curl -i http://127.0.0.1:8802/broken
```

```text
HTTP/1.1 404 Not Found
...
HTTP/1.1 500 Internal Server Error
```

## Level 2. Change one thing

Read your own real sign-in.

1. In Chrome open the developer tools (F12 or Cmd+Option+I), the Network tab, tick "Preserve log". Sign in to any site of yours.
2. Find the request with the POST method (type `method:POST` into the filter). Write down five things: the method, the address, the status code, the name of the cookie from `Set-Cookie`, and whether its value looks like a name or like a random number.
3. Don't copy the cookie's value anywhere. Don't open the Payload tab in front of other people and don't take a screenshot of it: your password is there. That's normal, HTTPS covers it on the way.

## How to clean up

Press Ctrl+C in windows 1 and 2, then:

```sh
rm anna.jar
```

After level 2 clear the Network tab and don't save a HAR file: it would hold your live session number.

---

<a id="русский"></a>

# Урок 2. Как устроен запрос: HTTP, заголовки, cookie и коды ответа

## Что это

Вход в магазин чайников, две версии. На порту 8802 в cookie лежит имя человека, и любой может вписать туда чужое. На порту 8812 в cookie длинный случайный номер, а имя остаётся на сервере. Окно сервера показывает каждый запрос ровно таким, каким он пришёл.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, версия с дырой:

```sh
cd s02-http-request
python3 login.py
```

Окно 2, та же папка, исправленная версия:

```sh
python3 login.py --fixed
```

Окно 3, та же папка. Войдите Анной, откройте её кабинет, потом поменяйте в cookie одно слово:

```sh
curl -i -d 'login=anna&password=anna-test' http://127.0.0.1:8802/login
curl -i -b 'user=anna' http://127.0.0.1:8802/account
curl -i -b 'user=boris' http://127.0.0.1:8802/account
```

Счёт Бориса открывается без его пароля:

```text
HTTP/1.1 303 See Other
Location: /account
Set-Cookie: user=anna; Path=/
...
<h1>Hello, anna</h1><p>Invoice 1001, sum 120</p>
...
<h1>Hello, boris</h1><p>Invoice 1002, sum 9400</p>
```

Тот же приём против исправленной версии, потом честный вход:

```sh
curl -i -b 'user=boris' http://127.0.0.1:8812/account
curl -i -c anna.jar -d 'login=anna&password=anna-test' http://127.0.0.1:8812/login
curl -i -b anna.jar http://127.0.0.1:8812/account
```

Имя Бориса больше не помогает, Анна входит как раньше:

```text
HTTP/1.1 303 See Other
Location: /
...
HTTP/1.1 303 See Other
Location: /account
...
<h1>Hello, anna</h1><p>Invoice 1001, sum 120</p>
```

Ещё три запроса: пароль в адресе (посмотрите в окно 1, именно это останется в журнале), опечатка и поломка на сервере.

```sh
curl 'http://127.0.0.1:8802/?login=anna&password=anna-test'
curl -i http://127.0.0.1:8802/acount
curl -i http://127.0.0.1:8802/broken
```

```text
HTTP/1.1 404 Not Found
...
HTTP/1.1 500 Internal Server Error
```

## Уровень 2. Изменить одно

Прочитайте свой настоящий вход.

1. В Chrome откройте инструменты разработчика (F12 или Cmd+Option+I), вкладку Network, поставьте галочку «Preserve log». Войдите на любой свой сайт.
2. Найдите запрос с методом POST (впишите в фильтр `method:POST`). Выпишите пять вещей: метод, адрес, код ответа, имя cookie из `Set-Cookie` и на что похоже её значение: на имя или на случайный номер.
3. Значение cookie никуда не копируйте. Вкладку Payload не открывайте при других и не снимайте на экран: там ваш пароль. Это нормально, по дороге его закрывает HTTPS.

## Как убрать за собой

Ctrl+C в окнах 1 и 2, потом:

```sh
rm anna.jar
```

После уровня 2 очистите вкладку Network и не сохраняйте файл HAR: в нём был бы ваш живой номер сессии.

---

## Answer / Ответ

<details>
<summary>English</summary>

Your five lines look like Anna's sign-in on port 8812: `POST`, the address of the sign-in page, a code that is often 302 or 303, a cookie name, and a long random value instead of your name.

No POST with a password? The site signs you in through Google or Apple. Take another site for now, that chain has its own lesson (12).

</details>

<details>
<summary>По-русски</summary>

Ваши пять строк похожи на вход Анны на порту 8812: `POST`, адрес входа, код, часто 302 или 303, имя cookie, а в значении длинный случайный номер вместо имени.

Нет POST с паролем? Сайт входит через Google или Apple. Возьмите пока другой, у такой цепочки свой урок (12).

</details>
