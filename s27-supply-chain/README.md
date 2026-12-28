English | [Русский](#русский)

# Lesson 30. Supply Chain Attack: Someone Else's Code in Your Program

## What it is

One small package, and three things that can happen to it between its author and your server: somebody steals the author's account, a new package comes along uninvited, a file is replaced under the same number. An exact version with a hash stops all three.

`registry.py` plays the public registry (it's just a folder), `build.py` is the build with a real pip, `lock.py` writes the exact version and the hash, `sbom.py` makes a list of what's inside your programs, `app.py` is the program.

You need Python 3.9 or newer, with `venv` (on Ubuntu it's the package `python3-venv`). No internet. On Windows use WSL, see the [main README](../README.md#windows).

The packages are made up and live in the folder `registry`. The "bad" code prints one line and sends nothing. Keep the line `--no-index` in `requirements.txt`: without it pip would look for these names in the real PyPI, where anyone could take them.

## Level 1. Repeat the lesson

The author has published version 1.4.0, you build your program:

```sh
cd s27-supply-chain
python3 registry.py honest
python3 build.py
```

```text
Invoice 1001: 120.00 USD
```

A thief gets into the author's account and publishes 1.4.1. Your build command is the same:

```sh
python3 registry.py stolen
python3 build.py
```

Two packages instead of one, and somebody else's code sees your keys:

```text
Successfully installed demo-helper-1.0 demo-money-1.4.1
$ python app.py
!!! demo-helper: nobody asked for me, and I can see DEPLOY_KEY = training-only-not-real
Invoice 1001: 120.00 USD
```

Write down the exact version and the hash of its file, and build again:

```sh
python3 lock.py demo-money 1.4.0
python3 build.py
```

```text
demo-money==1.4.0 --hash=sha256:94acc6fbaddbdd9c96206a6dc0b5cd260f508b08b163f7a0238dbf37ae18b767
...
Successfully installed demo-money-1.4.0
$ python app.py
Invoice 1001: 120.00 USD
```

A list of what is inside answers the question "do we have it?" in a second:

```sh
python3 sbom.py make
python3 sbom.py find demo-money 1.4.0
```

```text
invoices  HAS IT
mail      no
reports   HAS IT
```

## Level 2. Change one thing

1. You were in a hurry and locked the bad version. Before you run the build, write down what you expect:

```sh
python3 lock.py demo-money 1.4.1
python3 build.py
```

2. Now an honest version is locked, and then its file is replaced under the same number:

```sh
python3 registry.py honest
python3 lock.py demo-money 1.4.0
python3 registry.py swap
python3 build.py
```

What stopped the build each time?

## How to clean up

```sh
rm -r venv registry sboms
rm requirements.txt
```

## If something goes wrong

| You see | What to do |
|---|---|
| `No matching distribution found` | the folder `registry` is empty: `python3 registry.py honest` |
| the build passed in level 2 | look into `requirements.txt`, it needs `==` and `--hash` |
| `ensurepip is not available` | your Linux keeps `venv` in a separate package, `python3-venv` |

---

<a id="русский"></a>

# Урок 30. Атака на цепочку поставок: чужой код в вашей программе

## Что это

Один маленький пакет и три вещи, которые могут с ним случиться по дороге от автора до вашего сервера: украли аккаунт автора, вместе с ним приехал незваный пакет, файл подменили под тем же номером. Точная версия с хешем останавливает все три.

`registry.py` играет публичный реестр (это просто папка), `build.py` сборка с настоящим pip, `lock.py` пишет точную версию и хеш, `sbom.py` делает список состава ваших программ, `app.py` сама программа.

Нужен Python 3.9 или новее, вместе с `venv` (в Ubuntu это пакет `python3-venv`). Интернет не нужен. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Пакеты выдуманы и лежат в папке `registry`. «Вредный» код печатает одну строку и ничего не отправляет. Не убирайте из `requirements.txt` строку `--no-index`: без неё pip пойдёт искать эти имена в настоящий PyPI, где их может занять кто угодно.

## Уровень 1. Повторить показ

Автор выложил версию 1.4.0, вы собираете программу:

```sh
cd s27-supply-chain
python3 registry.py honest
python3 build.py
```

```text
Invoice 1001: 120.00 USD
```

Вор вошёл в аккаунт автора и выложил 1.4.1. Команда сборки у вас та же:

```sh
python3 registry.py stolen
python3 build.py
```

Два пакета вместо одного, и чужой код видит ваши ключи:

```text
Successfully installed demo-helper-1.0 demo-money-1.4.1
$ python app.py
!!! demo-helper: nobody asked for me, and I can see DEPLOY_KEY = training-only-not-real
Invoice 1001: 120.00 USD
```

Запишите точную версию и хеш её файла и соберите снова:

```sh
python3 lock.py demo-money 1.4.0
python3 build.py
```

```text
demo-money==1.4.0 --hash=sha256:94acc6fbaddbdd9c96206a6dc0b5cd260f508b08b163f7a0238dbf37ae18b767
...
Successfully installed demo-money-1.4.0
$ python app.py
Invoice 1001: 120.00 USD
```

Список состава за секунду отвечает на вопрос «а у нас это есть?»:

```sh
python3 sbom.py make
python3 sbom.py find demo-money 1.4.0
```

```text
invoices  HAS IT
mail      no
reports   HAS IT
```

## Уровень 2. Изменить одно

1. Вы поспешили и закрепили плохую версию. До сборки запишите, что вы ждёте:

```sh
python3 lock.py demo-money 1.4.1
python3 build.py
```

2. Теперь закреплена честная версия, а потом её файл подменили под тем же номером:

```sh
python3 registry.py honest
python3 lock.py demo-money 1.4.0
python3 registry.py swap
python3 build.py
```

Что остановило сборку в каждом случае?

## Как убрать за собой

```sh
rm -r venv registry sboms
rm requirements.txt
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `No matching distribution found` | папка `registry` пустая: `python3 registry.py honest` |
| сборка в уровне 2 прошла | посмотрите `requirements.txt`, там должны быть `==` и `--hash` |
| `ensurepip is not available` | в вашем Linux `venv` лежит в отдельном пакете, `python3-venv` |

---

## Answer / Ответ

<details>
<summary>English</summary>

First, the uninvited package: it has no exact version and no hash, and with hashes on pip takes nothing without them:

```text
ERROR: In --require-hashes mode, all requirements must have their versions pinned with ==. These do not:
    demo-helper from <file>
BUILD STOPPED, nothing was started
```

Second, the hash itself. The number is the same, the file isn't:

```text
        Expected sha256 94acc6fbaddbdd9c96206a6dc0b5cd260f508b08b163f7a0238dbf37ae18b767
             Got        dffa20bce0e227ef97f71193ef1a2fe326439ab9e2cd50a60f0e9dc9cf2b8d08
...
BUILD STOPPED, nothing was started
```

</details>

<details>
<summary>По-русски</summary>

В первом случае незваный пакет: у него нет ни точной версии, ни хеша, а когда хеши включены, pip ничего без них не берёт:

```text
ERROR: In --require-hashes mode, all requirements must have their versions pinned with ==. These do not:
    demo-helper from <file>
BUILD STOPPED, nothing was started
```

Во втором сам хеш. Номер тот же, а файл другой:

```text
        Expected sha256 94acc6fbaddbdd9c96206a6dc0b5cd260f508b08b163f7a0238dbf37ae18b767
             Got        dffa20bce0e227ef97f71193ef1a2fe326439ab9e2cd50a60f0e9dc9cf2b8d08
...
BUILD STOPPED, nothing was started
```

</details>
