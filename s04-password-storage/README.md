English | [Русский](#русский)

# Lesson 5. How to Store Passwords: Hash, Salt and a Slow Hash

## What it is

One stolen table of users stored in three ways: open text, a fast hash without a salt, and a slow hash with a salt. You guess the passwords from a list of twelve words and see how much more work the slow hash asks for. Then you move the old table to the slow hash without asking anybody for a new password.

`table.py` makes the tables, `guess.py` guesses, `signin.py` moves the table and signs people in, `slow.py` is the slow hash.

You need Python 3.9 or newer and `openssl`, nothing else. Argon2id needs OpenSSL 3.2 or newer; with an older one the programs take scrypt or PBKDF2 by themselves, and the lesson stays the same. On Windows use WSL, see the [main README](../README.md#windows).

The people and the table are made up, nothing goes out to the network. Guess passwords only in this table, never in anyone else's. And don't type your own real passwords into these programs.

## Level 1. Repeat the lesson

Make the tables:

```sh
cd s04-password-storage
python3 table.py
```

Anna and Boris have the same password, and in the fast table it shows:

```text
--- fast.txt
anna   81580afc7bfca6f3f72f1a6312341f15e7ec6a1ff3849e586b16cad265fd5f40
boris  81580afc7bfca6f3f72f1a6312341f15e7ec6a1ff3849e586b16cad265fd5f40
```

Guess against the fast hash:

```sh
python3 guess.py fast.txt
```

Twelve computations, three accounts out of four:

```text
anna   sunflower7
boris  sunflower7
olga   qwerty123
gleb   -
hashes: 12, time: <n> s, one hash: <n> ms
```

Fix the old table in one go and repeat the same guessing:

```sh
python3 signin.py wrap
python3 guess.py users.txt
```

The same names, but now 38 computations, each one thousands of times slower:

```text
anna   sunflower7
boris  sunflower7
olga   qwerty123
gleb   -
hashes: 38, time: <n> s, one hash: <n> ms
```

A weak password stays weak, so new ones are checked at sign-up. Anna signs in, her line becomes clean, then a wrong password and three new clients:

```sh
python3 signin.py anna sunflower7
python3 signin.py boris sunflower8
python3 signin.py new client qwerty123
python3 signin.py new client teapot-42
python3 signin.py new client 'clay teapot on friday'
```

```text
welcome, line in the table: wrapped -> slow
wrong name or password
this password is in the list of common ones, pick another
too short: 15 characters or more, a few words will do
saved
```

## Keep for the last lesson

Copy the output of `python3 guess.py fast.txt` (before) and `python3 guess.py users.txt` (after) into `my-work/s04-passwords.txt`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

What does more memory give? First write down the time of one hash:

```sh
python3 table.py
python3 guess.py slow.txt
```

Look at how the lines in `slow.txt` start and change one setting in `slow.py`:

- `$argon2id`: `M, T, P = 19456, 2, 1` becomes `M, T, P = 65536, 3, 1`
- `$scrypt`: `p=1` becomes `p=3`
- `$pbkdf2-sha256`: `i=600000` becomes `i=1200000`

Run both commands again. How many times slower is one hash? Would people notice it when they sign in?

## How to clean up

Put the old numbers back in `slow.py`, then:

```sh
rm plain.txt fast.txt slow.txt users.txt
```

---

<a id="русский"></a>

# Урок 5. Как хранить пароли: хеш, соль и медленный хеш

## Что это

Одна украденная таблица пользователей в трёх вариантах: открытый текст, быстрый хеш без соли, медленный хеш с солью. Вы подбираете пароли по списку из двенадцати слов и видите, насколько больше работы требует медленный хеш. Потом переводите старую таблицу на медленный хеш, не прося людей менять пароли.

`table.py` делает таблицы, `guess.py` подбирает, `signin.py` переводит таблицу и впускает людей, `slow.py` это медленный хеш.

Нужны Python 3.9 или новее и `openssl`, больше ничего. Для Argon2id нужен OpenSSL 3.2 или новее; если он старше, программы сами возьмут scrypt или PBKDF2, выводы урока те же. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Люди и таблица выдуманы, в сеть ничего не уходит. Подбирайте пароли только в этой таблице и никогда в чужой. Свои настоящие пароли в эти программы не вводите.

## Уровень 1. Повторить показ

Сделайте таблицы:

```sh
cd s04-password-storage
python3 table.py
```

У Анны и Бориса один пароль, и в быстрой таблице это видно:

```text
--- fast.txt
anna   81580afc7bfca6f3f72f1a6312341f15e7ec6a1ff3849e586b16cad265fd5f40
boris  81580afc7bfca6f3f72f1a6312341f15e7ec6a1ff3849e586b16cad265fd5f40
```

Подбор против быстрого хеша:

```sh
python3 guess.py fast.txt
```

Двенадцать вычислений, три аккаунта из четырёх:

```text
anna   sunflower7
boris  sunflower7
olga   qwerty123
gleb   -
hashes: 12, time: <n> s, one hash: <n> ms
```

Почините старую таблицу за один раз и повторите тот же подбор:

```sh
python3 signin.py wrap
python3 guess.py users.txt
```

Имена те же, но вычислений уже 38, и каждое в тысячи раз медленнее:

```text
anna   sunflower7
boris  sunflower7
olga   qwerty123
gleb   -
hashes: 38, time: <n> s, one hash: <n> ms
```

Слабый пароль остаётся слабым, поэтому новые проверяют при регистрации. Анна входит, и её строка становится чистой, потом неверный пароль и три новых клиента:

```sh
python3 signin.py anna sunflower7
python3 signin.py boris sunflower8
python3 signin.py new client qwerty123
python3 signin.py new client teapot-42
python3 signin.py new client 'clay teapot on friday'
```

```text
welcome, line in the table: wrapped -> slow
wrong name or password
this password is in the list of common ones, pick another
too short: 15 characters or more, a few words will do
saved
```

## В папку работ

Скопируйте в `my-work/s04-passwords.txt` вывод `python3 guess.py fast.txt` (было) и `python3 guess.py users.txt` (стало). Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Что даёт больше памяти? Сначала запишите время одного хеша:

```sh
python3 table.py
python3 guess.py slow.txt
```

Посмотрите, как начинаются строки в `slow.txt`, и поменяйте в `slow.py` одну настройку:

- `$argon2id`: `M, T, P = 19456, 2, 1` на `M, T, P = 65536, 3, 1`
- `$scrypt`: `p=1` на `p=3`
- `$pbkdf2-sha256`: `i=600000` на `i=1200000`

Запустите обе команды снова. Во сколько раз дольше один хеш? Заметит ли это человек при входе?

## Как убрать за собой

Верните в `slow.py` старые числа, потом:

```sh
rm plain.txt fast.txt slow.txt users.txt
```

---

## Answer / Ответ

<details>
<summary>English</summary>

One hash takes several times longer, and a sign-in is still faster than a second: the person doesn't notice, the thief does. Old lines are still checked as before, because the settings are stored inside each line.

</details>

<details>
<summary>По-русски</summary>

Один хеш считается в несколько раз дольше, а вход всё ещё быстрее секунды: человек не заметит, вор заметит. Старые строки проверяются по-прежнему, потому что настройки лежат внутри каждой.

</details>
